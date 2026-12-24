/** A photo-free, editable scene from one Git revision. Run from the project root. */
import { execFileSync } from 'node:child_process'
import assert from 'node:assert/strict'
import { mkdir, mkdtemp, rename, rm, writeFile } from 'node:fs/promises'
import { job } from '../modeling/scripts/assets.mjs'

const id = process.argv[2]
const { dir, output, models, art, views } = job(id)
if (!dir) throw Error('请选择单栋建筑编号')
const git = (...args) => execFileSync('git', args, { encoding: 'utf8' }).trim()
const commit = git('rev-parse', 'HEAD')
const record = 'buildings/' + dir + '/asset.json'
const asset = JSON.parse(git('show', commit + ':' + record))
const [name, ground, motion] = models
const shots = git('ls-tree', '-r', '--name-only', commit, 'renders/web')
  .split('\n')
  .filter((file) => {
    if (!/^renders\/web\/[a-z0-9-]+\.jpg$/.test(file)) return false
    if (id === '001') return /\/(desktop|dusk|story|phone|model)(-.*)?\.jpg$/.test(file)
    return file.startsWith('renders/web/' + name + '-') || file === 'renders/web/' + name + '.jpg'
  })
const files = [
  record,
  'buildings/' + dir + '/STATUS.md',
  'modeling/scripts/build.py',
  'modeling/blender/' + name + '.blend',
  ...git('ls-tree', '-r', '--name-only', commit, 'modeling/components')
    .split('\n')
    .filter((f) => /^modeling\/components\/[a-z_]+\.py$/.test(f)),
  'modeling/fonts/OFL.txt',
  'modeling/fonts/plaque.otf',
  'modeling/fonts/signs.otf',
  ...views.map((v) => output + '/' + v + '.webp'),
  ...['plate', 'island'].map((v) => output + '/' + v + '.png'),
  ...['day', 'day-tall', 'dusk', 'dusk-tall'].map((v) => art + '/' + v + '.png'),
  'public/THIRD_PARTY_NOTICES.txt',
  'public/fonts/OFL.txt',
  ...models.map((m) => 'public/models/' + m + '.glb'),
  ...shots,
]
assert.equal(asset.id, id)
assert.deepEqual(
  Object.values(asset.models),
  models.map((m) => 'models/' + m + '.glb'),
)
assert.ok(files.every((f) => /^[a-z0-9/_-]+\.[a-z0-9]+$/i.test(f)))
const folder = 'Small-HNU-' + id
const url = 'https://github.com/guiii007/Small-HNU/tree/' + commit
const readme = [
  '方寸湖大 · ' + id + ' ' + asset.name,
  '打开 modeling/blender/' +
    name +
    '.blend 可编辑楼体和独立底座。使用 Blender 4.3.2，渲染与导出命令在解压目录中运行，需将 blender 加入 PATH。',
  'blender -b --factory-startup --python-exit-code 1 -P modeling/scripts/build.py -- --building ' +
    id +
    ' --export --views plate island ' +
    views.join(' ') +
    ' --width 1440 --samples 14',
  '结果在 build 目录。只保留 --views study 可单独检查斜视效果。增加 --save 会覆盖同名工程，请另存手工修改。',
  '网页压缩模型在 public/models。' +
    name +
    '.glb 与 ' +
    ground +
    '.glb 共用原点，' +
    motion +
    '.glb 为动态简模。网页需支持 Meshopt。',
  '仅打包已提交的工程、建模组件与该栋的模型和图像。未附现场照片。插画为原创三维底图的 AI 辅助绘制。网页与其他楼栋可通过源码链接获取。',
  '未确认部分包括' + asset.next + '。拍摄记录及完整资料链接见源码内的台账。',
  '在线查看 https://guiii007.github.io/Small-HNU/#' + id,
  '对应源码 ' + url,
  '非官方、非商业校园文化与数字艺术项目，与湖南大学官方无隶属关系。',
  '地理参考 © OpenStreetMap contributors https://www.openstreetmap.org/copyright',
].join('\r\n')
await mkdir('build', { recursive: true })
const temp = await mkdtemp('build/scene-')
try {
  const note = temp + '/README.txt'
  await writeFile(note, '\ufeff' + readme)
  git(
    'archive',
    '--format=zip',
    '--prefix=' + folder + '/',
    '--output=' + temp + '/bundle.zip',
    '--add-file=' + note,
    commit,
    '--',
    ...files,
  )
  await rename(temp + '/bundle.zip', 'build/' + folder + '.zip')
  console.log('build/' + folder + '.zip', commit, files.length + 1, '项')
} finally {
  await rm(temp, { recursive: true, force: true })
}
