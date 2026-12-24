import test from 'node:test'
import assert from 'node:assert/strict'
import { readFile, stat } from 'node:fs/promises'
import { Box3, Vector3 } from 'three'
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js'
import sharp from 'sharp'
import { combined, places } from '../src/data/places.js'
import { place } from '../src/data/location.js'
import { artFrame, inside } from '../src/controls/map.js'
import { cameraPose } from '../src/scenes/world.js'

const loader = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder)
async function decode(file) {
  const bytes = await readFile('public/' + file)
  const { scene } = await loader.parseAsync(new Uint8Array(bytes).buffer, '')
  return scene
}

test('Both models use a consistent right handed frame and have a clear gap', async () => {
  const [hall, library] = combined
  assert.deepEqual([hall.x, hall.y, hall.z, hall.yaw], [0, 0, 0, 0])
  assert.ok(Math.abs(library.x) < 2 && library.y > 53 && library.y < 56)
  assert.equal(library.yaw, 180)
  assert.equal(library.z, 0)
  const meshes = await Promise.all(
    combined.map(async (plot) => {
      const scene = await decode(places[plot.id].assets.building)
      scene.position.set(plot.x, plot.z, -plot.y)
      scene.rotation.y = (plot.yaw * Math.PI) / 180
      return new Box3().setFromObject(scene, true)
    }),
  )
  const ground = new Box3().setFromObject(await decode(places.campus.assets.garden), true)
  assert.ok(meshes[0].min.z - meshes[1].max.z > 4)
  for (const box of meshes) {
    assert.ok(box.min.x > ground.min.x && box.max.x < ground.max.x)
    assert.ok(box.min.z > ground.min.z && box.max.z < ground.max.z)
  }
  const origin = { anchor: places['001'].anchor, frontBearing: 270, heightDatum: 2 }
  assert.equal(place(origin, {}), null)
  assert.throws(() => place(origin, { anchor: { crs: 'GCJ02' }, frontBearing: 90 }))
  assert.equal(place(origin, { ...origin, heightDatum: 3.4 }).z, 1.4)
})

