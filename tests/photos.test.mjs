import { test } from 'node:test'
import assert from 'node:assert/strict'
import { tmpdir } from 'node:os'
import { join, resolve } from 'node:path'
import { mkdir, mkdtemp, writeFile, rm, readdir } from 'node:fs/promises'
import { execFileSync } from 'node:child_process'
import sharp from 'sharp'
import { candidate, reviewed } from '../scripts/photos.mjs'
test('photo inbox accepts phone filenames and ignores generated art', () => {
  assert.equal(
    candidate('buildings/002-old-library/field-photos/随手拍 01.HEIC'),
    '002-old-library/field-photos',
  )
  assert.equal(candidate('buildings/inbox/IMG_1.Jpeg'), 'inbox')
  assert.ok(candidate('错放/IMG.AVIF'))
  for (const file of [
    'buildings/inbox/README.md',
    'renders/web/desktop.jpg',
    'modeling/art/day.png',
    'public/assets/day.webp',
    '.private/review/a.jpg',
  ])
    assert.equal(candidate(file), null)
  assert.throws(() => reviewed('| 001 | F001 | not-a-real-hash |'))
})
test('remote upload, local duplicate, EXIF-free proof and review without switching branches', async (t) => {
  const tmp = await mkdtemp(join(tmpdir(), 'small-hnu-'))
  t.after(() => rm(tmp, { force: true, recursive: true }))
  const remote = join(tmp, 'source')
  const local = join(tmp, 'review')
  const dir = 'buildings/001-auditorium/field-photos'
  const script = resolve('scripts/photos.mjs')
  const git = (cwd, ...args) =>
    execFileSync('git', ['-c', 'user.name=Test', '-c', 'user.email=test@example.invalid', ...args], {
      cwd,
      encoding: 'utf8',
      stdio: ['ignore', 'pipe', 'pipe'],
    }).trim()
  const scan = () =>
    execFileSync(process.execPath, [script, '--remote', '--proofs'], {
      cwd: local,
      encoding: 'utf8',
      stdio: ['ignore', 'pipe', 'pipe'],
    })
  await mkdir(join(remote, dir), { recursive: true })
  await writeFile(join(remote, 'buildings/PHOTO_LOG.md'), '# Photos\n')
  git(remote, 'init', '-b', 'main')
  git(remote, 'add', 'buildings')
  git(remote, 'commit', '-m', 'start')
  git(tmp, 'clone', remote, local)
  const initial = git(local, 'rev-parse', 'HEAD')
  const buf = await sharp({ create: { width: 96, height: 60, channels: 3, background: '#337755' } })
    .withExif({ IFD0: { Artist: 'EXAMPLE' } })
    .jpeg()
    .toBuffer()
  assert.ok((await sharp(buf).metadata()).exif)
  const file = dir + '/手机随拍 01.JPG'
  await writeFile(join(remote, file), buf)
  git(remote, 'add', file)
  git(remote, 'commit', '-m', 'sample')
  const oid = git(remote, 'hash-object', file)
  assert.match(scan(), /独有图片 1，待核 1/)
  assert.equal(git(local, 'rev-parse', 'HEAD'), initial)
  const proof = join(local, '.private/review/' + oid + '.jpg')
  assert.equal((await sharp(proof).metadata()).exif, undefined)
  await mkdir(join(local, 'buildings/inbox'))
  await writeFile(join(local, 'buildings/inbox/IMG_1234.jpeg'), buf)
  assert.match(scan(), /2 个路径/)
  assert.equal((await readdir(join(local, '.private/review'))).length, 1)
  await writeFile(join(local, 'buildings/PHOTO_LOG.md'), '| 001 | F001 | ' + oid + ' | W1 |\n')
  assert.match(scan(), /独有图片 1，待核 0/)
})
