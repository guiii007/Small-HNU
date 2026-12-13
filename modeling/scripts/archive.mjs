/** Lossless copies of the standalone Cycles camera passes. */
import sharp from 'sharp'
import { mkdir } from 'node:fs/promises'

await mkdir('renders', { recursive: true })
for (const name of ['west', 'south', 'east', 'plan', 'study']) {
  await sharp(`build/${name}.png`).webp({ lossless: true, effort: 5 })
    .toFile(`renders/${name}.webp`)
}
