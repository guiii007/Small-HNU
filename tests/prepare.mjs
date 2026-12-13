import { chromium } from 'playwright'
import { existsSync } from 'node:fs'
import { readFile } from 'node:fs/promises'
import assert from 'node:assert/strict'
import sharp from 'sharp'
const browser = await chromium.launch({
  executablePath:
    process.env.CHROMIUM_PATH || (existsSync('/usr/bin/chromium') ? '/usr/bin/chromium' : undefined),
})
try {
  const p = await browser.newPage({ viewport: { width: 375, height: 720 } })
  await p.context().setOffline(true)
  const requests = []
  p.on('request', (r) => {
    if (/^https?:/i.test(r.url())) requests.push(r.url())
  })
  await p.setContent(await readFile('buildings/prepare.html', 'utf8'))
  const img = await sharp({ create: { width: 130, height: 70, channels: 3, background: '#136C57' } })
    .withExif({ IFD0: { Artist: 'EXAMPLE' } })
    .jpeg()
    .toBuffer()
  await p.locator('input').setInputFiles([
    { name: 'private.jpg', mimeType: 'image/jpeg', buffer: img },
    { name: 'bad.jpg', mimeType: 'image/jpeg', buffer: Buffer.from('bad') },
  ])
  await p.waitForSelector('#clear:enabled')
  assert.equal(await p.locator('article').count(), 2)
  assert.equal(await p.locator('a').count(), 1)
  const link = p.locator('a')
  assert.match(await link.getAttribute('download'), /^HNU-\w+-01\.jpg$/)
  const download = p.waitForEvent('download')
  await link.click()
  const meta = await sharp(await (await download).path()).metadata()
  assert.equal(meta.exif, undefined)
  assert.equal(meta.width, 130)
  assert.equal(meta.height, 70)
  assert.equal(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true)
  await p.locator('#clear').click()
  assert.equal(await p.locator('article').count(), 0)
  assert.deepEqual(requests, [])
  console.log('PASS offline photo tool, metadata removal, invalid file and cleanup')
} finally {
  await browser.close()
}
