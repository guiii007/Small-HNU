// A small foreground layer, capped at 24 fps. Nothing runs in a hidden tab,
// when the user prefers reduced motion, or while viewing the actual model.
export function air(canvas) {
  const ctx = canvas.getContext('2d')
  const reduce = matchMedia('(prefers-reduced-motion: reduce)')
  const particles = Array.from({ length: 38 }, (_, i) => ({
    phase: i * 7.93,
    drift: Math.random(),
    life: 9 + Math.random() * 9,
    start: Math.random(),
    size: 2 + Math.random() * 3,
  }))
  let last = 0,
    timer,
    visible,
    night
  function paint(t) {
    const w = canvas.width,
      h = canvas.height
    if (t - last < 41) return
    last = t
    ctx.clearRect(0, 0, w, h)
    for (const p of particles) {
      const u = ((t * 0.001) / p.life + p.phase) % 1
      const phase = u * Math.PI * 2
      const x = (p.start * w + u * 120 + Math.sin(phase * 2 + p.phase) * 34) % w
      const y = night ? h * p.drift + Math.cos(phase) * 18 : h * u
      const opacity = Math.sin(phase / 2) ** 2
      if (night) {
        ctx.fillStyle = '#ffdd6b'
        ctx.globalAlpha = opacity * 0.17
        ctx.beginPath()
        ctx.arc(x, y, p.size * 2.5, 0, Math.PI * 2)
        ctx.fill()
        ctx.fillStyle = '#fff09a'
        ctx.globalAlpha = opacity
        ctx.beginPath()
        ctx.arc(x, y, p.size * 0.52, 0, Math.PI * 2)
        ctx.fill()
      } else {
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(p.phase + phase * 2)
        ctx.scale(p.size, p.size * (0.2 + 0.64 * Math.cos(phase * 5)))
        ctx.globalAlpha = opacity * 0.94
        ctx.fillStyle = p.drift > 0.36 ? '#ffda53' : '#f58728'
        ctx.beginPath()
        ctx.moveTo(-1.4, 0.2)
        ctx.quadraticCurveTo(0.1, -1.95, 1.42, -0.16)
        ctx.quadraticCurveTo(0.63, 1.44, -1.4, 0.2)
        ctx.fill()
        ctx.restore()
      }
    }
  }
  function update() {
    clearInterval(timer)
    canvas.width = innerWidth
    canvas.height = innerHeight
    if (visible && !reduce.matches && !document.hidden) {
      timer = setInterval(() => paint(performance.now()), 42)
    }
  }
  document.addEventListener('visibilitychange', update)
  reduce.addEventListener('change', update)
  window.addEventListener('resize', update)
  return (enabled, dusk) => {
    visible = enabled
    night = dusk
    update()
  }
}
