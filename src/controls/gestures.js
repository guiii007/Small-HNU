const distance = (a, b) => Math.hypot(a.x - b.x, a.y - b.y)
const midpoint = (a, b) => ({ x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 })

export function gestures(el, active, openDetails) {
  const pointers = new Map()
  let tap = null
  let pendingHit
  const point = (e) => ({ x: e.clientX, y: e.clientY })

  el.addEventListener('pointerdown', (e) => {
    if (e.button > 2) return
    pendingHit = undefined
    const p = point(e)
    el.setPointerCapture(e.pointerId)
    pointers.set(e.pointerId, p)
    tap = pointers.size === 1 && e.button === 0 ? p : null
  })
  el.addEventListener('pointermove', (e) => {
    const before = pointers.get(e.pointerId)
    const p = point(e)
    const view = active()
    if (!before) {
      el.style.cursor = view.hover?.(p) ? 'pointer' : ''
      return
    }
    if (tap && distance(p, tap) < 5) return
    tap = null
    el.style.cursor = ''
    el.classList.add('dragging')
    const [a, b] = pointers.values()
    pointers.set(e.pointerId, p)
    if (pointers.size === 1) {
      view.move(p.x - before.x, p.y - before.y, e.buttons !== 1 || e.shiftKey)
    } else if (pointers.size === 2) {
      const [c, d] = pointers.values()
      const start = midpoint(a, b)
      const end = midpoint(c, d)
      view.zoom(Math.max(6, distance(c, d)) / Math.max(6, distance(a, b)), start)
      view.move(end.x - start.x, end.y - start.y, true)
    }
  })
  function release(e) {
    if (!pointers.delete(e.pointerId)) return
    if (!pointers.size) el.classList.remove('dragging')
    const p = point(e)
    if (tap && e.type === 'pointerup' && distance(tap, p) < 5) {
      pendingHit = active().hit(p)
    }
    tap = null
  }
  for (const name of ['pointerup', 'pointercancel', 'lostpointercapture']) {
    el.addEventListener(name, release)
  }
  // On a touch display the browser synthesises click after pointerup at
  // the same coordinates. Opening earlier can send that click to the new
  // dialog's backdrop or one of its controls and immediately close it.
  el.addEventListener('click', () => {
    const hit = pendingHit
    pendingHit = undefined
    if (hit) openDetails(hit)
  })
  el.addEventListener('contextmenu', (e) => e.preventDefault())
  el.addEventListener(
    'wheel',
    (e) => {
      e.preventDefault()
      const delta = e.deltaY * (e.deltaMode ? 24 : 1)
      active().zoom(
        Math.exp(Math.max(-0.55, Math.min(0.55, -delta * (e.ctrlKey ? 0.012 : 0.002)))),
        point(e),
      )
    },
    { passive: false },
  )

  window.addEventListener('keydown', (e) => {
    if (document.querySelector('dialog[open]') || e.metaKey || e.ctrlKey || e.altKey) return
    const view = active()
    switch (e.key) {
      case '+':
      case '=':
        view.zoom(1.25)
        break
      case '-':
      case '_':
        view.zoom(0.8)
        break
      case 'Home':
      case '0':
        view.reset()
        break
      case 'ArrowLeft':
        view.move(48, 0, e.shiftKey)
        break
      case 'ArrowRight':
        view.move(-48, 0, e.shiftKey)
        break
      case 'ArrowUp':
        view.move(0, 48, e.shiftKey)
        break
      case 'ArrowDown':
        view.move(0, -48, e.shiftKey)
        break
      case 'Enter':
        if (e.target !== el && e.target !== document.body) return
        openDetails()
        break
      default:
        return
    }
    e.preventDefault()
  })
}
