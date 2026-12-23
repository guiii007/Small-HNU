/** Pack Blender's desktop GLBs for browsers without a platform-specific CLI. */
import { mkdir, stat } from 'node:fs/promises'
import { resolve } from 'node:path'
import { NodeIO } from '@gltf-transform/core'
import { ALL_EXTENSIONS } from '@gltf-transform/extensions'
import { dedup, meshopt, prune, weld } from '@gltf-transform/functions'
import { MeshoptEncoder } from 'meshoptimizer'

await MeshoptEncoder.ready
const io = new NodeIO()
  .registerExtensions(ALL_EXTENSIONS)
  .registerDependencies({ 'meshopt.encoder': MeshoptEncoder })

await mkdir('public/models', { recursive: true })
const options = {
  '001': ['auditorium', 'garden', 'motion'],
  '002': ['library', 'court', 'library-motion'],
  '005': ['pavilion', 'pond', 'pavilion-motion'],
  '007': ['literature', 'quad', 'literature-motion'],
  campus: ['precinct', 'precinct-motion'],
}
const key = process.argv[2] ?? '001'
if (!Object.hasOwn(options, key)) throw Error('Choose 001, 002, 005, 007 or campus')
for (const name of options[key]) {
  const source = resolve('build', name + '.glb')
  const target = resolve('public/models', name + '.glb')
  const doc = await io.read(source)
  await doc.transform(
    dedup(),
    weld(),
    prune(),
    meshopt({ encoder: MeshoptEncoder, level: 'high', quantizePosition: 16, quantizeColor: 8 }),
  )
  await io.write(target, doc)
  console.log(name, (await stat(source)).size, '→', (await stat(target)).size, 'bytes')
}
