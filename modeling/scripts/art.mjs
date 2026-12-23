/** Encode one building's four approved paintings without cropping or reprojection. */
import { job } from './assets.mjs'
import sharp from 'sharp'
import { mkdir, readFile } from 'node:fs/promises'
const id = process.argv[2] ?? '001'
const { dir: key, art } = job(id)
const asset = key ? JSON.parse(await readFile('buildings/' + key + '/asset.json', 'utf8')) : null
const source = asset?.files['插画原稿'] ?? art
const plates = asset?.plates ?? (await import('../../src/data/campus.js')).images
await mkdir('public/assets', { recursive: true })
for (const [name, file] of Object.entries(plates)) {
  const { width, height, size } = await sharp(source + '/' + name + '.png')
    .webp({ quality: 94, effort: 5, smartSubsample: true })
    .toFile('public/' + file)
  console.log(file, width, height, size)
}
