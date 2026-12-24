/** File conventions shared by the Blender export, artwork and thumbnail packers. */
const standard = ['front', 'side', 'rear', 'plan', 'study']
const axial = ['west', 'south', 'east', 'plan', 'study']

function building(dir, name, ground, views) {
  const first = dir === '001-auditorium'
  return {
    dir,
    prefix: first ? '' : name + '-',
    output: first ? 'renders' : 'renders/' + dir,
    art: first ? 'modeling/art' : 'modeling/art/' + dir,
    thumbnail: first ? 'hall' : name,
    models: [name, ground, first ? 'motion' : name + '-motion'],
    views,
  }
}

export const jobs = {
  '001': building('001-auditorium', 'auditorium', 'garden', axial),
  '002': building('002-old-library', 'library', 'court', axial),
  '005': building('005-chuixiang', 'pavilion', 'pond', [...standard, 'bridge']),
  '007': building('007-chinese', 'literature', 'quad', [...standard, 'portal']),
  '009': building('009-dormitory-nine', 'dormitory', 'yard', [...standard, 'portal', 'balcony']),
  '010': building('010-marxism', 'marxism', 'glen', [...standard, 'portal', 'valley']),
  campus: {
    prefix: 'precinct-',
    output: 'renders/campus',
    art: 'modeling/art/campus',
    thumbnail: 'campus',
    models: ['precinct', 'precinct-motion'],
    views: [],
  },
}

export function job(id) {
  if (!Object.hasOwn(jobs, id)) throw Error('Choose one of ' + Object.keys(jobs).join(', '))
  return jobs[id]
}
