import assert from 'node:assert/strict'
import { readFile, stat } from 'node:fs/promises'
import test from 'node:test'
import { Box3, Vector3 } from 'three'
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js'
import sharp from 'sharp'
import { artFrame, inside } from '../src/controls/map.js'
import { cameraPose } from '../src/scenes/world.js'
import { hall, plates } from '../src/data/auditorium.js'

for (const [part, url] of Object.entries(hall.assets)) {
  test(`Three.js can decode ${part} including geometry, material and pigment`, async (t) => {
    const file = await readFile('public/' + url)
    assert.ok(file.length > 1e5 && file.length < 5e6)
    const loader = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder)
    const { scene } = await loader.parseAsync(new Uint8Array(file).buffer, '')
    const groups = scene.children
    const bounds = new Box3().setFromObject(scene, true).getSize(new Vector3())
    let triangles = 0
    for (const obj of groups) {
      assert.ok(obj.isMesh && obj.material.vertexColors)
      const { position, normal, color } = obj.geometry.attributes
      assert.ok(position.count > 0 && position.count === normal.count && position.count === color.count)
      assert.ok(position.array.every(Number.isFinite))
      triangles += obj.geometry.index.count / 3
    }
    t.diagnostic(`${groups.length} batches, ${triangles} triangles, ${file.length} bytes`)
    if (part === 'building') {
      assert.ok(groups.length >= 14)
      assert.ok(triangles > 150000 && triangles < 350000)
      assert.ok(
        Math.abs(bounds.x - 31.64) < 1 &&
          Math.abs(bounds.y - 21.95) < 1 &&
          Math.abs(bounds.z - 61.48) < 1,
      )
      assert.ok(groups.some((g) => g.name.includes('vermilion')))
    } else if (part === 'motion') {
      assert.deepEqual(groups.map((obj) => obj.name).sort(), ['Auditorium', 'Garden'])
      assert.ok(file.length < 1e6 && triangles < 60000)
      const building = new Box3()
        .setFromObject(scene.getObjectByName('Auditorium'), true)
        .getSize(new Vector3())
      assert.ok(Math.abs(building.x - 31.64) < 1 && Math.abs(building.z - 61.48) < 1)
      assert.ok(bounds.x > 63 && bounds.z > 89)
    } else {
      assert.ok(triangles > 50000 && triangles < 300000)
      assert.ok(bounds.x > 63 && bounds.z > 89)
      assert.ok(groups.some((g) => g.name.includes('Canopy')))
    }
  })
}
test('Editable model is present and populated', async () => {
  const info = await stat('modeling/blender/auditorium.blend')
  assert.ok(info.size > 1e6)
})
for (const [name, plate] of Object.entries(plates)) {
  test(`${name} paintings and hit geometry remain registered`, async () => {
    const [w, h] = plate.size
    for (const time of ['day', 'dusk']) {
      const path = 'public/assets/' + time + (name === 'wide' ? '' : '-tall') + '.webp'
      const info = await sharp(path).metadata()
      assert.deepEqual([info.width, info.height], [w, h])
      assert.ok((await stat(path)).size < 1500000)
    }
    assert.ok(inside({ x: w / 2, y: h / 2 }, plate.footprint))
    assert.ok(!inside({ x: w * 0.12, y: h * 0.31 }, plate.footprint))
    assert.ok(!inside({ x: w * 0.9, y: h * 0.82 }, plate.footprint))
  })
}
test('The whole building fits on common phones, laptops, tablets and widescreen displays', () => {
  for (const [w, h] of [
    [320, 568],
    [360, 800],
    [390, 844],
    [768, 1024],
    [820, 390],
    [1366, 768],
    [1440, 900],
    [2560, 1080],
  ]) {
    const ratio = w / h
    const plate = ratio < 0.96 ? plates.tall : plates.wide
    const { x, y, initial, fit, max } = artFrame(w, h, plate)
    assert.ok(fit <= initial && initial < max)
    for (const [u, v] of plate.footprint) {
      assert.ok(x + u * initial > 0 && x + u * initial < w, `horizontal ${w}x${h}`)
      assert.ok(y + v * initial > 0 && y + v * initial < h, `vertical ${w}x${h}`)
    }
    for (const [view, width, height] of [
      ['front', 32, 23],
      ['side', 62, 24],
      ['top', 32, 62],
    ]) {
      const pose = cameraPose(view, ratio)
      assert.ok(pose.span > width && pose.span / ratio > height)
    }
  }
})
