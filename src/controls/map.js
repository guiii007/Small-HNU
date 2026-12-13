export const clamp = (x, min, max) => Math.max(min, Math.min(max, x))

export function inside({ x, y }, polygon) {
  let odd = false
  for (let i = 0, j = polygon.length - 1; i < polygon.length; j = i++) {
    const [u, v] = polygon[i]
    const [p, q] = polygon[j]
    if (v > y !== q > y && x < u + ((p - u) * (y - v)) / (q - v)) odd = !odd
  }
  return odd
}

export function artFrame(width, height, plate) {
  const [w, h] = plate.size
  const tall = h > w
  // For cinema-width viewports only the outer woodland may repeat.
  // Don't crop the front steps to fill an ultra-wide monitor.
  const fittingWidth = tall ? width : Math.min(width, 1.79 * height)
  const [cx, cy] = plate.center ?? [w / 2, h * (tall ? 0.471 : 0.489)]
  const outlines = plate.regions?.flatMap((r) => r.footprint) ?? plate.footprint
  const halfWidth = Math.max(...outlines.map(([u]) => Math.abs(u - cx)))
  const safe = (width * 0.474) / halfWidth
  const fit = Math.min(safe, Math.max(fittingWidth / w, height / h))
  const initial = Math.min(
    safe,
    Math.max((fittingWidth / w) * (tall ? 1.4 : 1.046), (height / h) * (tall ? 1.055 : 1.11)),
  )
  return {
    fit,
    initial,
    max: initial * 3.3,
    x: width / 2 - cx * initial,
    y: height / 2 - cy * initial,
    width,
    height,
  }
}
