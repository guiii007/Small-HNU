/** Read-only inventory of fieldwork. Optional remote fetch updates remote refs only.
 * Optional private review copies have neutral filenames and no metadata.
 */
import { execFileSync } from 'node:child_process'
import { mkdir, readFile, lstat, writeFile } from 'node:fs/promises'
import { extname } from 'node:path'
import { pathToFileURL } from 'node:url'

const git = (args, binary = false) =>
  execFileSync('git', args, { encoding: binary ? null : 'utf8', maxBuffer: 100 * 1024 * 1024 })
const lines = (s) => s.split('\0').filter(Boolean)
const format = /\.(?:jpe?g|jpe|png|heic|heif|hif|avif|webp|tiff?|dng|jxl|bmp)$/i
const project = /^(?:renders|modeling\/art|public\/assets|public\/fonts|docs\/screenshots)\//
const target = /^buildings\/(\d{3}-[^/]+\/field-photos|inbox)\//
export function candidate(file) {
  if (!format.test(file) || project.test(file) || file.startsWith('.private/')) return null
  return target.exec(file)?.[1] || '目录外，请判断内容'
}
export function reviewed(log) {
  const done = new Set()
  for (const line of log.split('\n')) {
    if (!/^\| \d{3} \|/.test(line)) continue
    const [, number, id, oid] = line.split('|').map((s) => s.trim())
    if (!/^F[\w-]+$/.test(id) || !/^(?:[0-9a-f]{40}|[0-9a-f]{64})$/.test(oid) || done.has(oid))
      throw new Error('实拍日志问题，请检查楼号、证据号或重复的 Git 对象 ID。' + number)
    done.add(oid)
  }
  return done
}
async function remoteRefs() {
  const refs = git(['ls-remote', '--heads', 'origin'])
    .trim()
    .split('\n')
    .filter(Boolean)
    .map((line) => line.split('\t')[1].slice('refs/heads/'.length))
    .filter((name) => name !== 'gh-pages')
  if (!refs.length) throw new Error('没有取得源分支，请检查 origin')
  git([
    'fetch',
    '--no-tags',
    'origin',
    ...refs.map((r) => 'refs/heads/' + r + ':refs/remotes/origin/' + r),
  ])
  return refs.map((r) => 'refs/remotes/origin/' + r)
}
async function proof(entry) {
  const sharp = (await import('sharp')).default
  const { oid, source } = entry
  const input = source.file ? await readFile(source.file) : git(['cat-file', 'blob', oid], true)
  let pic
  if (/^\.(heic|hif|heif)$/i.test(entry.ext)) {
    const decode = (await import('heic-decode')).default
    const { width, height, data } = await decode({ buffer: input })
    pic = sharp(Buffer.from(data), { raw: { width, height, channels: 4 } })
  } else {
    pic = sharp(input, { limitInputPixels: 120000000 }).rotate()
  }
  const name = '.private/review/' + oid + '.jpg'
  const buf = await pic
    .resize(1600, 1600, { fit: 'inside', withoutEnlargement: true })
    .jpeg({ quality: 91 })
    .toBuffer()
  await mkdir('.private/review', { recursive: true, mode: 0o700 })
  await writeFile(name, buf, { mode: 0o600 })
  console.log('  本地观察副本 ' + name)
}
export async function scan({ remote = false, proofs = false } = {}) {
  const done = reviewed(await readFile('buildings/PHOTO_LOG.md', 'utf8'))
  const entries = new Map()
  const add = (oid, file, ref, source) => {
    const folder = candidate(file)
    if (!folder) return
    const item = entries.get(oid) ?? {
      oid,
      ext: extname(file),
      source,
      folders: new Set(),
      refs: new Set(),
      paths: new Set(),
    }
    item.folders.add(folder)
    item.refs.add(ref)
    item.paths.add(file)
    entries.set(oid, item)
  }
  const refs = remote ? await remoteRefs() : []
  for (const ref of refs) {
    const short = ref.slice('refs/remotes/'.length)
    const tip = git(['rev-parse', ref]).trim()
    console.log(short + ' ' + tip.slice(0, 12))
    for (const line of lines(git(['ls-tree', '-rz', tip]))) {
      const i = line.indexOf('\t')
      const [mode, type, oid] = line.slice(0, i).split(' ')
      if (type === 'blob' && mode.startsWith('100')) add(oid, line.slice(i + 1), short, { ref })
    }
  }
  for (const file of lines(git(['ls-files', '--cached', '--others', '--exclude-standard', '-z']))) {
    if (!candidate(file)) continue
    const info = await lstat(file).catch((e) => {
      if (e.code !== 'ENOENT') throw e
    })
    if (!info?.isFile()) continue
    const oid = git(['hash-object', '--no-filters', '--', file]).trim()
    add(oid, file, '本地', { file })
  }
  let pending = 0,
    failed = 0
  for (const item of entries.values()) {
    if (done.has(item.oid)) continue
    pending++
    console.log(
      '待核 ' +
        item.oid +
        ' ' +
        [...item.folders].join('、') +
        ' ' +
        item.paths.size +
        ' 个路径 [' +
        [...item.refs].join(', ') +
        ']',
    )
    if (proofs) {
      try {
        await proof(item)
      } catch {
        failed++
        console.warn('  未能解码，请在本地核查格式、Git LFS 和可用内存。原件未改动。')
      }
    }
  }
  console.log('独有图片 ' + entries.size + '，待核 ' + pending + '，生成观察副本失败 ' + failed)
  if (failed) process.exitCode = 1
  return { unique: entries.size, pending, failed }
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  await scan({ remote: process.argv.includes('--remote'), proofs: process.argv.includes('--proofs') })
}
