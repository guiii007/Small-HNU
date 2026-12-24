/** Exercise the static production site with WebGL disabled and no cached site data. */
import assert from 'node:assert/strict'
import { existsSync } from 'node:fs'
import { chromium } from 'playwright'
import { preview } from 'vite'

const screens = [
  [1440, 900],
  [1366, 768],
  [768, 1024],
  [390, 844],
  [320, 568],
  [360, 800],
  [1024, 1024],
  [380, 380],
  [854, 390],
  [2560, 1080],
  [3440, 1440],
  [650, 404],
  [768, 600],
  [640, 1136],
  [568, 320],
  [320, 480],
  [667, 375],
  [896, 414],
  [480, 320],
  [600, 600],
  [1920, 1080],
  [1024, 768],
  [360, 640],
]
const browser = await chromium.launch({
  executablePath:
    process.env.CHROMIUM_PATH || (existsSync('/usr/bin/chromium') ? '/usr/bin/chromium' : undefined),
  args: ['--disable-webgl'],
})
let server
try {
  server = await preview({
    base: '/Small-HNU/',
    preview: { host: '127.0.0.1', port: 0, strictPort: true },
  })
  const page = await browser.newPage({ reducedMotion: 'reduce' })
  const issues = []
  const loads = []
  page.on('pageerror', (e) => issues.push(e.message))
  page.on('response', (r) => {
    if (r.url().startsWith('http')) loads.push(r.url())
  })
  await page.goto('http://127.0.0.1:' + server.httpServer.address().port + '/Small-HNU/', {
    waitUntil: 'networkidle',
  })
  assert.equal(loads.filter((u) => u.endsWith('.webp')).length, 1, 'initial download is a single image')
  const sites = (
    await page.locator('[data-destination]').evaluateAll((els) => els.map((el) => el.dataset.destination))
  ).reverse()
  assert.equal(sites.at(-1), '001')
  for (const site of sites) {
    await page.click('#places')
    await page.click('[data-destination="' + site + '"]')
    for (const [width, height] of screens) {
      await page.setViewportSize({ width, height })
      await page.waitForFunction(
        ({ site, width, height }) => {
          const el = document.querySelector('#painting > div:last-child')
          return (
            width === innerWidth &&
            height === innerHeight &&
            el?.dataset.site === site &&
            el.dataset.key === (width / height < 0.96 ? 'day-tall' : 'day') &&
            !el.parentElement.hasAttribute('aria-busy')
          )
        },
        { site, width, height },
      )
      const result = await page.evaluate(async () => {
        await document.fonts.ready
        await new Promise((done) => requestAnimationFrame(() => requestAnimationFrame(done)))
        const items = [
          ...document.querySelectorAll(
            '#places,.brand,.tools,.modes,.camera,.marker:not([hidden]),footer',
          ),
        ].map((el) => [el.id || el.className || el.nodeName, el.getBoundingClientRect()])
        const problems = []
        items.forEach(([a, r], i) => {
          if (r.left < 0 || r.top < 0 || r.right > innerWidth || r.bottom > innerHeight)
            problems.push(a + ' outside')
          for (const [b, s] of items.slice(i + 1)) {
            if (r.x < s.right && r.right > s.x && r.y < s.bottom && r.bottom > s.y)
              problems.push(a + '/' + b)
          }
        })
        return { problems, count: items.filter(([a]) => a.includes('marker')).length }
      })
      const name = site + ' ' + width + '×' + height
      assert.deepEqual(result.problems, [], name)
      assert.equal(result.count, site === 'campus' ? 2 : 1, name)
    }
  }
  assert.ok(!loads.some((u) => u.endsWith('.glb')))
  await page.click('#model')
  await page.waitForFunction(() => document.querySelector('#status').textContent.includes('WebGL'))
  assert.equal(await page.locator('#art').getAttribute('aria-pressed'), 'true')
  await page.click('#marker')
  await page.waitForSelector('#details[open]')
  assert.equal(await page.locator('#detail-no').innerText(), '001')
  assert.deepEqual(issues, [])
  console.log(
    'PASS',
    screens.length * sites.length,
    'layouts, no intersecting controls, correct marker count, single initial image, WebGL fallback',
  )
} finally {
  await browser.close()
  await server?.close()
}
