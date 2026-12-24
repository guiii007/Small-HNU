import { asset } from '../asset.js'
import * as THREE from 'three'
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js'
import { shadow } from './shadow.js'
import { glass, motionMaterial } from './motion.js'
import { combined, places } from '../data/places.js'
import { clamp } from '../controls/map.js'

const radians = THREE.MathUtils.degToRad

// Orthographic presets use measured model extents, not geographic coordinates.
export function cameraPose(name, ratio, id = '001') {
  const phone = ratio < 0.79
  const presets = {
    '001': {
      home: phone ? [22, 43, 92, 78, 5] : [32, 29, 101, 77, 3.1],
      front: [0, 3, 42, 34, 9.7],
      side: [90, 6, 74, 39, 9.8],
      top: [0, 89.99, 46, 81, 0],
    },
    '002': {
      home: phone ? [-17, 42, 106, 78, 4] : [-24, 29, 114, 76, 2.8],
      front: [0, 3, 72, 34, 8.8],
      side: [-90, 5, 44, 33, 9.2],
      top: [0, 89.99, 77, 48, 0],
    },
    '005': {
      home: phone ? [21, 40, 40, 43, 1.1] : [32, 30, 43, 30, 1.1],
      front: [0, 3, 10.2, 10.4, 3.6],
      side: [90, 7, 10.4, 10.4, 3.6],
      top: [0, 89.99, 10, 10, 0],
    },
    '007': {
      home: phone ? [16, 45, 117, 85, 1.7] : [28, 32, 125, 79, 1.8],
      front: [0, 2, 80, 25, 6.46],
      side: [-90, 4, 34, 25, 6.39],
      top: [0, 89.99, 81, 40, 0],
      portal: [0, 2, phone ? 12.7 : 17.5, 17.7, 6.42],
    },
    '009': {
      home: phone ? [25, 44, 111, 88, 1.6] : [34, 32, 113, 75, 1.7],
      front: [0, 2.8, 63, 22, 5.6, 4.35],
      side: [90, 4, 41, 21, 5.5],
      rear: [180, 5.5, 63, 23, 5.6, 4.35],
      top: [0, 89.99, 67, 45, 0, 4.35],
      portal: [0, 2.3, phone ? 10.7 : 14, 10.28, phone ? 3.93 : 3.52, 0, 17.5],
      balcony: [54, 11, phone ? 17.26 : 22.6, 15.3, 4.87, 24.4, 7.5],
    },
    '010': {
      home: phone ? [-21, 43, 114, 87, 2.41] : [-27, 30, 124, 80, 3.22],
      front: [0, 2, 78, 30, 8.77],
      side: [-90, 4, 37, 29, 8.42],
      rear: [180, 8.5, 78, 31, 8.42],
      top: [0, 89.99, 78, 47, 0],
      portal: [0, 3, phone ? 15.8 : 19, 16.65, phone ? 6.42 : 5.39, 0, 12.45],
      valley: [137, 29, phone ? 29.9 : 39, 29, 9.6, 18.42, -7.04],
    },
    campus: {
      home: phone ? [13, 48, 127, 153, 4] : [58, 34, 186, 117, 2.8],
    },
  }[id]
  const [az, el, width, height, y, x = 0, z = id === 'campus' ? -23 : 0] = presets[name]
  return { az: radians(az), el: radians(el), span: Math.max(width, height * ratio), y, x, z }
}

function material(source, dusk) {
  const mat = new THREE.MeshLambertMaterial({
    color: source.color,
    vertexColors: true,
    side: THREE.DoubleSide,
  })
  mat.shadowSide = THREE.FrontSide
  const lamps = source.name === 'Enamel'
  // The underlying GLB stores linear vertex colors. Only the blue-black glass
  // (sRGB #354453) and lamp globes emit light in the evening.
  mat.onBeforeCompile = (shader) => {
    shader.uniforms.dusk = dusk
    shader.fragmentShader =
      'uniform float dusk;\n' +
      shader.fragmentShader.replace(
        '#include <emissivemap_fragment>',
        `#include <emissivemap_fragment>
       float lit = ${
         lamps
           ? 'step(0.84,vColor.g) * step(0.92,vColor.r)'
           : `1.0 - step(0.0018, distance(vColor.rgb, ${glass}))`
       };
       totalEmissiveRadiance += dusk * lit * vec3(1.3,0.49,0.08);`,
      )
  }
  mat.customProgramCacheKey = () => (lamps ? 'lamp' : 'surface')
  return mat
}

