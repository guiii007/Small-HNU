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
let lastBuilding = '001'
let story = '001'
const extra = byId('other-marker')
const menu = byId('destinations')

function position(el, id, x, y, hide) {
  const pad = id === '002' ? 80 : 67
  const outside =
    x < pad ||
    x > innerWidth - pad ||
    y < (innerHeight <= 450 ? 54 : 74) ||
    y > innerHeight - 76 ||
    (y < 139 && (x < 225 || x > innerWidth - 210))
  el.hidden = hide || outside
  el.style.left = x + 'px'
  el.style.top = y + 'px'
}
function frameFor(mode) {
  return (x, y, atMax, atMin, view, secondary) => {
    if (app.dataset.mode !== mode) return
    byId('plus').disabled = atMax
    byId('minus').disabled = atMin
    const study = Boolean(view && view !== 'home')
    position(marker, secondary ? '001' : destination, x, y, study)
    if (secondary) {
      const overlaps = !marker.hidden && Math.abs(x - secondary.x) < 160 && Math.abs(y - secondary.y) < 72
      position(extra, secondary.id, secondary.x, secondary.y, overlaps || study)
    } else extra.hidden = true
  }
}

function switchTo(mode, key) {
  const model = mode === 'model'
  destination = key
  if (key !== 'campus') lastBuilding = key
  app.dataset.place = key
  app.dataset.mode = mode
  const primary = key === 'campus' ? '001' : key
  marker.querySelector('.label').textContent = places[primary].name
  marker.setAttribute('aria-label', '查看' + places[primary].name + '介绍')
  byId('viewport').setAttribute('aria-label', places[key].name + '交互场景')
  document.title = '方寸湖大 · ' + places[key].name + ' | Small HNU'
  active = model ? world : art
  modelCanvas.hidden = !model
  artLayer.hidden = model
  breeze(!model, night)
  byId('art').setAttribute('aria-pressed', !model)
  byId('model').setAttribute('aria-pressed', model)
  marker.hidden = extra.hidden = true
  active.resize(true)
}

function showArt(key = lastBuilding) {
  request++
  message('')
  art.select(key)
  switchTo('art', key)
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
  byId('detail-title').textContent = item.name
  byId('detail-no').textContent = story
  byId('description').textContent = item.description
  if (destination === 'campus') lastBuilding = story
  details.showModal()
}
byId('places').onclick = () => {
  for (const button of menu.querySelectorAll('[data-destination]')) {
    const id = button.dataset.destination
    button.setAttribute('aria-current', id === destination)
    const image = button.querySelector('img')
    if (!image.hasAttribute('src')) image.src = asset('assets/' + places[id].thumbnail)
    button.onclick = () => {
      menu.close()
      if (id === 'campus' || (active === world && destination !== 'campus')) showModel(id)
      else showArt(id)
    }
  }
  menu.showModal()
}
function changeTime() {
  night = !night
  app.dataset.time = night ? 'dusk' : 'day'
  icon(byId('time'), night ? 'sun' : 'moon')
  byId('time').setAttribute('aria-label', night ? '切换至白天' : '切换至暮色')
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
marker.onclick = () => openStory(destination === 'campus' ? '001' : destination)
extra.onclick = () => openStory('002')
gestures(byId('viewport'), () => active, openStory)
window.addEventListener('resize', () => active.resize())
switchTo('art', '001')
