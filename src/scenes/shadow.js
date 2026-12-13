import { CanvasTexture, Mesh, MeshBasicMaterial, PlaneGeometry } from 'three'

// Soft contact footprint under the scale model. The sun shadow map handles objects above it.
export function shadow() {
  const sheet = document.createElement('canvas')
  sheet.width = 512
  sheet.height = 640
  const ctx = sheet.getContext('2d')
  ctx.scale(5, 5)
  ctx.translate(51.2, 64)
  ctx.fillStyle = '#fff'
  for (const [offset, blur, opacity] of [
    [1, 12, 0.88],
    [2, 41, 0.62],
  ]) {
    ctx.shadowColor = 'rgba(255,255,255,' + opacity + ')'
    ctx.shadowBlur = blur
    ctx.shadowOffsetX = -offset * 3
    ctx.shadowOffsetY = offset * 3
    ctx.beginPath()
    ctx.roundRect(-32, -44.8, 64, 89.6, 14)
    ctx.fill()
  }
  const obj = new Mesh(
    new PlaneGeometry(102.4, 128),
    new MeshBasicMaterial({
      color: 0x503719,
      map: new CanvasTexture(sheet),
      transparent: true,
      opacity: 0.46,
      depthWrite: false,
    }),
  )
  obj.rotation.x = -Math.PI / 2
  obj.position.set(0, -2.65, 1)
  return obj
}
