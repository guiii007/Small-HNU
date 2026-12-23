/** Encode one building's four approved paintings without cropping or reprojection. */
import sharp from 'sharp'
import { mkdir, readFile } from 'node:fs/promises'
const dirs = {
  '001': '001-auditorium',
  '002': '002-old-library',
  '005': '005-chuixiang',
  '007': '007-chinese',
}
const id = process.argv[2] ?? '001'
const key = dirs[id]
if (!key && id !== 'campus') throw Error('Choose building 001, 002, 005, 007 or campus')
const asset = key ? JSON.parse(await readFile('buildings/' + key + '/asset.json', 'utf8')) : null
const source = asset?.files['插画原稿'] ?? 'modeling/art/campus'
const plates = asset?.plates ?? (await import('../../src/data/campus.js')).images
await mkdir('public/assets', { recursive: true })
for (const [name, file] of Object.entries(plates)) {
  const { width, height, size } = await sharp(source + '/' + name + '.png')
    .webp({ quality: 94, effort: 5, smartSubsample: true })
    .toFile('public/' + file)
  console.log(file, width, height, size)
}
