/** Keep photo folders, developer notes and unexpected files out of both exports. */
import assert from 'node:assert/strict'
import { readdir, readFile } from 'node:fs/promises'
import { pathToFileURL } from 'node:url'
import { places } from '../src/data/places.js'

export const illustrations = new Set()
export const models = new Set()
for (const place of Object.values(places)) {
  for (const file of Object.values(place.images)) illustrations.add(file)
  illustrations.add('assets/' + place.thumbnail)
  for (const file of Object.values(place.assets)) models.add(file)
}
for (const file of illustrations) assert.match(file, /^assets\/[a-z-]+\.webp$/)
for (const file of models) assert.match(file, /^models\/[a-z-]+\.glb$/)
const entries = [
  ...illustrations,
  ...models,
  'fonts/title.ttf',
  'fonts/OFL.txt',
  'seal.svg',
  'THIRD_PARTY_NOTICES.txt',
  '.nojekyll',
]
async function walk(dir, prefix = '') {
  const files = []
  for (const item of await readdir(dir, { withFileTypes: true })) {
    assert.ok(!item.isSymbolicLink(), 'Unexpected link in site content')
    if (item.isDirectory()) files.push(...(await walk(dir + '/' + item.name, prefix + item.name + '/')))
    else files.push(prefix + item.name)
  }
  return files
}
export function checkFiles(paths, built = false) {
  const expected = new Set(entries)
  if (built) expected.add('index.html')
  const chunks = new Set()
  for (const file of paths) {
    if (expected.delete(file)) continue
    if (built && /^assets\/(?:index|world|math|webgl)-[A-Za-z0-9_-]+\.(?:js|css)$/.test(file)) {
      chunks.add(file)
      continue
    }
    throw Error('发现未登记的发布文件，请复核 public 和构建目录。')
  }
  assert.equal(expected.size, 0, '缺少发布文件 ' + [...expected].join(', '))
  if (built) assert.ok(chunks.size >= 2, '未找到网页资源')
}
export async function audit(dir) {
  assert.ok(['public', 'dist'].includes(dir))
  const paths = await walk(dir)
  checkFiles(paths, dir === 'dist')
  if (dir === 'dist') {
    for (const file of entries) {
      const [source, built] = await Promise.all([readFile('public/' + file), readFile('dist/' + file)])
      assert.ok(source.equals(built), '发布文件发生变化 ' + file)
    }
  }
  console.log(dir, paths.length, '项，资源清单通过')
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href)
  await audit(process.argv[2] ?? 'public')
