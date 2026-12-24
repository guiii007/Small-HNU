/** Direct local-file navigation differs from setContent (base URL, MIME and origin). */
import assert from 'node:assert/strict'
import { existsSync } from 'node:fs'
import { pathToFileURL } from 'node:url'
import { chromium } from 'playwright'
import { places } from '../src/data/places.js'

const file = pathToFileURL('build/Small-HNU.html')
const building = process.argv[2] ?? '010'
const target = places[building]
assert.ok(target?.mesh, 'Supply the ID of a building')
file.hash = [building, Object.keys(target.studies ?? {})[0] ?? 'front', 'dusk'].join('/')
const browser = await chromium.launch({
  executablePath:
    process.env.CHROMIUM_PATH || (existsSync('/usr/bin/chromium') ? '/usr/bin/chromium' : undefined),
  args: ['--enable-unsafe-swiftshader', '--use-angle=swiftshader'],
})
try {
  const issues = []
  const page = await browser.newPage({ viewport: { width: 1280, height: 800 }, reducedMotion: 'reduce' })
  page.on('request', (request) => {
    if (/^https?:/.test(request.url())) issues.push(request.url().slice(0, 110))
  })
  page.on('console', (message) => {
    if (message.type() === 'error') issues.push(message.text().slice(0, 110))
  })
  page.on('pageerror', (error) => issues.push(error.message))
  await page.context().setOffline(true)
  await page.goto(file.href, { waitUntil: 'domcontentloaded', timeout: 120000 })
  await page.waitForSelector(
    '#app[data-time="dusk"][data-study] #world[data-place="' +
      building +
      '"][data-quality="full"]:visible',
    { timeout: 60000 },
  )
  await page.locator('#art').click()
  await page.waitForSelector('#painting [data-site="' + building + '"][data-key="dusk"]')
  await page.locator('#places').click()
  const home = building === '001' ? '002' : '001'
  await page.locator('[data-destination="' + home + '"]').click()
  await page.waitForSelector('#painting [data-site="' + home + '"][data-key="dusk"]')
  assert.deepEqual(issues, [])
  console.log(
    'PASS direct offline file',
    file.hash,
    '3D close-up, gallery and destination change without HTTP',
  )
} catch (error) {
  if (!String(error).includes('ERR_BLOCKED_BY_ADMINISTRATOR')) throw error
  console.warn(
    'BLOCKED: file:// navigation was disabled by the browser administrator. Direct opening could not be verified.',
  )
  process.exitCode = 2
} finally {
  await browser.close()
}