for (const id of ['002', '005', '007', '009', '010', 'campus']) {
  for (const [part, url] of Object.entries(places[id].assets)) {
    test(id + ' ' + part + ' has colored geometry and the required groups', async (t) => {
      const scene = await decode(url)
      let faces = 0
      for (const obj of scene.children) {
        assert.ok(obj.isMesh && obj.material.vertexColors)
        const { position, normal, color } = obj.geometry.attributes
        assert.ok(position.count === normal.count && color.count === position.count)
        assert.ok(position.array.every(Number.isFinite))
        faces += obj.geometry.index.count / 3
      }
      const size = new Box3().setFromObject(scene, true).getSize(new Vector3())
      if (part === 'motion') {
        assert.deepEqual(
          scene.children.map((m) => m.name).sort(),
          id === 'campus' ? ['Precinct'] : [places[id].ground, places[id].mesh].sort(),
        )
        assert.ok(faces > 10000 && faces < 60000 && (await stat('public/' + url)).size < 900000)
      } else if (id === '010') {
        if (part === 'building') {
          assert.equal(scene.children.length, 37)
          assert.ok(faces > 290000 && faces < 320000)
          assert.ok(
            Math.abs(size.x - 68.876) < 0.08 &&
              Math.abs(size.y - 18.178) < 0.08 &&
              Math.abs(size.z - 30.407) < 0.08,
          )
          assert.ok((await stat('modeling/blender/marxism.blend')).size > 1000000)
          for (const name of [
            'Porch_supports',
            'Stone_volutes',
            'Blue_diamond_frieze',
            'Upper_stone_railing',
            'Lower_stone_railing',
            'Roof_valleys',
            'Cantilever_and_ribs',
            'Vermilion_louvres',
          ])
            assert.ok(scene.getObjectByName(name))
          const strips = new Box3().setFromObject(scene.getObjectByName('Upper_ribbon_glazing'), true)
          assert.ok(strips.max.z < -4 && strips.min.y > 10 && strips.max.x > 9)
        } else {
          assert.ok(faces > 145000 && faces < 168000 && size.x > 96 && size.z > 78)
          assert.ok(scene.getObjectByName('Diamond_railings'))
          const water = new Box3().setFromObject(scene.getObjectByName('Pond_edge'), true)
          assert.ok(water.max.x < -35 && water.min.z < -11 && water.max.z > 31)
        }
      } else if (id === '009') {
        if (part === 'building') {
          assert.equal(scene.children.length, 30)
          assert.ok(faces > 100000 && faces < 118000)
          assert.ok(
            Math.abs(size.x - 54.785) < 0.08 &&
              Math.abs(size.y - 11.726) < 0.08 &&
              Math.abs(size.z - 37.122) < 0.08,
          )
          assert.ok((await stat('modeling/blender/dormitory.blend')).size > 1000000)
          for (const name of [
            'White_roundels',
            'Quadrant_balconies',
            'Carved_guardians',
            'Brick_voussoirs',
            'Banded_entrance_columns',
            'Court_flagstones',
          ]) {
            assert.ok(scene.getObjectByName(name))
          }
          const arcs = new Box3().setFromObject(scene.getObjectByName('Quadrant_balconies'), true)
          assert.ok(arcs.min.x > 22 && arcs.min.y > 4 && arcs.min.z < -9 && arcs.max.z > 9)
        } else {
          assert.ok(faces > 100000 && faces < 146000 && size.x > 86 && size.z > 68)
          assert.ok(scene.getObjectByName('College_marker'))
        }
      } else if (id === '007') {
        assert.equal(scene.children.length, 19)
        if (part === 'building') {
          assert.ok(faces > 150000 && faces < 175000)
          assert.ok(
            Math.abs(size.x - 72.08) < 0.12 &&
              Math.abs(size.y - 13.36) < 0.12 &&
              Math.abs(size.z - 24.28) < 0.12,
          )
          assert.ok((await stat('modeling/blender/literature.blend')).size > 1000000)
          const plaque = scene.children.find((o) => o.name.endsWith('College_inscription'))
          const bounds = new Box3().setFromObject(plaque, true)
          const label = bounds.getSize(new Vector3())
          assert.ok(
            Math.abs(label.x - 4.128) < 0.01 && Math.abs(label.y - 0.638) < 0.01 && bounds.min.y > 11,
          )
          assert.ok(plaque.geometry.index.count > 300)
        } else {
          assert.ok(faces > 125000 && faces < 170000 && size.x > 96 && size.z > 68)
          assert.ok(scene.getObjectByName('Shaded_badminton_court'))
        }
      } else if (id === '005') {
        if (part === 'building') {
          assert.ok(faces > 70000 && faces < 90000 && scene.children.length === 10)
          assert.ok(
            Math.abs(size.x - 7.3) < 0.2 && Math.abs(size.y - 7.52) < 0.1 && Math.abs(size.z - 6.4) < 0.2,
          )
          assert.ok((await stat('modeling/blender/pavilion.blend')).size > 1000000)
        } else {
          assert.ok(faces > 75000 && faces < 95000 && scene.children.length >= 20)
          // Tree crowns overhang the cutaway. Measure the actual base, not the foliage.
          const base = new Box3()
            .setFromObject(scene.getObjectByName('Layered_plinth'), true)
            .getSize(new Vector3())
          assert.ok(Math.abs(base.x - 28) < 0.01 && Math.abs(base.z - 30) < 0.01)
          assert.ok(size.x < 31 && size.z < 33)
          assert.ok(scene.getObjectByName('Twin_masonry_arches'))
        }
      } else if (part === 'building') {
        assert.ok(faces > 160000 && faces < 330000 && scene.children.length >= 16)
        assert.ok(
          Math.abs(size.x - 60.92) < 1 && Math.abs(size.y - 18.82) < 1 && Math.abs(size.z - 33.8) < 1,
        )
        assert.ok((await stat('modeling/blender/library.blend')).size > 1000000)
      } else {
        assert.ok(faces > 75000 && faces < 300000 && scene.children.length >= 19)
        assert.ok(size.x > 88 && size.z > 71)
      }
      t.diagnostic(
        scene.children.length +
          ' groups, ' +
          faces +
          ' triangles, ' +
          (await stat('public/' + url)).size +
          ' bytes',
      )
    })
  }
}
// Minimum unobstructed spans in local metres, derived from the rendered silhouettes.
const minimumFrames = {
  '002': [
    ['front', 61, 19],
    ['side', 34, 19],
    ['top', 61, 34],
  ],
  '005': [
    ['front', 7.5, 8],
    ['side', 6.7, 8],
    ['top', 7.5, 6.7],
  ],
  '007': [
    ['front', 72.2, 15],
    ['side', 24.4, 19],
    ['top', 72.2, 24.4],
    ['portal', 10.8, 14],
  ],
  '009': [
    ['front', 55, 14],
    ['side', 37.2, 15],
    ['rear', 55, 16],
    ['top', 55, 38],
    ['portal', 8.1, 7],
    ['balcony', 16.8, 12],
  ],
  '010': [
    ['front', 69, 22],
    ['side', 30.5, 22],
    ['rear', 69, 23],
    ['top', 69, 30.5],
    ['portal', 12.2, 13],
    ['valley', 26, 21],
  ],
}
for (const id of Object.keys(minimumFrames))
  test(id + ' compositions and study presets fit the viewport', async () => {
    const site = places[id]
    for (const [name, file] of Object.entries(site.images)) {
      const plate = site.plates[name.endsWith('tall') ? 'tall' : 'wide']
      const info = await sharp('public/' + file).metadata()
      assert.deepEqual([info.width, info.height], plate.size)
      assert.ok(inside({ x: info.width / 2, y: info.height / 2 }, plate.footprint))
      assert.ok(!inside({ x: info.width / 2, y: info.height * 0.85 }, plate.footprint))
    }
    for (const [w, h] of [
      [320, 568],
      [360, 800],
      [390, 844],
      [412, 915],
      [768, 1024],
      [1024, 1024],
      [1280, 800],
      [1920, 1080],
      [2560, 1080],
    ]) {
      const ratio = w / h
      const plate = ratio < 0.96 ? site.plates.tall : site.plates.wide
      const { x, y, initial, fit, max } = artFrame(w, h, plate)
      assert.ok(fit <= initial && initial < max)
      for (const [u, v] of plate.footprint) {
        assert.ok(x + u * initial > 0 && x + u * initial < w)
        assert.ok(y + v * initial > 0 && y + v * initial < h)
      }
      for (const [view, width, height] of minimumFrames[id]) {
        const pose = cameraPose(view, ratio, id)
        assert.ok(pose.span > width && pose.span / ratio > height)
      }
    }
  })

