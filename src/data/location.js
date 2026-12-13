// Campus-scale tangent-plane approximation. Source coordinates are WGS84.
// In Blender the positive Y axis runs away from the auditorium's west entrance.
export function place(origin, building) {
  if (!building.anchor || !origin.anchor) return null
  if ([origin, building].some((a) => a.anchor.crs !== 'WGS84' || !Number.isFinite(a.frontBearing))) {
    throw Error('Missing WGS84 origin or entrance bearing')
  }
  const east = (building.anchor.lon - origin.anchor.lon) * 98180
  const south = (origin.anchor.lat - building.anchor.lat) * 110830
  const turn = ((origin.frontBearing - 270) * Math.PI) / 180
  const round = (n) => Math.round(n * 1000) / 1000
  return {
    x: round(south * Math.cos(turn) - east * Math.sin(turn)),
    y: round(east * Math.cos(turn) + south * Math.sin(turn)),
    z:
      origin.heightDatum != null && building.heightDatum != null
        ? round(building.heightDatum - origin.heightDatum)
        : 0,
    yaw: round(origin.frontBearing - building.frontBearing),
    approximate: true,
  }
}
