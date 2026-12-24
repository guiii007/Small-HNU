import { marxism, plates as marxismPlates } from './marxism.js'
import { dormitory, plates as dormitoryPlates } from './dormitory.js'
import { literature, plates as literaturePlates } from './literature.js'
import { pavilion, plates as pavilionPlates } from './pavilion.js'
import { hall, plates as hallPlates } from './auditorium.js'
import { library, plates as libraryPlates } from './library.js'
import { plates as campusPlates, images, plotsInArt } from './campus.js'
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
  '005': {
    ...pavilion,
    plates: pavilionPlates,
    mesh: 'Pavilion',
    ground: 'Pond',
    thumbnail: 'preview-pavilion.webp',
  },
  '007': {
    ...literature,
    plates: literaturePlates,
    mesh: 'Literature',
    ground: 'Quad',
    thumbnail: 'preview-literature.webp',
  },
  '009': {
    ...dormitory,
    plates: dormitoryPlates,
    mesh: 'Dormitory',
    ground: 'Yard',
    thumbnail: 'preview-dormitory.webp',
  },
  '010': {
    ...marxism,
    plates: marxismPlates,
    mesh: 'Marxism',
    ground: 'Glen',
    thumbnail: 'preview-marxism.webp',
  },
  campus: {
    id: 'campus',
    name: '两楼同览',
    images,
    plates: campusPlates,
    alt: '同一条轴线上的大礼堂与老图书馆，步道从两楼之间经过',
    thumbnail: 'preview-campus.webp',
    assets: { garden: 'models/precinct.glb', motion: 'models/precinct-motion.glb' },
  },
}
export const combined = plotsInArt.map((id) => ({ id, ...plots[id] }))
