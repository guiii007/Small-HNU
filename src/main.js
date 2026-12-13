import { icon } from './icons.js'
import { gestures } from './controls/gestures.js'
import { hall } from './data/auditorium.js'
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

function frameFor(mode) {
  return (x, y, atMax, atMin, view) => {
    if (app.dataset.mode !== mode) return
    byId('plus').disabled = atMax
    byId('minus').disabled = atMin
    marker.hidden = false
    const outside =
      x < 67 ||
      x > innerWidth - 67 ||
      y < (innerHeight <= 450 ? 54 : 74) ||
      y > innerHeight - 76 ||
      (y < 139 && (x < 225 || x > innerWidth - 210))
    marker.classList.toggle('offscreen', outside || Boolean(view && view !== 'home'))
    marker.style.left = x + 'px'
    marker.style.top = y + 'px'
  }
}

function switchTo(mode) {
  const model = mode === 'model'
  app.dataset.mode = mode
  active = model ? world : art
  modelCanvas.hidden = !model
  artLayer.hidden = model
  breeze(!model, night)
  byId('art').setAttribute('aria-pressed', !model)
  byId('model').setAttribute('aria-pressed', model)
  marker.hidden = true
  active.resize()
}

function showArt() {
  request++
  message('')
  switchTo('art')
  art.load()
}

async function showModel(view = 'home') {
  const id = ++request
  if (!world) {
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
            if (active === world) message('细节加载失败，暂时显示轻量模型。刷新页面可重试', 5500)
          },
        ),
      )
      world = await loading
    } catch (e) {
      loading = null
      if (request === id) message('暂时无法打开沙盘，请检查网络及浏览器 WebGL 2 支持', 5500)
      console.warn('3D unavailable:', e.message)
      return
    }
  }
  if (request !== id) return
  switchTo('model')
  world.lighting(night)
  world.reset(view)
  message(view === 'home' ? '拖动旋转 · 双指或右键平移' : '已隐藏庭院，点击定位键返回全景', 2400)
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
    showModel(button.dataset.view)
  }
}
byId('description').textContent = hall.description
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
byId('art').onclick = showArt
byId('model').onclick = () => showModel()
byId('home').onclick = () => {
  active.reset()
  message('')
}
byId('help').onclick = () => byId('guide').showModal()
byId('plus').onclick = () => active.zoom(1.28)
byId('minus').onclick = () => active.zoom(1 / 1.28)
marker.onclick = () => details.showModal()

gestures(
  byId('viewport'),
  () => active,
  () => details.showModal(),
)
window.addEventListener('resize', () => active.resize())
switchTo('art')
