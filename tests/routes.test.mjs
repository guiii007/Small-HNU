import test from 'node:test'
import assert from 'node:assert/strict'
import { destinationFor, addressFor } from '../src/data/routes.js'
import { places } from '../src/data/places.js'
import { cameraPose } from '../src/scenes/world.js'
import { jobs } from '../modeling/scripts/assets.mjs'

test('Every share link round trips to a real camera for that building', () => {
  assert.deepEqual(Object.keys(jobs).sort(), Object.keys(places).sort())
  for (const [id, place] of Object.entries(places)) {
    assert.equal('assets/preview-' + jobs[id].thumbnail + '.webp', 'assets/' + place.thumbnail)
    assert.deepEqual(
      jobs[id].models.map((m) => 'models/' + m + '.glb'),
      Object.values(place.assets),
    )
    for (const night of [true, false]) {
      const views = [null, 'home']
      if (place.mesh) views.push('front', 'side', 'top', ...Object.keys(place.studies ?? {}))
      for (const view of views) {
        const route = destinationFor(addressFor(id, night, view))
        assert.deepEqual(route, { id, night, view })
        if (view)
          for (const aspect of [0.46, 1, 1.6, 2.37]) {
            assert.ok(Object.values(cameraPose(view, aspect, id)).every(Number.isFinite))
          }
      }
    }
  }
})

test('A missing camera or invalid site cannot supply a path to the loader', () => {
  for (const hash of ['', '#undefined', '#constructor', '#../../etc', '#x/portal/dusk'])
    assert.deepEqual(destinationFor(hash), { id: '001', night: false, view: null })
  assert.deepEqual(destinationFor('#campus/side'), { id: 'campus', night: false, view: null })
  assert.deepEqual(destinationFor('#007/balcony/dusk'), { id: '007', night: true, view: null })
  assert.equal(destinationFor('#009/portal').view, 'portal')
  assert.equal(cameraPose('balcony', 1, '009').x, 24.4)
})
