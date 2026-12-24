import { addressFor, destinationFor } from './data/routes.js'
import { icon } from './icons.js'
import { gestures } from './controls/gestures.js'
import { places } from './data/places.js'
import { asset } from './asset.js'
import { painting } from './scenes/painting.js'
import { air } from './scenes/air.js'
import { ambience } from './scenes/audio.js'

const byId = (id) => document.getElementById(id)
const app = byId('app')
const marker = byId('marker')
const status = byId('status')
const details = byId('details')
const modelCanvas = byId('world')
const artLayer = byId('painting')
const toggleAudio = ambience()
const breeze = air(byId('weather'))
const art = painting(artLayer, frameFor('art'), message)
let active = art
let world,
  loading,
  timer,
  request = 0
let night = false
let studyView = null

function remember(view = studyView) {
  studyView = view
  // The self-contained local file also works on restricted file: and about: origins.
  if (!['https:', 'http:'].includes(location.protocol)) return
  const hash = addressFor(destination, night, view)
  if (hash === location.hash || (hash === '#001' && !location.hash)) return
  history.replaceState(null, '', hash)
}

function message(text, duration = 3400) {
  clearTimeout(timer)
  status.hidden = !text
  status.textContent = text
  if (duration && text)
    timer = setTimeout(() => {
      status.hidden = true
    }, duration)
}

let destination = '001'
let story = '001'
const markers = [marker]
const menu = byId('destinations')

// Measure on a layout change, never in the orbit/drag loop. Include the
// actual Chinese glyphs and CSS safe areas instead of a guessed header width.
const sizes = new Map()
let reserved
function resetLayout() {
  sizes.clear()
  reserved = undefined
}
function position(el, id, x, y, hide, occupied) {
  if (!sizes.has(id)) {
    el.hidden = false
    sizes.set(id, [el.offsetWidth, el.offsetHeight])
  }
  const [w, h] = sizes.get(id)
  // A compact screen can fit both labels if a pin points slightly
  // farther down the same roof. Don't chase buildings off screen.
  el.hidden = true
  if (hide || x - w / 2 < 4 || x + w / 2 > innerWidth - 4 || y < 30) return
  let box
  for (const offset of [0, 12, 24, 36, 44, 58, 72, 86, 100]) {
    const top = y + offset - h
    const bottom = y + offset + 6
    if (top < 5 || bottom > innerHeight - 6) continue
    const left = x - w / 2,
      right = x + w / 2
    if (
      occupied.some(
        (r) => right + 6 > r.left && left - 6 < r.right && bottom + 5 > r.top && top - 5 < r.bottom,
      )
    )
      continue
    box = { left, right, top, bottom }
    y += offset
    break
  }
  if (!box) return
  el.hidden = false
  occupied.push(box)
  el.style.left = x + 'px'
  el.style.top = y + 'px'
}
function frameFor(mode) {
  return (pins, atMax, atMin, view) => {
    if (app.dataset.mode !== mode) return
    if (mode === 'model' && studyView !== view) remember(view)
    byId('plus').disabled = atMax
    byId('minus').disabled = atMin
    const study = Boolean(view && view !== 'home')
    if (app.hasAttribute('data-study') !== study) app.toggleAttribute('data-study', study)
    reserved ??= [...app.querySelectorAll('.brand,.tools,footer,#places,.modes,.camera')].map((el) =>
      el.getBoundingClientRect(),
    )
    const occupied = [...reserved]
    pins.forEach(({ id, x, y }, index) => {
      if (!markers[index]) {
        const clone = marker.cloneNode(true)
        clone.id = 'marker-' + id
        markers.at(-1).after(clone)
        markers.push(clone)
      }
      const el = markers[index]
      if (el.dataset.site !== id) {
        el.dataset.site = id
        el.querySelector('.label').textContent = places[id].name
        el.setAttribute('aria-label', '查看' + places[id].name + '介绍')
        el.onclick = () => openStory(id)
      }
      position(el, id, x, y, study, occupied)
    })
    for (let i = pins.length; i < markers.length; i++) markers[i].hidden = true
  }
}

function switchTo(mode, key) {
  const model = mode === 'model'
  destination = key
  app.dataset.place = key
  app.dataset.mode = mode
  byId('viewport').setAttribute('aria-label', places[key].name + '交互场景')
  document.title = '方寸湖大 · ' + places[key].name + ' | Small HNU'
  active = model ? world : art
  modelCanvas.hidden = !model
  artLayer.hidden = model
  breeze(!model, night)
  byId('art').setAttribute('aria-pressed', !model)
  byId('model').setAttribute('aria-pressed', model)
  for (const pin of markers) pin.hidden = true
  resetLayout()
  active.resize(true)
}

function showArt(key = destination) {
  request++
  message('')
  art.select(key)
  switchTo('art', key)
  remember(null)
}

