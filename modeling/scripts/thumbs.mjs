/** Rebuild navigation pictures without including source photography. */
import { jobs } from './assets.mjs'
import sharp from 'sharp'
import { mkdir } from 'node:fs/promises'

await mkdir('public/assets', { recursive: true })
for (const { thumbnail: name, art } of Object.values(jobs)) {
  const source = art + '/day.png'
  await sharp(source)
    .resize({ width: 288 })
    .webp({ quality: 84 })
    .toFile('public/assets/preview-' + name + '.webp')
}