test('Joint paintings have separate picks, a neutral lane and all four calibrated images', async () => {
  const site = places.campus
  for (const [name, plate] of Object.entries(site.plates)) {
    const tall = name === 'tall'
    const points = tall
      ? [
          [455, 923],
          [805, 580],
          [666, 740],
        ]
      : [
          [519, 528],
          [1190, 498],
          [837, 475],
        ]
    const pick = ([x, y]) => plate.regions.find((r) => inside({ x, y }, r.footprint))?.id
    assert.deepEqual(points.map(pick), ['001', '002', undefined])
    assert.deepEqual(
      plate.regions.map((r) => r.id),
      combined.map((r) => r.id),
    )
    for (const time of ['day', 'dusk']) {
      const path = site.images[time + (tall ? '-tall' : '')]
      const info = await sharp('public/' + path).metadata()
      assert.deepEqual([info.width, info.height], plate.size)
      assert.ok((await stat('public/' + path)).size < 1500000)
    }
    const sizes = tall
      ? [
          [320, 568],
          [390, 844],
          [768, 1024],
        ]
      : [
          [568, 320],
          [1366, 768],
          [1024, 1024],
          [2560, 1080],
        ]
    for (const [w, h] of sizes) {
      const { initial: s, x, y } = artFrame(w, h, plate)
      for (const [u, v] of plate.regions.flatMap((r) => r.footprint)) {
        assert.ok(x + u * s > 0 && x + u * s < w && y + v * s > 0 && y + v * s < h, w + '×' + h)
      }
    }
  }
})

test('010 artwork leaves the pond and path outside its clickable perimeter', () => {
  const { wide, tall } = places['010'].plates
  for (const [plate, bridge, entrance, lawn] of [
    [wide, [259, 732], [824, 584], [954, 903]],
    [tall, [178, 935], [555, 785], [572, 1037]],
  ]) {
    for (const [u, v] of [bridge, lawn]) assert.ok(!inside({ x: u, y: v }, plate.footprint))
    assert.ok(inside({ x: entrance[0], y: entrance[1] }, plate.footprint))
  }
})
