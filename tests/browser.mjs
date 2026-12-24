/** Production smoke test. Optional --captures updates the reviewed screenshots.
 * --standalone loads the export in an in-memory Chromium page with the network disabled.
 * --url=https://... runs the same interaction tests against a published site.
 */
import assert from 'node:assert/strict'
import { existsSync } from 'node:fs'
import { mkdir, readFile } from 'node:fs/promises'
import { chromium } from 'playwright'
import sharp from 'sharp'
import { preview } from 'vite'

const offline = process.argv.includes('--standalone')
const save = process.argv.includes('--captures')
const url = process.argv.find((arg) => arg.startsWith('--url='))?.slice(6)
const shots = new Set([
  'desktop',
  'dusk',
  'story',
  'phone',
  'phone-dusk',
  'model',
  'model-front',
  'model-dusk',
  'model-phone',
  'locations',
  'library',
  'library-phone',
  'library-dusk',
  'library-3d',
  'library-front',
  'campus',
  'campus-phone',
  'campus-dusk',
  'map',
  'map-phone',
  'map-dusk',
  'map-phone-dusk',
  'pavilion',
  'pavilion-phone',
  'pavilion-dusk',
  'pavilion-phone-dusk',
  'pavilion-model',
  'pavilion-front',
  'literature',
  'literature-phone',
  'literature-dusk',
  'literature-phone-dusk',
  'literature-3d',
  'literature-portal',
  'literature-portal-phone',
  'dormitory',
  'dormitory-dusk',
  'dormitory-phone',
  'dormitory-phone-dusk',
  'dormitory-portal',
  'dormitory-balcony',
  'dormitory-3d',
  'dormitory-portal-phone',
  'dormitory-balcony-phone',
  'marxism',
  'marxism-phone',
  'marxism-dusk',
  'marxism-phone-dusk',
  'marxism-3d',
  'marxism-portal',
  'marxism-portal-phone',
  'marxism-valley',
])
await mkdir('test-results', { recursive: true })
if (save) await mkdir('renders/web', { recursive: true })
const errors = []
const loads = new Set()
const exe =
  process.env.CHROMIUM_PATH || (existsSync('/usr/bin/chromium') ? '/usr/bin/chromium' : undefined)
