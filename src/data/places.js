import { hall, plates as hallPlates } from './auditorium.js'
import { library, plates as libraryPlates } from './library.js'
import plots from './placements.json' with { type: 'json' }

export const places = {
  '001': {
    ...hall,
    plates: hallPlates,
    mesh: 'Auditorium',
    ground: 'Garden',
    thumbnail: 'preview-hall.webp',
  },
  '002': {
    ...library,
    plates: libraryPlates,
    mesh: 'Library',
    ground: 'Court',
    thumbnail: 'preview-library.webp',
  },
  campus: {
    id: 'campus',
    name: '两楼同览',
    thumbnail: 'preview-campus.webp',
    assets: { garden: 'models/precinct.glb', motion: 'models/precinct-motion.glb' },
  },
}
export const combined = ['001', '002'].map((id) => ({ id, ...plots[id] }))