async function showModel(key = destination, view = 'home') {
  const id = ++request
  message('正在加载三维沙盘…', 0)
  try {
    loading ??= import('./scenes/world.js').then((module) =>
      module.world(
        modelCanvas,
        frameFor('model'),
        () => {
          if (active === world) {
            showArt()
            message('三维画面已中断，刷新页面可重试')
          }
        },
        () => {
          if (active === world) message('细节加载失败，暂时显示轻量模型。重新选择地点可重试', 5500)
        },
      ),
    )
    world = await loading
    if (id !== request) return
    const apply = await world.stage(key)
    if (id !== request) return
    apply()
    switchTo('model', key)
    world.lighting(night)
    world.reset(view)
    remember(view)
    message(
      view === 'home'
        ? key === 'campus'
          ? '点击任一栋楼，进入单栋视角'
          : '拖动旋转 · 双指或右键平移'
        : '已隐藏庭院，点击定位键返回全景',
      2400,
    )
  } catch (e) {
    if (!world) loading = null
    if (request === id) message('暂时无法打开沙盘，请检查网络及浏览器 WebGL 2 支持', 5500)
    console.warn('3D unavailable:', e.message)
  }
}

function openStory(id) {
  story = typeof id === 'string' ? id : destination === 'campus' ? '001' : destination
  const item = places[story]
  const options = item.studies ?? {}
  for (const button of details.querySelectorAll('button[id][data-view]')) {
    const label = options[button.dataset.view]
    button.hidden = !label
    if (label) button.lastElementChild.textContent = label
  }
  details.classList.toggle('more-views', Boolean(item.studies))
  details.dataset.site = story
  byId('detail-title').textContent = item.name
  byId('detail-no').textContent = story
  byId('description').textContent = item.description
  byId('closer').hidden = destination !== 'campus'
  details.showModal()
  details.scrollTop = 0
}
function visit(id) {
  if (active === world) showModel(id)
  else showArt(id)
}
byId('closer').onclick = () => {
  details.close()
  visit(story)
}
byId('places').onclick = () => {
  for (const button of menu.querySelectorAll('[data-destination]')) {
    const id = button.dataset.destination
    button.setAttribute('aria-current', id === destination)
    const image = button.querySelector('img')
    if (!image.hasAttribute('src')) image.src = asset('assets/' + places[id].thumbnail)
    button.onclick = () => {
      menu.close()
      visit(id)
    }
  }
  menu.showModal()
  menu.querySelector('[aria-current="true"]')?.scrollIntoView({ block: 'nearest' })
}
function setTime(value) {
  night = value
  app.dataset.time = night ? 'dusk' : 'day'
  icon(byId('time'), night ? 'sun' : 'moon')
  byId('time').setAttribute('aria-label', night ? '切换至白天' : '切换至暮色')
}
function changeTime() {
  setTime(!night)
  remember()
  if (active === art) art.load()
  else world.lighting(night)
  breeze(active === art, night)
}

for (const el of document.querySelectorAll('[data-icon]')) icon(el, el.dataset.icon)
for (const dialog of document.querySelectorAll('dialog')) {
  dialog.onclick = (e) => {
    if (e.target !== dialog) return
    const r = dialog.getBoundingClientRect()
    if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom)
      dialog.close()
  }
}
for (const button of document.querySelectorAll('[data-view]')) {
  button.onclick = () => {
    details.close()
    showModel(story, button.dataset.view)
  }
}
byId('sound').onclick = async () => {
  try {
    const enabled = await toggleAudio()
    icon(byId('sound'), enabled ? 'sound' : 'quiet')
    byId('sound').setAttribute('aria-pressed', enabled)
    byId('sound').setAttribute('aria-label', enabled ? '关闭环境音' : '开启环境音')
  } catch {
    message('当前浏览器无法播放环境音')
  }
}
byId('time').onclick = changeTime
byId('art').onclick = () => showArt()
byId('model').onclick = () => showModel()
byId('home').onclick = () => {
  active.reset()
  message('')
}
byId('help').onclick = () => byId('guide').showModal()
byId('plus').onclick = () => active.zoom(1.28)
byId('minus').onclick = () => active.zoom(1 / 1.28)
gestures(byId('viewport'), () => active, openStory)
function resize() {
  resetLayout()
  active.resize()
}
window.addEventListener('resize', resize)
document.fonts.ready.then(resize)
function followAddress() {
  const route = destinationFor(location.hash)
  for (const dialog of document.querySelectorAll('dialog[open]')) dialog.close()
  setTime(route.night)
  // The illustration is the fallback if a direct camera link has no WebGL.
  request++
  message('')
  art.select(route.id)
  switchTo('art', route.id)
  studyView = null
  if (route.view) showModel(route.id, route.view)
  else remember(null)
}
window.addEventListener('hashchange', followAddress)
followAddress()