const browser = await chromium.launch({
  executablePath: exe,
  args: ['--enable-unsafe-swiftshader', '--use-angle=swiftshader'],
})
const page = await browser.newPage({
  viewport: { width: 1440, height: 900 },
  hasTouch: true,
  reducedMotion: 'reduce',
})
page.setDefaultTimeout(20000)
page.on('console', (e) => {
  if (e.type() === 'error' || e.text().includes('3D unavailable:')) errors.push(e.text().slice(0, 320))
})
page.on('pageerror', (e) => errors.push(e.message))
page.on('response', (res) => {
  if (res.status() >= 400) errors.push(res.status() + ' ' + res.url().slice(0, 100))
  if (res.url().startsWith('http')) loads.add(new URL(res.url()).pathname.split('/').pop())
})
const $ = (selector) => page.locator(selector)
const click = (selector) => $(selector).click()
const pressed = async (selector) => assert.equal(await $(selector).getAttribute('aria-pressed'), 'true')
const capture = async (name) => {
  if (await $('#world').isVisible()) await visibleModel()
  const out = save && shots.has(name) ? 'renders/web' : 'test-results'
  const buf = await page.screenshot({ type: 'jpeg', quality: 94, path: out + '/' + name + '.jpg' })
  const colors = await sharp(buf).resize(84, 54).removeAlpha().raw().toBuffer()
  assert.ok(Math.max(...colors) - Math.min(...colors) > 112, 'screenshot has contrast')
  return colors
}
const compare = (a, b) => a.reduce((sum, v, i) => sum + Math.abs(v - b[i]), 0) / a.length
const transform = () => $('#painting > div:last-child').evaluate((el) => el.style.transform)
const painted = async (key, site = '001') => {
  await page.waitForFunction(
    ({ key, site }) => {
      const el = document.querySelector('#painting > div:last-child')
      return (
        el?.dataset.site === site &&
        el.dataset.key === key &&
        el.firstChild.complete &&
        getComputedStyle(el).opacity === '1'
      )
    },
    { key, site },
  )
  await page.evaluate(() => document.fonts.ready)
}
async function tapPainting(u, v) {
  const pin = await $('#painting > div:last-child').evaluate(
    (el, { u, v }) => {
      const b = el.getBoundingClientRect()
      return [b.x + (b.width * u) / el.offsetWidth, b.y + (b.height * v) / el.offsetHeight]
    },
    { u, v },
  )
  await page.touchscreen.tap(...pin)
}
async function choose(id) {
  await click('#places')
  await click('[data-destination="' + id + '"]')
}
async function story(id) {
  await $('#details[open]').waitFor()
  assert.equal(await $('#detail-no').innerText(), id)
}
async function drag(x, y, dx, dy, button = 'left') {
  await page.mouse.move(x, y)
  await page.mouse.down({ button })
  await page.mouse.move(x + dx, y + dy, { steps: 3 })
  await page.mouse.up({ button })
  await page.waitForTimeout(150)
  assert.equal(await $('dialog[open]').count(), 0, 'drag should not open a dialog')
}
async function pinch() {
  const client = await page.context().newCDPSession(page)
  const touch = (type, distance) =>
    client.send('Input.dispatchTouchEvent', {
      type,
      touchPoints: distance
        ? [
            { x: 195 - distance, y: 422, id: 1 },
            { x: 195 + distance, y: 422, id: 2 },
          ]
        : [],
    })
  await touch('touchStart', 48)
  for (const d of [54, 64, 77]) await touch('touchMove', d)
  await touch('touchEnd', 0)
  await client.detach()
  await page.waitForTimeout(200)
  assert.equal(await $('dialog[open]').count(), 0)
}
async function visibleModel(site) {
  if (site) await $('#world[data-place="' + site + '"]:visible').waitFor({ timeout: 45000 })
  await pressed('#model')
  await $('#world').waitFor({ state: 'visible' })
  await page.waitForFunction(
    () => {
      const el = document.querySelector('#world')
      return el.width > 0 && el.dataset.quality === 'full'
    },
    null,
    { timeout: 45000 },
  )
  await page.evaluate(
    () => new Promise((done) => requestAnimationFrame(() => requestAnimationFrame(() => done()))),
  )
}
let server
try {
  if (offline) {
    await page.context().setOffline(true)
    await page.setContent(await readFile('build/Small-HNU.html', 'utf8'), { timeout: 120000 })
  } else {
    if (!url)
      server = await preview({
        base: '/Small-HNU/',
        preview: { host: '127.0.0.1', port: 0, strictPort: true },
      })
    const address = url || 'http://127.0.0.1:' + server.httpServer.address().port + '/Small-HNU/'
    await page.goto(address, { waitUntil: 'domcontentloaded', timeout: 45000 })
  }
  await painted('day')
  await pressed('#art')
  assert.ok(![...loads].some((path) => path.endsWith('.glb')), 'GLBs must load lazily')
  assert.equal(await $('#marker').evaluate((el) => getComputedStyle(el).opacity), '1')
  const home = await transform()
  const day = await capture('desktop')
  await click('#marker')
  await $('#details[open]').waitFor()
  assert.match(await $('#details').innerText(), /柳士英/)
  await capture('story')
  await page.keyboard.press('Escape')
  await page.mouse.move(710, 400)
  await page.mouse.wheel(0, -180)
  await page.waitForFunction(
    (before) => document.querySelector('#painting > div:last-child').style.transform !== before,
    home,
  )
  const zoomed = await transform()
  await drag(715, 450, 83, 90)
  assert.notEqual(await transform(), zoomed)
  await click('#home')
  assert.equal(await transform(), home)
  await click('#plus')
  assert.notEqual(await transform(), home)
  await click('#minus')
  await page.keyboard.press('Home')
  assert.equal(await transform(), home)
  await click('#help')
  await $('#guide[open]').waitFor()
  await click('#guide .close')
  await click('#sound')
  await pressed('#sound')
  await click('#sound')
  await click('#time')
  await painted('dusk')
  const dusk = await capture('dusk')
  // Check the actual palette change. A darker neutral overlay should not pass.
  const blueVsGreen = (pixels) => {
    let balance = 0
    for (let i = 0; i < pixels.length; i += 3) balance += pixels[i + 2] - pixels[i + 1]
    return (balance * 3) / pixels.length
  }
  assert.ok(blueVsGreen(dusk) > blueVsGreen(day) + 25, 'evening shifts from leaf greens to moonlit blue')
  assert.ok(compare(day, dusk) > 20)
  await page.setViewportSize({ width: 390, height: 844 })
  await painted('dusk-tall')
  await capture('phone-dusk')
  await click('#time')
  await painted('day-tall')
  await capture('phone')
  const original = await transform()
  await pinch()
  assert.notEqual(await transform(), original)
  await click('#home')
  await page.touchscreen.tap(195, 422)
  await $('#details[open]').waitFor()
  await click('#details .close')
  console.log('PASS desktop and touch painting, marker, story, scale, reset, drag, guide, audio and dusk')
  await page.setViewportSize({ width: 1280, height: 800 })
  await painted('day')
  const start = Date.now()
  await click('#model')
  await $('#world').waitFor({ state: 'visible', timeout: 45000 })
  await page.waitForSelector('#world[data-quality]')
  console.log('First model submitted to WebGL (ms, browser-specific)', Date.now() - start)
  await visibleModel()
  console.log('Full 3D view (ms, browser-specific)', Date.now() - start)
  if (!offline) assert.ok(['garden.glb', 'auditorium.glb', 'motion.glb'].every((path) => loads.has(path)))
  await $('#status').waitFor({ state: 'hidden' })
  if (process.argv.includes('--perf')) {
    await page.setViewportSize({ width: 1024, height: 680 })
    await capture('benchmark-start')
    const timing = await page.evaluate(async () => {
      const start = performance.now()
      let frames = 0
      const quality = { motion: 0, full: 0 }
      const canvas = document.querySelector('#world')
      for (let i = 0; i < 24; i++) {
        await new Promise((done) => requestAnimationFrame(done))
        quality[canvas.dataset.quality]++
        window.dispatchEvent(new KeyboardEvent('keydown', { key: 'ArrowRight' }))
        frames++
      }
      return { quality, frameRate: (frames * 1000) / (performance.now() - start) }
    })
    console.log('Orbit rAF sample (not a GPU benchmark)', timing)
    await click('#home')
    await page.setViewportSize({ width: 1280, height: 800 })
  }
  const initial = await capture('model')
  await drag(615, 404, 105, 48)
  const orbit = await capture('orbit')
  assert.ok(compare(initial, orbit) > 11, 'orbit changes projection')
  await drag(619, 409, -91, -56, 'right')
  const pan = await capture('panned')
  assert.ok(compare(orbit, pan) > 8, 'right drag pans')
  await click('#plus')
  const close = await capture('zoom')
  assert.ok(compare(pan, close) > 9, 'zoom changes level of detail')
  await click('#home')
  await visibleModel()
  assert.ok(compare(initial, await capture('reset')) < 2, 'reset returns to initial view')
  await click('#time')
  await visibleModel()
  assert.ok(compare(initial, await capture('model-dusk')) > 20)
  await click('#time')
  for (const view of ['front', 'side', 'top']) {
    await page.mouse.click(640, 400)
    await $('#details[open]').waitFor()
    await click('[data-view=' + view + ']')
    await visibleModel()
    await $('#status').waitFor({ state: 'hidden' })
    assert.ok(compare(initial, await capture('model-' + view)) > 10)
  }
  await click('#home')
  await page.setViewportSize({ width: 390, height: 844 })
  await visibleModel()
  const phoneModel = await capture('model-phone')
  await pinch()
  assert.ok(compare(phoneModel, await capture('model-pinch')) > 8)
  await click('#home')
  await page.touchscreen.tap(195, 422)
  await $('#details[open]').waitFor()
  await click('#details .close')
  await click('#art')
  await painted('day-tall')
  console.log('PASS hall GLB, lighting, raycast, orbit, pan, zoom, presets, reset and touch')
  await choose('002')
  await painted('day-tall', '002')
  const dayLibrary = await capture('library-phone')
  await page.touchscreen.tap(195, 422)
  await story('002')
  assert.match(await $('#description').innerText(), /特藏/)
  await click('#details .close')
  await click('#time')
  await painted('dusk-tall', '002')
  assert.ok(compare(dayLibrary, await capture('library-dusk')) > 20)
  await page.setViewportSize({ width: 1280, height: 800 })
  await painted('dusk', '002')
  await click('#time')
  await painted('day', '002')
  await capture('library')
  await click('#places')
  await page.waitForFunction(() =>
    [...document.querySelectorAll('#destinations img')].every((el) => el.naturalWidth > 0),
  )
  await capture('locations')
  await page.keyboard.press('Escape')
  await click('#model')
  await visibleModel('002')
  await $('#status').waitFor({ state: 'hidden' })
  const library = await capture('library-3d')
  if (!offline)
    assert.ok(['library.glb', 'court.glb', 'library-motion.glb'].every((path) => loads.has(path)))
  await page.mouse.click(640, 400)
  await story('002')
  await click('[data-view=front]')
  await $('#status').waitFor({ state: 'hidden' })
  assert.ok(compare(library, await capture('library-front')) > 15)
  // Switching from a close-up to the common site must reset the preset.
  await choose('campus')
  await visibleModel('campus')
  await $('#status').waitFor({ state: 'hidden' })
  const joined = await capture('campus')
  assert.ok(compare(library, joined) > 12)
  if (!offline) assert.ok(['precinct.glb', 'precinct-motion.glb'].every((path) => loads.has(path)))
  for (const [x, y, id] of [
    [485, 426, '001'],
    [850, 345, '002'],
  ]) {
    await page.mouse.click(x, y)
    await story(id)
    await page.keyboard.press('Escape')
  }
  await click('#time')
  assert.ok(compare(joined, await capture('campus-dusk')) > 20)
  await click('#time')
  await page.setViewportSize({ width: 390, height: 844 })
  await capture('campus-phone')
  await click('#marker')
  await story('001')
  await click('#details .close')
  await click('#marker-002')
  await story('002')
  await click('[data-view=side]')
  await visibleModel('002')
  await $('#status').waitFor({ state: 'hidden' })
  await capture('library-side')
  await choose('001')
  await visibleModel('001')
  await click('#art')
  await painted('day-tall')
  await choose('campus')
  await painted('day-tall', 'campus')
  await capture('map-phone')
  await tapPainting(455, 923)
  await story('001')
  await click('#details .close')
  await tapPainting(805, 580)
  await story('002')
  await click('#details .close')
  await tapPainting(666, 740)
  assert.equal(await $('dialog[open]').count(), 0, 'the lane between buildings must not open a story')
  await click('#time')
  await painted('dusk-tall', 'campus')
  await capture('map-phone-dusk')
  await page.setViewportSize({ width: 1440, height: 900 })
  await painted('dusk', 'campus')
  const duskSite = await capture('map-dusk')
  await tapPainting(519, 528)
  await story('001')
  await click('#details .close')
  await click('#time')
  await painted('day', 'campus')
  assert.ok(compare(duskSite, await capture('map')) > 20)
  await click('#plus')
  await tapPainting(1190, 498)
  await story('002')
  await click('#closer')
  await painted('day', '002')
  await pressed('#art')
  assert.equal(await $('#marker-002').isVisible(), false)
  console.log('PASS two-site paintings, tap coordinates, neutral lane, zoomed hit and independent visit')
  await choose('005')
  await painted('day', '005')
  const pond = await capture('pavilion')
  await tapPainting(757, 550)
  await story('005')
  assert.match(await $('#description').innerText(), /双孔石桥/)
  await click('#details .close')
  await click('#time')
  await painted('dusk', '005')
  assert.ok(compare(pond, await capture('pavilion-dusk')) > 20)
  await page.setViewportSize({ width: 390, height: 844 })
  await painted('dusk-tall', '005')
  await capture('pavilion-phone-dusk')
  await click('#time')
  await painted('day-tall', '005')
  await capture('pavilion-phone')
  await tapPainting(515, 700)
  await story('005')
  await click('#details .close')
  await page.setViewportSize({ width: 1440, height: 900 })
  await painted('day', '005')
  await click('#model')
  await visibleModel('005')
  await $('#status').waitFor({ state: 'hidden' })
  const garden = await capture('pavilion-model')
  if (!offline) assert.ok(['pavilion.glb', 'pond.glb', 'pavilion-motion.glb'].every((f) => loads.has(f)))
  await page.mouse.click(720, 345)
  await story('005')
  await click('[data-view=front]')
  await $('#status').waitFor({ state: 'hidden' })
  const front = await capture('pavilion-front')
  assert.ok(compare(garden, front) > 10)
  await click('#plus')
  assert.ok(compare(front, await capture('pavilion-detail')) > 5)
  await click('#home')
  await visibleModel('005')
  assert.ok(compare(garden, await capture('pavilion-reset')) < 2)
  await choose('001')
  await visibleModel('001')
  console.log('PASS pavilion paintings, touch, 3D picking, close zoom, reset and return')
  await click('#art')
  await painted('day')
  await choose('007')
  await painted('day', '007')
  const college = await capture('literature')
  await click('#time')
  await painted('dusk', '007')
  assert.ok(compare(college, await capture('literature-dusk')) > 20)
  await page.setViewportSize({ width: 390, height: 844 })
  await painted('dusk-tall', '007')
  await capture('literature-phone-dusk')
  await click('#time')
  await painted('day-tall', '007')
  await capture('literature-phone')
  await tapPainting(445, 728)
  await story('007')
  assert.match(await $('#description').innerText(), /湖南大學第二院/)
  await capture('literature-info')
  await click('#portal')
  await visibleModel('007')
  await $('#status').waitFor({ state: 'hidden' })
  await capture('literature-portal-phone')
  assert.ok(await $('#plus').isEnabled())
  await page.setViewportSize({ width: 1440, height: 900 })
  await visibleModel('007')
  const entry = await capture('literature-portal')
  await click('#home')
  await visibleModel('007')
  assert.ok(compare(entry, await capture('literature-3d')) > 10)
  if (!offline)
    assert.ok(['literature.glb', 'literature-motion.glb', 'quad.glb'].every((f) => loads.has(f)))
  await page.mouse.click(720, 400)
  await story('007')
  await click('[data-view=side]')
  await visibleModel('007')
  await choose('002')
  await visibleModel('002')
  await click('#marker')
  await story('002')
  assert.equal(await $('#portal').isVisible(), false)
  await click('#details .close')
  console.log('PASS college art, phone plaque, courtyard, 3D pick, close-up and return')
  await click('#art')
  await choose('009')
  await painted('day', '009')
  const dorm = await capture('dormitory')
  await click('#time')
  await painted('dusk', '009')
  assert.ok(compare(dorm, await capture('dormitory-dusk')) > 20)
  await page.setViewportSize({ width: 390, height: 844 })
  await painted('dusk-tall', '009')
  await capture('dormitory-phone-dusk')
  await click('#time')
  await painted('day-tall', '009')
  await capture('dormitory-phone')
  await tapPainting(528, 739)
  await story('009')
  assert.match(await $('#description').innerText(), /公共管理学院/)
  await capture('dormitory-info')
  await click('#balcony')
  await visibleModel('009')
  await $('#status').waitFor({ state: 'hidden' })
  const curved = await capture('dormitory-balcony-phone')
  await page.touchscreen.tap(195, 422)
  await story('009')
  await click('#portal')
  await visibleModel('009')
  await $('#status').waitFor({ state: 'hidden' })
  assert.ok(compare(curved, await capture('dormitory-portal-phone')) > 10)
  if (!offline) assert.equal(new URL(page.url()).hash, '#009/portal')
  await page.setViewportSize({ width: 1440, height: 900 })
  await visibleModel('009')
  const portal = await capture('dormitory-portal')
  await click('#home')
  await visibleModel('009')
  assert.ok(compare(portal, await capture('dormitory-3d')) > 10)
  if (!offline) {
    assert.equal(new URL(page.url()).hash, '#009/3d')
    assert.ok(['dormitory.glb', 'dormitory-motion.glb', 'yard.glb'].every((f) => loads.has(f)))
  }
  await page.mouse.click(720, 390)
  await story('009')
  await click('#balcony')
  await visibleModel('009')
  await $('#status').waitFor({ state: 'hidden' })
  await capture('dormitory-balcony')
  await drag(740, 455, -97, 53)
  await visibleModel('009')
  await page.keyboard.press('Home')
  await visibleModel('009')
  await click('#marker')
  await story('009')
  await click('#rear')
  await visibleModel('009')
  await $('#status').waitFor({ state: 'hidden' })
  await capture('dormitory-rear')
  if (!offline) {
    await page.evaluate(() => {
      location.hash = '#009/balcony/dusk'
    })
    await visibleModel('009')
    await page.waitForFunction(() => document.querySelector('#app').dataset.time === 'dusk')
    await $('#status').waitFor({ state: 'hidden' })
    await capture('dormitory-evening-study')
    await page.evaluate(() => {
      location.hash = '#009'
    })
    await painted('day', '009')
    assert.ok((await $('#art').getAttribute('aria-pressed')) === 'true')
  } else await click('#art')
  console.log('PASS dormitory art, courtyard picks, centered entrance, balcony and rear cameras')
  await choose('010')
  await painted('day', '010')
  const school = await capture('marxism')
  await click('#time')
  await painted('dusk', '010')
  assert.ok(compare(school, await capture('marxism-dusk')) > 20)
  await page.setViewportSize({ width: 390, height: 844 })
  await painted('dusk-tall', '010')
  await capture('marxism-phone-dusk')
  await click('#time')
  await painted('day-tall', '010')
  await capture('marxism-phone')
  await tapPainting(559, 786)
  await story('010')
  assert.match(await $('#description').innerText(), /四根浅色圆柱/)
  assert.equal(await $('#balcony').isVisible(), false)
  await click('#portal')
  await visibleModel('010')
  await $('#status').waitFor({ state: 'hidden' })
  await capture('marxism-portal-phone')
  await pinch()
  await visibleModel('010')
  await page.touchscreen.tap(195, 422)
  await story('010')
  await click('#portal')
  await visibleModel('010')
  await page.setViewportSize({ width: 1440, height: 900 })
  await visibleModel('010')
  await $('#status').waitFor({ state: 'hidden' })
  const arches = await capture('marxism-portal')
  await click('#home')
  await visibleModel('010')
  assert.ok(compare(arches, await capture('marxism-3d')) > 10)
  await page.mouse.click(720, 393)
  await story('010')
  await click('#valley')
  await visibleModel('010')
  await $('#status').waitFor({ state: 'hidden' })
  assert.ok(compare(arches, await capture('marxism-valley')) > 10)
  if (!offline) {
    assert.equal(new URL(page.url()).hash, '#010/valley')
    assert.ok(['marxism.glb', 'glen.glb', 'marxism-motion.glb'].every((f) => loads.has(f)))
  }
  await drag(766, 424, 98, 36)
  await visibleModel('010')
  await page.keyboard.press('Home')
  await visibleModel('010')
  await click('#marker')
  await story('010')
  await click('#rear')
  await visibleModel('010')
  await capture('marxism-rear')
  await click('#art')
  await painted('day', '010')
  console.log(
    'PASS School of Marxism full and mobile illustrations, porch, rear courtyard and model picks',
  )
  if (offline) assert.equal(loads.size, 0)
  assert.deepEqual(errors, [])
  console.log(
    'PASS library, shared ground, independent raycast and mobile markers, return, no console errors',
  )
} catch (e) {
  await mkdir('test-results', { recursive: true })
  await page.screenshot({ path: 'test-results/failure.jpg', type: 'jpeg' }).catch(() => {})
  console.error('Browser diagnostics', errors)
  throw e
} finally {
  await browser.close()
  if (server) await server.close()
}
