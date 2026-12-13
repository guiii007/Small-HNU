import { test } from 'node:test'
import assert from 'node:assert/strict'
import { checkFiles, audit, illustrations, models } from '../scripts/check-build.mjs'

test('Export inventory agrees with the registered illustrations and models', async () => {
  await audit('public')
  assert.ok(illustrations.has('assets/campus-dusk-tall.webp'))
  assert.ok(models.has('models/library.glb'))
})

test('Unlisted phone photos and developer data cannot enter a production build', () => {
  for (const file of ['assets/IMG_001.jpg', 'assets/field.webp', 'buildings/inbox/phone.HEIC', '.env']) {
    assert.throws(() => checkFiles([file], true), /未登记/)
    assert.throws(() => checkFiles([file]), /未登记/)
  }
  assert.throws(() => checkFiles(['index.html'], true), /缺少/)
})
