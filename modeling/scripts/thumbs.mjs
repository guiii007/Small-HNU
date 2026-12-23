/** Rebuild navigation pictures without including source photography. */
import sharp from 'sharp'
import { mkdir } from 'node:fs/promises'

await mkdir('public/assets', { recursive: true })
for (const [name, source] of [
  ['hall', 'modeling/art/day.png'],
  ['library', 'modeling/art/002-old-library/day.png'],
  ['pavilion', 'modeling/art/005-chuixiang/day.png'],
  ['literature', 'modeling/art/007-chinese/day.png'],
  ['campus', 'modeling/art/campus/day.png'],
]) {
  await sharp(source)
    .resize({ width: 288 })
    .webp({ quality: 84 })
    .toFile('public/assets/preview-' + name + '.webp')
}
