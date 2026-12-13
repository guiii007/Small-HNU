import { asset } from '../asset.js'
import { plates } from '../data/auditorium.js'
import { artFrame, clamp, inside } from '../controls/map.js'

export function painting(layer, onFrame, error) {
  let plate, frame, scale, x, y, current
  let revision = 0
  const state = () => document.getElementById('app').dataset.time

  function draw() {
    const [w, h] = plate.size
    const slack = innerWidth - w * scale
    x = slack > 0 ? slack / 2 : clamp(x, slack, 0)
    y = clamp(y, innerHeight - h * scale, 0)
    for (const img of layer.children) {
      img.style.transform = `translate3d(${x}px,${y}px,0) scale(${scale})`
    }
    onFrame(
      x + plate.marker[0] * scale,
      y + plate.marker[1] * scale,
      scale >= frame.max - 0.001,
      scale <= frame.fit + 0.001,
    )
  }

  async function load() {
    const id = ++revision
    const key = state() + (plate === plates.tall ? '-tall' : '')
    if (current?.dataset.key === key) return
    const next = document.createElement('div')
    const img = new Image()
    next.append(img)
    img.alt = '湖南大学大礼堂，碧瓦与朱柱掩映在岳麓山脚的秋色里'
    next.dataset.key = key
    img.src = asset('assets/' + key + '.webp')
    try {
      await img.decode()
    } catch {
      if (revision === id) error('插画未能加载，请重试或切换至 3D 沙盘')
      return
    }
    if (id !== revision) return
    next.style.width = img.naturalWidth + 'px'
    next.style.height = img.naturalHeight + 'px'
    next.style.setProperty('--edge', 'url("' + img.src + '")')
    const last = current
    current = next
    layer.append(next)
    if (last && last.style.width === next.style.width) {
      next.style.opacity = 0
      requestAnimationFrame(() =>
        requestAnimationFrame(() => {
          next.style.opacity = 1
        }),
      )
      setTimeout(() => last.remove(), 700)
    } else {
      last?.remove()
    }
    draw()
  }

  function resize() {
    const previous = plate
    plate = innerWidth / innerHeight < 0.96 ? plates.tall : plates.wide
    const next = artFrame(innerWidth, innerHeight, plate)
    if (plate !== previous) {
      frame = next
      reset()
      load()
    } else {
      const old = frame
      frame = next
      const changed = clamp((scale * next.initial) / old.initial, frame.fit, frame.max)
      x = innerWidth / 2 + ((x - old.width / 2) * changed) / scale
      y = innerHeight / 2 + ((y - old.height / 2) * changed) / scale
      scale = changed
      draw()
    }
  }

  function reset() {
    x = frame.x
    y = frame.y
    scale = frame.initial
    draw()
  }
  function zoom(factor, origin = { x: innerWidth / 2, y: innerHeight / 2 }) {
    const next = clamp(scale * factor, frame.fit, frame.max)
    x = origin.x - ((origin.x - x) * next) / scale
    y = origin.y - ((origin.y - y) * next) / scale
    scale = next
    draw()
  }
  function move(dx, dy) {
    x += dx
    y += dy
    draw()
  }
  function hit(p) {
    return inside({ x: (p.x - x) / scale, y: (p.y - y) / scale }, plate.footprint)
  }
  return { reset, zoom, hit, move, hover: hit, resize, load }
}
