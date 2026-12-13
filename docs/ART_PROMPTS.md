# 插画母版与创作步骤

先以 Blender 固定镜头画出建筑、铺地和外轮廓，再用图像生成工具辅助重绘。所有输入均来自本仓库自建模型或已生成的原创插画。未将网络照片、第三方地图影像或 Small SF 的图块输入生成工具。输出用于艺术表达，细节有漂移，不能倒推为建筑证据。

## 001 大礼堂

以下为制作要点的复述，未留存逐字提示。输入为[固定机位底图](../renders/plate.png)。保持正交斜俯机位、墙身比例、多层青绿瓦坡、浅色脊边、四柱红门廊和短檐。以岳麓山秋日的林荫包围小径，铺上细碎树影、少量银杏与橙色树冠，保留步行学生、庭灯等比例参照。要求原尺寸可看见成簇的细像素，铺满画面，不出现天空、文字或边框。

1. 先核[横屏日景](../modeling/art/day.png)与底图，优先核廊柱、正脊、进深与窗列。
2. [竖屏日景](../modeling/art/day-tall.png)向上下延展林地，保持整栋可见。
3. 分别从日景改出[横屏暮色](../modeling/art/dusk.png)和[竖屏暮色](../modeling/art/dusk-tall.png)。只改天色、窗灯、庭灯和树影。对照日景复查檐角。
4. 插画简化了窗格、门扇与局部屋脊。严谨查看建筑用独立三维观察机位，考证看[证据卡](../references/buildings/auditorium/README.md)。

## 002 老图书馆

以下保留本次生成的英文提示文本。宽图以[底图](../renders/002-old-library/plate.png)为建筑依据，001 仅给色彩与笔触参考。日景通过后再竖向延展和分别重照明。提示中的尺寸、窗数为**约束意图**，不保证输出图完全遵从。竖图实测建筑占宽约 74%，已按实际轮廓配置取景和点击范围。

### [横屏日景](../modeling/art/002-old-library/day.png)

```text
Redraw my FIRST source image at landscape 3:2 (1536x1024) as a finished richly detailed campus pixel-art map illustration from exactly that orthographic viewpoint. This is my own Blender model of the Hunan University old library special collections building. The SECOND image is my earlier illustration of a DIFFERENT hall, provided ONLY as an exact style/color reference. NEVER include any of the architecture from the second image. Follow the first image's shapes and measurements meticulously, centered, same framing, full bounding box, no perspective. The very wide red brick historic Chinese library spans about 70% of picture width, centered with open space on all sides. Preserve the first image's exact number of wings and roof shapes, positions, muted red brick masonry, the central emerald hipped roof and lower rear behind it, two projecting green glazed hip-and-gable roof side wings with ivory upturned edges, narrow lower connecting roofs with little flat recesses, east entrance facade with NINE tall narrow dark vertical glass ribbons alternating with thin red brick piers, THREE pale stone arch openings at its base, three balcony railings and broad steps below. Each wing has dark vertical grouped windows and a small stone balcony. No plaques, signs, calligraphy, words or logos. Do NOT change geometry or add buildings. Keep the recognizable red masonry.
Paint the surroundings in the same premium detailed, cozy, tiny world style as my second source. Warm amber afternoon light from the upper left, crisp sun glints on the green tile rows, tiny textured pixels along the brick courses, cream ridges, jade tiles, sharp blue-green and gold clusters of jewel-like leaves in a lush hillside forest, scattered golden gingko trees, just a few persimmon orange crowns, dappled shadows, warm stone paving with checker pavers along the wings, globe streetlamps, some fallen yellow leaves scattered on paths. Six or seven minuscule university students, in pairs with backpacks on the forecourt and central paved footpath, parked bicycles, a tiny cat. Foreground path continuous to bottom right. No sky, no border, no text, no floating cutout. Dense full-bleed richly colored image. Botanical detail edge to edge, crisp artful pixel-like clusters at native resolution like the SECOND image, beautiful matte painted shadows, no blur, no 3D-render look.
```

### [竖屏日景](../modeling/art/002-old-library/day-tall.png)

