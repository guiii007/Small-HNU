/** Generate the public directory from per-building records. No image paths from fieldwork are published here. */
import { access, readFile, readdir, writeFile } from 'node:fs/promises'
import assert from 'node:assert/strict'
import { place } from '../src/data/location.js'

const check = process.argv.includes('--check')
async function output(file, content) {
  if (check) assert.equal(await readFile(file, 'utf8'), content, file + ' 需要执行 npm run registry')
  else await writeFile(file, content)
}
const names = (await readdir('buildings')).filter((s) => /^\d{3}-/.test(s)).sort()
const seen = new Set()
const plots = {}
const origin = JSON.parse(await readFile('buildings/001-auditorium/asset.json', 'utf8'))
const directory = []
const rows = []
const photos = await readFile('buildings/PHOTO_LOG.md', 'utf8')
for (const key of names) {
  const dir = 'buildings/' + key
  const a = JSON.parse(await readFile(dir + '/asset.json', 'utf8'))
  assert.ok(key.startsWith(a.id + '-') && !seen.has(a.id) && /^[ABC]$/.test(a.grade), key)
  seen.add(a.id)
  const count = photos.split('\n').filter((l) => l.startsWith('| ' + a.id + ' |')).length
  const files = { 证据卡: a.reference, ...a.files }
  for (const [kind, path] of Object.entries(a.models)) files['GLB · ' + kind] = 'public/' + path
  for (const [kind, path] of Object.entries(a.plates)) files['插画 · ' + kind] = 'public/' + path
  for (const path of [...Object.values(files), dir + '/field-photos/README.md', dir + '/STATUS.md']) {
    assert.ok(!path.includes('..') && !path.startsWith('/'), path)
    await access(path)
  }
  const anchor = a.anchor
  if (anchor && Number.isFinite(a.frontBearing)) plots[a.id] = place(origin, a)
  if (anchor) {
    assert.equal(anchor.crs, 'WGS84')
    assert.ok(
      (a.frontBearing === null || Number.isFinite(a.frontBearing)) &&
        Number.isFinite(anchor.lat) &&
        Number.isFinite(anchor.lon) &&
        anchor.approximate &&
        anchor.source,
    )
  }
  const location = anchor
    ? 'WGS84 外包框中点约 ' +
      anchor.lon.toFixed(5) +
      '°E、' +
      anchor.lat.toFixed(5) +
      '°N，' +
      (a.frontBearing === null ? '朝向待核' : '朝向约 ' + a.frontBearing + '°（从真北顺时针）') +
      '，依据 ' +
      anchor.source +
      '。'
    : '单体坐标和朝向待核。'
  directory.push(
    '| [' +
      a.id +
      ' · ' +
      a.name +
      '](' +
      dir +
      '/README.md) | [上传到 ' +
      key +
      '](' +
      dir +
      '/field-photos/) | ' +
      count +
      ' |',
  )
  rows.push(
    '| [' +
      a.id +
      '](' +
      dir +
      '/STATUS.md) | ' +
      [a.grade, a.state, a.model, a.artReview, a.next, a.integration].join(' | ') +
      ' |',
  )
  await output(
    dir + '/README.md',
    [
      '# ' + a.id + ' · ' + a.name,
      '',
      '[手机实拍上传目录](field-photos/) · [返修记录](STATUS.md) · [现场任务](../../FIELDWORK.md) · [回到台账](../../BUILDING_REGISTRY.md)',
      '',
      '**' + a.grade + ' 级资料**　' + a.state + '。' + a.model + '。' + a.next + '待核。',
      '',
      location + (a.heightDatum == null ? '无实测高程。' : ''),
      '',
      '## 资产入口',
      '',
      ...Object.entries(files).map(([name, path]) => '- [' + name + '](../../' + path + ')'),
      '',
      '资产路径、地理锚点和完成度在 [asset.json](asset.json) 维护。修改后运行 `npm run registry` 更新本页及总表。',
      '',
    ].join('\n'),
  )
}
const header = `# 建筑台账与实拍上传入口

拍好后点表格中的**上传目录**，选择 **Add file → Upload files**，挑选照片，再点 **Commit changes**。可多选，文件名和顺序随意。如果目录尚未合并到默认分支，先切到 \`work\`。**不知道楼名或没在表中，放进[待整理目录](buildings/inbox/)。**

这里是公开仓库。只传自己拍摄、愿意永久公开且没有隐私问题的照片，检查人物、车牌和定位。参见[上传说明](buildings/README.md)和[现场清单](FIELDWORK.md)。

| 编号和名称 | 照片上传目录 | 已核照片数 |
| --- | --- | ---: |`
const legend = `## 开发进度

编号点进返修记录。已核数来自[实拍复核日志](buildings/PHOTO_LOG.md)，待判读照片用 \`npm run photos:remote\` 检查。楼栋总评与单个构件的可信度分别管理。

| 编号 | 资料 | 开发状态 | 建模进度 | 美术检查 | 待核与优化 | 场景 |
| --- | --- | --- | --- | --- | --- | --- |`
const footer = `- **A**　多方向证据充分，可细化主次构件。
- **B**　主体可确认，先做有依据的部分。遮挡、背面与尺寸分别标注。
- **C**　资料稀少，先存档或只放已确认的轮廓。避免猜建。

编号永久保留。由各目录的 \`asset.json\` 与实拍日志生成，更新请运行 \`npm run registry\`。`
await output(
  'BUILDING_REGISTRY.md',
  [header, ...directory, '', legend, ...rows, '', footer, ''].join('\n'),
)
await output('src/data/placements.json', JSON.stringify(plots, null, 2) + '\n')
console.log(names.length, check ? '栋档案及链接已核对' : '栋档案与总表已生成')
