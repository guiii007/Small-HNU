import record from '../../buildings/005-chuixiang/asset.json' with { type: 'json' }

export const pavilion = {
  id: record.id,
  name: record.name,
  description:
    '沿着桥头一对小石狮的目光，走上双孔石桥。吹香亭的六条青脊在宝顶相遇，檐角向上翘起。试着从屋顶往下看，数数水面上这朵六瓣花。',
  anchor: record.anchor,
  assets: record.models,
  images: record.plates,
  alt: '吹香亭的六角青灰瓦顶映在荷池里，一座白石拱桥通往岸边',
}

// Like the 3D view, only the pavilion is selectable. The bridge is part of the pond.
export const plates = {
  wide: {
    size: [1536, 1024],
    center: [768, 460],
    marker: [769, 158],
    footprint: [
      [512, 207],
      [563, 260],
      [636, 275],
      [704, 247],
      [744, 201],
      [769, 128],
      [791, 200],
      [835, 246],
      [915, 273],
      [975, 259],
      [1024, 204],
      [1017, 368],
      [975, 417],
      [944, 452],
      [952, 751],
      [777, 799],
      [585, 704],
      [596, 450],
      [540, 410],
      [518, 355],
    ],
  },
  tall: {
    size: [1024, 1536],
    marker: [513, 487],
    footprint: [
      [342, 519],
      [380, 554],
      [426, 572],
      [467, 557],
      [499, 517],
      [513, 471],
      [530, 518],
      [560, 556],
      [601, 570],
      [648, 556],
      [681, 522],
      [678, 624],
      [630, 684],
      [635, 885],
      [516, 916],
      [389, 855],
      [398, 684],
      [353, 636],
    ],
  },
}