```text
Extend my original illustration VERTICALLY into a full bleed 2:3 portrait lockscreen illustration (1024 wide x 1536 tall). Maintain all of the exact red brick library building, centered at y=48% and very slightly smaller so it now occupies 64% of the CANVAS WIDTH (the building's left and right roof corners must be at x=18% and x=82% with PLENTY OF FOREST ON BOTH SIDES). Both wings must be fully visible, absolutely no cropping. Do NOT re-design any part of the building. Keep the same orthographic camera, the number and arrangement of ALL the roof forms and wing gables, nine tall narrow window ribbons alternating with red piers, three arches below the central balcony, white steps, checker paving and a tiny orange cat. No new buildings. Preserve the crisp and warm detailed micro-pixel map art palette, jade roof tiles, golden green tree clusters, late afternoon sunlight. Fill the entire top third with lush dappled sunlit autumn forest and a winding brick footpath continuing from the source. Extend the foreground footpath gently to the bottom of the portrait picture between layers of richly detailed shadowy camphor leaves, warm ginkgo and russet maple trees at the edges; a couple of tiny students walking a bicycle home. Comforting, beautifully precise, textured. Absolutely no sky or horizon line, border, signs, words or graphic elements.
```

### [横屏暮色](../modeling/art/002-old-library/dusk.png)

```text
Strict relighting edit of my FIRST source image in landscape 3:2, 1536x1024. Repaint the identical red brick historical library at blue hour. Keep the framing, geometry, camera, paths, trees, EXACT roofs, plate boundaries, proportions, tiny students and cat, balconies, three arches, nine vertical ribbons of windows identical to the FIRST reference. No movement, no new buildings or sky, no words, no logo. All architectural shapes and windows should match the FIRST source pixel for pixel. The second image is only a COLOR REFERENCE for our project's luminous evening palette and cozy atmosphere. Change only the time and lighting: subtle blue violet shadows across ground and trees, vibrant teal ridges catching moonlight, golden autumn treetops, gentle amber reading light pouring through many but not all gridded windows, inviting warm glow behind the three entrance arches, pools of honeyed lamplight from the round outdoor lamps gently lighting fallen leaves, students and checkered paving, rich deep blue-green on foliage with clear sparkling micro pixel art detail. Matte refined miniature art. Keep red brick legible. No blur. No additional foreground elements.
```

### [竖屏暮色](../modeling/art/002-old-library/dusk-tall.png)

```text
Strict relighting edit of my FIRST source image in PORTRAIT FORMAT 2:3, 1024x1536. Preserve the full vertical picture incl. trees and curved path and two people walking a bicycle at bottom. Do not zoom in or crop. Repaint the identical red brick historical library at blue hour. Keep the framing, geometry, camera, paths, trees, EXACT roofs, plate boundaries, proportions, tiny students and cat, balconies, three arches, nine vertical ribbons of windows identical to the FIRST reference. No movement, no new buildings or sky, no words, no logo. All architectural shapes and windows should match the FIRST source pixel for pixel in portrait format. The second image is only a COLOR REFERENCE for our project's luminous evening palette and cozy atmosphere. Change only the time and lighting: subtle blue violet shadows across ground and trees, vibrant teal ridges catching moonlight, golden autumn treetops, gentle amber reading light pouring through many but not all gridded windows, inviting warm glow behind the three entrance arches, pools of honeyed lamplight from the round outdoor lamps gently lighting fallen leaves, students and checkered paving, rich deep blue-green on foliage with clear sparkling micro pixel art detail. Matte refined miniature art. Keep red brick legible. No blur. No additional foreground elements.
```

## 恢复与替换

生成工具有随机性。仓库保存所有通过选择的完整 PNG，运行与重新编码不依赖云端绘图服务或密钥。在根目录运行 `npm run art -- 001` 或 `npm run art -- 002`，再运行 `npm run thumbs`。更换母版先保留旧版本，对比首末帧与昼暮叠合，调整对应的 `src/data/*.js` 中的轮廓和标记。重新检查桌面、手机和触控，其他建筑无需重绘。
