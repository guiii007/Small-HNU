/** Web encodings of the four approved paintings. No crop or re-projection. */
import sharp from 'sharp'
import { mkdir } from 'node:fs/promises'

await mkdir('public/assets', { recursive: true })
for (const name of ['day', 'day-tall', 'dusk', 'dusk-tall']) {
  const { width, height, size } = await sharp(`modeling/art/${name}.png`)
    .webp({ quality: 94, effort: 5, smartSubsample: true })
    .toFile(`public/assets/${name}.webp`)
  console.log(name, width, height, size)
}
