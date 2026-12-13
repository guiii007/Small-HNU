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
const names = process.argv.slice(2)
for (const name of names.length ? names : ['auditorium', 'garden', 'motion']) {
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
