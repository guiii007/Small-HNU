import { asset } from '../asset.js'
import * as THREE from 'three'
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js'
import { shadow } from './shadow.js'
import { hall } from '../data/auditorium.js'
import { clamp } from '../controls/map.js'

const radians = THREE.MathUtils.degToRad

// Orthographic presets use measured model extents, not geographic coordinates.
export function cameraPose(name, ratio) {
  const presets = {
    home: ratio < 0.79 ? [22, 43, 92, 78, 5] : [32, 29, 101, 77, 3.1],
    west: [0, 3, 42, 34, 9.7],
    side: [90, 6, 74, 39, 9.8],
    top: [0, 89.99, 46, 81, 0],
  }
  const [az, el, width, height, y] = presets[name]
  return { az: radians(az), el: radians(el), span: Math.max(width, height * ratio), y }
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
           : '1.0 - step(0.009, distance(vColor.rgb, vec3(0.035,0.058,0.087)))'
       };
       totalEmissiveRadiance += dusk * lit * vec3(1.3,0.49,0.08);`,
      )
  }
  mat.customProgramCacheKey = () => (lamps ? 'lamp' : 'surface')
  return mat
}

export async function world(canvas, onFrame, onLoss, onReduced) {
  const gl = canvas.getContext('webgl2', { antialias: true, alpha: true })
  if (!gl) throw new Error('WebGL2 unavailable')
  const loader = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder)
  const load = (url) => loader.loadAsync(asset(url)).then((g) => g.scene)
  const preview = await load(hall.assets.motion)
  const smallHall = preview.getObjectByName('Auditorium')
  const smallGarden = preview.getObjectByName('Garden')
  let building, garden
  const renderer = new THREE.WebGLRenderer({ canvas, context: gl, antialias: true, alpha: true })
  renderer.shadowMap.enabled = true
  renderer.shadowMap.type = THREE.PCFSoftShadowMap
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
  const surfaces = new Map()
  scene.add(sky, sun)
  function prepare(root, detailed) {
    scene.add(root)
    root.traverse((obj) => {
      if (!obj.isMesh) return
      const original = obj.material
      if (!surfaces.has(original)) surfaces.set(original, material(original, dusk))
      obj.material = surfaces.get(original)
      obj.castShadow = obj.receiveShadow = detailed
      obj.matrixAutoUpdate = false
      obj.updateMatrix()
    })
  }
  prepare(preview, false)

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
    if (canvas.hidden) return
    const quick = !building || (slow && moving)
    if (!quick) sampleFrameTime()
    const outside = preset === 'home'
    preview.visible = quick
    smallGarden.visible = outside
    if (building) {
      building.visible = !quick
      garden.visible = !quick && outside
    }
    // Keep the detailed shadow map untouched throughout a gesture.
    if (!quick && shadowView !== outside) {
      shadowView = outside
      renderer.shadowMap.needsUpdate = true
    }
    const ratio = Math.min(devicePixelRatio, 2, Math.sqrt((quick ? 410000 : 3200000) / (width * height)))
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
    const pin = new THREE.Vector3(0, 22, 0).project(camera)
    pin.y += (((width / height < 0.79 ? 14 : 8.2) * Math.sin(el) * width) / (height * span)) * 2
    onFrame(((pin.x + 1) * width) / 2, ((1 - pin.y) * height) / 2, span <= 14, span >= maxSpan, preset)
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
  function reset(name = 'home') {
    preset = name
    modified = false
    const pose = cameraPose(preset, width / height)
    az = pose.az
    el = pose.el
    span = pose.span
    target.set(0, pose.y, 0)
    clearTimeout(settle)
    moving = false
    contact.visible = preset === 'home'
    draw()
  }
  function resize() {
    const oldWidth = width
    width = innerWidth
    height = innerHeight
    maxSpan = cameraPose('home', width / height).span * 1.64
    renderer.setSize(width, height, false)
    if (!modified || !oldWidth) reset(preset)
    else {
      span = clamp((span * width) / oldWidth, 14, maxSpan)
      draw()
    }
  }
  function pan(dx, dy) {
    const unit = span / width
    target.x -= unit * (dx * Math.cos(az) + dy * Math.sin(el) * Math.sin(az))
    target.y += unit * dy * Math.cos(el)
    target.z += unit * (dx * Math.sin(az) - dy * Math.sin(el) * Math.cos(az))
    target.clamp(new THREE.Vector3(-36, 0, -48), new THREE.Vector3(36, 25, 48))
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
    const next = clamp(span / factor, 14, maxSpan)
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
    if (preview.visible) {
      const first = ray.intersectObjects(smallGarden.visible ? [smallHall, smallGarden] : [smallHall])[0]
      return first?.object === smallHall
    }
    const first = ray.intersectObjects(garden.visible ? [building, garden] : [building])[0]
    return first?.object.parent === building
  }
  Promise.all([load(hall.assets.building), load(hall.assets.garden)])
    .then(([a, b]) => {
      prepare(a, true)
      prepare(b, true)
      building = a
      garden = b
      draw()
    })
    .catch(onReduced)
  return { hit, move, zoom, reset, resize, lighting }
}
