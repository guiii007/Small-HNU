/** Lossless copies of the standalone Cycles camera passes and scenery renders. */
import sharp from 'sharp'
import { copyFile, mkdir } from 'node:fs/promises'

const id = process.argv[2] ?? '001'
if (!['001', '002'].includes(id)) throw Error('Choose building 001 or 002')
const prefix = id === '002' ? 'library-' : ''
const output = id === '002' ? 'renders/002-old-library' : 'renders'
await mkdir(output, { recursive: true })
for (const name of ['west', 'south', 'east', 'plan', 'study']) {
  await sharp(`build/${prefix}${name}.png`)
    .webp({ lossless: true, effort: 5 })
    .toFile(`${output}/${name}.webp`)
}
for (const name of ['island', 'plate']) {
  await copyFile(`build/${prefix}${name}.png`, `${output}/${name}.png`)
}