export function world(canvas, onFrame, onLoss, onReduced) {
  const gl = canvas.getContext('webgl2', { antialias: false, alpha: true })
  if (!gl) throw new Error('WebGL2 unavailable')
  const loader = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder)
  // Keep immutable source geometries once per file. A campus assembly only
  // changes the transforms of shallow clones and replaces the two display bases.
  const cache = new Map()
  async function load(url) {
    if (!cache.has(url)) {
      cache.set(
        url,
        loader
          .loadAsync(asset(url))
          .then((g) => g.scene)
          .catch((err) => {
            cache.delete(url)
            throw err
          }),
      )
    }
    return cache.get(url)
  }
  let preview,
    detail,
    activeId,
    version = 0
  const renderer = new THREE.WebGLRenderer({ canvas, context: gl, antialias: false, alpha: true })
  renderer.shadowMap.enabled = true
  // One shadow lookup for each supersampled pixel. Reuse the depth map
  // while orbiting and reserve the soft contact shadow for the base.
  renderer.shadowMap.type = THREE.BasicShadowMap
  renderer.shadowMap.autoUpdate = false
  renderer.setClearColor(0x000000, 0)
  canvas.addEventListener('webglcontextlost', onLoss)
  const scene = new THREE.Scene()
  const sky = new THREE.HemisphereLight()
  const sun = new THREE.DirectionalLight()
  sun.position.set(9, 62, 57)
  sun.castShadow = true
  sun.shadow.mapSize.setScalar(Math.min(renderer.capabilities.maxTextureSize, 2048))
  Object.assign(sun.shadow.camera, { left: -58, right: 58, top: 60, bottom: -60, near: 5, far: 174 })
  sun.shadow.camera.updateProjectionMatrix()
  sun.shadow.normalBias = 0.048
  sun.shadow.bias = -0.00013
  const dusk = { value: 0 }
  const fast = motionMaterial(dusk, sky, sun)
  const surfaces = new Map()
  scene.add(sky, sun, sun.target)
  function prepare(root, detailed) {
    root.traverse((obj) => {
      if (!obj.isMesh) return
      const original = obj.material
      if (detailed && !surfaces.has(original)) surfaces.set(original, material(original, dusk))
      obj.material = detailed ? surfaces.get(original) : fast
      obj.castShadow = obj.receiveShadow = detailed
      obj.matrixAutoUpdate = false
      obj.updateMatrix()
    })
  }
  async function assemble(id, quick) {
    const span = id === 'campus' ? combined : [{ id, x: 0, y: 0, z: 0, yaw: 0 }]
    const spec = places[id]
    const base = async () => {
      if (!quick || id === 'campus')
        return (await load(quick ? spec.assets.motion : spec.assets.garden)).clone()
      return (await load(spec.assets.motion)).getObjectByName(spec.ground).clone()
    }
    const model = async (plot) => {
      const entry = places[plot.id]
      const scene = await load(quick ? entry.assets.motion : entry.assets.building)
      const group = new THREE.Group()
      const part = (quick ? scene.getObjectByName(entry.mesh) : scene).clone()
      group.add(part)
      group.position.set(plot.x, plot.z, -plot.y)
      group.rotation.y = radians(plot.yaw)
      group.traverse((obj) => {
        if (obj.isMesh) obj.userData.site = plot.id
      })
      return group
    }
    const [garden, ...buildings] = await Promise.all([base(), ...span.map(model)])
    const root = new THREE.Group()
    root.add(garden, ...buildings)
    prepare(root, !quick)
    return { root, buildings, garden, span }
  }

  // Fetch before switching. A later navigation may safely discard the result.
  async function stage(id) {
    if (gl.isContextLost()) throw new Error('WebGL context lost')
    if (id === activeId && detail) return () => {}
    const next = await assemble(id, true)
    return () => {
      const token = ++version
      if (preview) scene.remove(preview.root)
      if (detail) scene.remove(detail.root)
      activeId = id
      // A study view belongs to its own building. The shared site only
      // supports the overview, including during the initial resize.
      preset = 'home'
      modified = false
      preview = next
      detail = null
      scene.add(next.root)
      shadowView = undefined
      const both = id === 'campus'
      const pond = id === '005'
      const size = both ? 100 : pond ? 22 : 60
      sun.shadow.normalBias = pond ? 0.014 : 0.048
      const [sx, sz, z] = {
        '001': [1, 1, 1],
        '002': [89 / 64, 72 / 89.6, 4.5],
        '005': [28 / 64, 30 / 89.6, 0],
        '007': [96 / 64, 68 / 89.6, 3.3],
        '009': [86 / 64, 68 / 89.6, 1.86],
        '010': [96 / 64, 78 / 89.6, 4],
        campus: [95 / 64, 145 / 89.6, -23],
      }[id]
      contact.scale.set(sx, sz, 1)
      contact.position.z = z
      sun.target.position.set(0, 0, both ? -23 : 0)
      sun.position
        .set(9, 62, 57)
        .multiplyScalar(both ? 1.6 : 1)
        .add(sun.target.position)
      Object.assign(sun.shadow.camera, {
        left: -size,
        right: size,
        top: size,
        bottom: -size,
        far: both ? 280 : 174,
      })
      sun.shadow.camera.updateProjectionMatrix()
      delete canvas.dataset.quality
      canvas.dataset.place = id
      assemble(id, false)
        .then((full) => {
          if (token !== version) return
          detail = full
          scene.add(detail.root)
          draw()
        })
        .catch(() => {
          if (token === version) onReduced()
        })
    }
  }

  const contact = shadow()
  scene.add(contact)
  const camera = new THREE.OrthographicCamera(-1, 1, 1, -1, 0.1, 400)
  const target = new THREE.Vector3()
  const pointer = new THREE.Vector2()
  const ray = new THREE.Raycaster()
  let az,
    el,
    span,
    width,
    height,
    maxSpan,
    frameId,
    settle,
    gesture = 0,
    moving = false,
    slow = false,
    sampling = false,
    shadowView,
    preset = 'home',
    modified = false

  // Sample a few frames after a full redraw. Do not drop detail on devices
  // that can keep up, or use the wall clock while a tab is in the background.
  function sampleFrameTime() {
    if (sampling || slow || document.hidden) return
    sampling = true
    const start = performance.now()
    let frames = 0
    function tick() {
      if (++frames < 3) return requestAnimationFrame(tick)
      if (!document.hidden && !canvas.hidden && performance.now() - start > 155) slow = true
      sampling = false
    }
    requestAnimationFrame(tick)
  }

  function render() {
    frameId = null
    if (canvas.hidden || !preview) return
    const quick = !detail || (slow && moving)
    if (!quick) sampleFrameTime()
    const outside = preset === 'home'
    preview.root.visible = quick
    preview.garden.visible = outside
    if (detail) {
      detail.root.visible = !quick
      detail.garden.visible = outside
    }
    // Keep the detailed shadow map untouched throughout a gesture.
    if (!quick && shadowView !== outside) {
      shadowView = outside
      renderer.shadowMap.needsUpdate = true
    }
    // Supersample resting frames only. A multisampled WebGL context
    // would charge the same cost for every low-detail frame during a drag.
    const density = quick ? devicePixelRatio : Math.max(1.75, devicePixelRatio)
    const ratio = Math.min(density, 2, Math.sqrt((quick ? 410000 : 3200000) / (width * height)))
    if (ratio !== renderer.getPixelRatio()) renderer.setPixelRatio(ratio)
    const dx = Math.sin(az) * Math.cos(el)
    const dz = Math.cos(az) * Math.cos(el)
    camera.position.set(dx, Math.sin(el), dz).multiplyScalar(183).add(target)
    camera.lookAt(target)
    const half = span * 0.5
    camera.left = -half
    camera.right = half
    camera.top = (half * height) / width
    camera.bottom = -camera.top
    camera.updateProjectionMatrix()
    renderer.render(scene, camera)
    canvas.dataset.quality = quick ? 'motion' : 'full'
    const pins = preview.span.map((plot) => {
      const [peak, lift] = {
        '001': [22, width / height < 0.79 ? 14 : 8.2],
        '002': [19, 9],
        '005': [7.5, 0.45],
        '007': [13.3, 7.4],
        '009': [11.6, 13.9],
        '010': [18.02, 11.2],
      }[plot.id]
      const pin = new THREE.Vector3(plot.x, peak, -plot.y).project(camera)
      const offset = (lift * Math.sin(el) * width) / span
      return { id: plot.id, x: ((pin.x + 1) * width) / 2, y: ((1 - pin.y) * height) / 2 - offset }
    })
    onFrame(pins, span <= minSpan(), span >= maxSpan, preset)
  }
  // Only camera changes redraw the scene. The sun's depth map is reused while orbiting.
  function draw() {
    if (!frameId) frameId = requestAnimationFrame(render)
  }
  function redrawMotion() {
    if (!slow) return draw()
    moving = true
    clearTimeout(settle)
    draw()
    // A busy GPU can delay both input and rAF past a wall-clock timeout.
    // Confirm an idle frame before redrawing the high-detail scene.
    const current = ++gesture
    settle = setTimeout(() => {
      requestAnimationFrame(() => {
        if (gesture !== current || !moving) return
        moving = false
        draw()
      })
    }, 190)
  }
  function lighting(night) {
    dusk.value = night ? 1 : 0
    sun.color.set(night ? 0xb6ceff : 0xffe2bc)
    sun.intensity = night ? 1.23 : 2.65
    sky.color.set(night ? 0x8ebeff : 0xfffaff)
    sky.groundColor.set(night ? 0x524473 : 0xd2bda4)
    sky.intensity = night ? 1.04 : 1.83
    draw()
  }
  const minSpan = () => ({ '005': 3, '007': 7.5, '009': 5.25, '010': 6.6 })[activeId] ?? 14
  function reset(name = 'home') {
    preset = name
    modified = false
    const pose = cameraPose(preset, width / height, activeId)
    az = pose.az
    el = pose.el
    span = pose.span
    target.set(pose.x, pose.y, pose.z)
    clearTimeout(settle)
    moving = false
    contact.visible = preset === 'home'
    draw()
  }
  function resize() {
    const oldWidth = width
    width = innerWidth
    height = innerHeight
    maxSpan = cameraPose('home', width / height, activeId).span * 1.64
    renderer.setSize(width, height, false)
    if (!modified || !oldWidth) reset(preset)
    else {
      span = clamp((span * width) / oldWidth, minSpan(), maxSpan)
      draw()
    }
  }
  function pan(dx, dy) {
    const unit = span / width
    target.x -= unit * (dx * Math.cos(az) + dy * Math.sin(el) * Math.sin(az))
    target.y += unit * dy * Math.cos(el)
    target.z += unit * (dx * Math.sin(az) - dy * Math.sin(el) * Math.cos(az))
    if (activeId === '005') {
      target.clamp(new THREE.Vector3(-14, 0, -15), new THREE.Vector3(14, 9, 15))
      return
    }
    const minZ = activeId === 'campus' ? -95 : -48
    target.clamp(new THREE.Vector3(-46, 0, minZ), new THREE.Vector3(46, 25, 48))
  }
  function move(dx, dy, translate) {
    modified = true
    if (translate) pan(dx, dy)
    else {
      az -= (dx * 2 * Math.PI) / Math.max(width, 680)
      el = clamp(el + (dy * Math.PI) / Math.max(height, 600), radians(2), radians(89.99))
    }
    redrawMotion()
  }
  function zoom(factor, origin) {
    modified = true
    const next = clamp(span / factor, minSpan(), maxSpan)
    if (origin) {
      const ratio = next / span - 1
      pan((origin.x - width / 2) * ratio, (origin.y - height / 2) * ratio)
    }
    span = next
    if (origin || moving) redrawMotion()
    else draw()
  }
  function hit({ x, y }) {
    pointer.set((x / width) * 2 - 1, 1 - (y / height) * 2)
    ray.setFromCamera(pointer, camera)
    const shown = preview.root.visible ? preview : detail
    const objects = shown.garden.visible ? shown.root.children : shown.buildings
    return ray.intersectObjects(objects)[0]?.object.userData.site
  }
  return { hit, move, zoom, reset, resize, lighting, stage }
}
