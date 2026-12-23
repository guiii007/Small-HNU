/** Lossless copies of the standalone Cycles camera passes and scenery renders. */
import sharp from 'sharp'
import { copyFile, mkdir } from 'node:fs/promises'

const id = process.argv[2] ?? '001'
if (id === 'campus') {
  await mkdir('renders/campus', { recursive: true })
  for (const view of ['island', 'plan', 'plate', 'portrait']) {
    await copyFile(`build/precinct-${view}.png`, `renders/campus/${view}.png`)
  }
  process.exit(0)
}
const cameras = ['west', 'south', 'east', 'plan', 'study']
const jobs = {
  '001': ['', 'renders', cameras],
  '002': ['library-', 'renders/002-old-library', cameras],
  '005': ['pavilion-', 'renders/005-chuixiang', ['front', 'side', 'rear', 'plan', 'study', 'bridge']],
  '007': ['literature-', 'renders/007-chinese', ['front', 'side', 'rear', 'plan', 'study', 'portal']],
}
if (!Object.hasOwn(jobs, id)) throw Error('Choose 001, 002, 005, 007 or campus')
const [prefix, output, views] = jobs[id]
await mkdir(output, { recursive: true })
for (const name of views) {
  await sharp(`build/${prefix}${name}.png`)
    .webp({ lossless: true, effort: 5 })
    .toFile(`${output}/${name}.webp`)
}
for (const name of ['island', 'plate']) {
  await copyFile(`build/${prefix}${name}.png`, `${output}/${name}.png`)
}
