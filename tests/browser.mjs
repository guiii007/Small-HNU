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
const out = save ? 'renders/web' : 'test-results'
await mkdir(out, { recursive: true })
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
  if (e.type() === 'error') errors.push(e.text().slice(0, 320))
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
  const buf = await page.screenshot({ type: 'jpeg', quality: 94, path: out + '/' + name + '.jpg' })
  const colors = await sharp(buf).resize(84, 54).removeAlpha().raw().toBuffer()
  assert.ok(Math.max(...colors) - Math.min(...colors) > 112, 'screenshot has contrast')
  return colors
}
const compare = (a, b) => a.reduce((sum, v, i) => sum + Math.abs(v - b[i]), 0) / a.length
const transform = () => $('#painting > div:last-child').evaluate((el) => el.style.transform)
const painted = async (key) => {
  await page.waitForFunction((key) => {
    const el = document.querySelector('#painting > div:last-child')
    return el?.dataset.key === key && el.firstChild.complete && getComputedStyle(el).opacity === '1'
  }, key)
  await page.evaluate(() => document.fonts.ready)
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
async function visibleModel() {
  await pressed('#model')
  await $('#world').waitFor({ state: 'visible' })
  await page.waitForFunction(() => document.querySelector('#world').width > 0)
  await page.evaluate(
    () => new Promise((done) => requestAnimationFrame(() => requestAnimationFrame(() => done()))),
  )
}
let server
try {
  if (offline) {
    await page.context().setOffline(true)
    await page.setContent(await readFile('build/Small-HNU.html', 'utf8'))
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
  assert.ok(!loads.has('garden.glb') && !loads.has('auditorium.glb'), 'GLBs must load lazily')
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
  await visibleModel()
  console.log('First 3D view (ms, browser-specific)', Date.now() - start)
  if (!offline) assert.ok(loads.has('garden.glb') && loads.has('auditorium.glb'))
  await $('#status').waitFor({ state: 'hidden' })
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
  for (const view of ['west', 'side', 'top']) {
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
  if (offline) assert.equal(loads.size, 0)
  assert.deepEqual(errors, [])
  console.log('PASS GLB, lighting, raycast, orbit, pan, zoom, presets, reset, touch, no console errors')
} catch (e) {
  await mkdir('test-results', { recursive: true })
  await page.screenshot({ path: 'test-results/failure.jpg', type: 'jpeg' }).catch(() => {})
  console.error('Browser diagnostics', errors)
  throw e
} finally {
  await browser.close()
  if (server) await server.close()
}
