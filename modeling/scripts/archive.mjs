/** Lossless copies of the standalone Cycles camera passes and scenery renders. */
import { job } from './assets.mjs'
import sharp from 'sharp'
import { copyFile, mkdir } from 'node:fs/promises'

const id = process.argv[2] ?? '001'
const { prefix, output, views } = job(id)
await mkdir(output, { recursive: true })
for (const name of views) {
  await sharp(`build/${prefix}${name}.png`)
    .webp({ lossless: true, effort: 5 })
    .toFile(`${output}/${name}.webp`)
}
for (const name of id === 'campus' ? ['island', 'plan', 'plate', 'portrait'] : ['island', 'plate']) {
  await copyFile(`build/${prefix}${name}.png`, `${output}/${name}.png`)
}
