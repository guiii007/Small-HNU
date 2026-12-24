import { places } from './places.js'

// Hashes name a curated camera, never arbitrary filenames or coordinates.
export function destinationFor(hash) {
  const [id, ...tokens] = hash.replace(/^#/, '').split('/')
  const site = Object.hasOwn(places, id) ? places[id] : places['001']
  const allowed = ['3d']
  if (site.mesh) allowed.push('front', 'side', 'top', ...Object.keys(site.studies ?? {}))
  const view = site.id === id && tokens.find((name) => allowed.includes(name))
  return {
    id: site.id,
    night: site.id === id && tokens.includes('dusk'),
    view: view === '3d' ? 'home' : view || null,
  }
}

export function addressFor(id, night, view) {
  return '#' + [id, view === 'home' ? '3d' : view, night && 'dusk'].filter(Boolean).join('/')
}
