/** Encode one building's four approved paintings without cropping or reprojection. */
import sharp from 'sharp'
import { mkdir, readFile } from 'node:fs/promises'
const dirs = { '001': '001-auditorium', '002': '002-old-library' }
const key = dirs[process.argv[2] ?? '001']
if (!key) throw Error('Choose building 001 or 002')
const asset = JSON.parse(await readFile('buildings/' + key + '/asset.json', 'utf8'))
const source = asset.files['插画原稿']
await mkdir('public/assets', { recursive: true })
for (const [name, file] of Object.entries(asset.plates)) {
  const { width, height, size } = await sharp(source + '/' + name + '.png')
    .webp({ quality: 94, effort: 5, smartSubsample: true })
    .toFile('public/' + file)
  console.log(file, width, height, size)
}
