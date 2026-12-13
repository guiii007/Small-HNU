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

## 大礼堂与老图书馆联览

此图块覆盖 001 与 002。先用同一局部坐标渲染[横屏](../renders/campus/plate.png)与[竖屏](../renders/campus/portrait.png)，按原有画风分别绘制。横图的风格参照来自 001 横屏日景，竖图参照新的横向联览。横屏暮色的颜色参考为 001 暮色，竖屏参考联览横屏暮色。四图中建筑轮廓共用同一对机位。屋面细分、侧窗与停车位置会漂移，后墙和庭院尤须按原始几何与实拍复核。

### [横屏日景](../modeling/art/campus/day.png)

```text
Finish my FIRST image as an extraordinarily detailed, warm, cozy micro-pixel-art overhead map of the two campus landmarks in the original orthographic composition. WIDE landscape 3:2. This is my own Blender model of Hunan University South Campus. The SECOND image is my approved artwork of one of the buildings from another angle, only for exact color palette, artistic style and fine texture. Maintain the positions, proportions, shapes, roof ridge intersections and spacing of the FIRST image with meticulous fidelity. Use exactly the same view as the first, no zoom and no crop. Exactly two separate buildings, keep both entire silhouettes unobscured. LOWER LEFT big long cream stone auditorium with two tiers of green glazed curved roofs, gable with small red tip, tiny entrance canopy with slender red pillars on left, 9 bays in dark timber on its long side. UPPER RIGHT red brick old library viewed from the BACK: two long green tiled projecting side wings, a wide center connecting block with TWO shorter green centrally placed roofs, two little flat dark terrace details, two vertical slits on the central red wall. No extra roofs, no additional buildings. A narrow band of unobstructed paved road MUST separate both structures. Preserve the paved road layout and crossing. Tiny human scale.
Fill the frame with the same beautiful sharp, detailed isometric miniature pixel art style, subtle jade roof tiles with sunlit ivory upturned ridges, golden afternoon light, richly painted sun dapples and crisp blue-green shadows as the second source. Replace all rough polygonal trees with lush layered dark green camphor forest, golden ginkgo highlights, a few russet maple crowns, detailed clusters of leaves to the very edge. Include a few pairs of miniature students with backpacks, tiny globe lamps and parked bikes and two or three tiny parked campus cars, some yellow leaves on pavers. Warm natural autumn. The forest surrounds the clearings. No horizon, sky, UI, words, labels, letters or symbols. No border, no fog, no gradients or blurred areas. A beautiful finely textured living campus map.
```

### [竖屏日景](../modeling/art/campus/day-tall.png)

```text
Redraw my FIRST image as an extraordinarily detailed, warm, cozy micro-pixel-art overhead map in precisely the same TALL portrait 2:3 (1024x1536) composition. The image to be edited is MY FIRST IMAGE, a Blender render of Hunan University south campus. My SECOND picture is a painting of the same two buildings from a different angle for color and texture ONLY. Preserve the original VERTICAL arrangement of buildings, original elevated orthographic camera view, scale, positions, roof and wall shapes and footprints, road layout, crossing and geometry of the FIRST image with meticulous fidelity. Do NOT turn this into landscape. Absolutely no text and no extra buildings. Maintain ample forest top and bottom, portrait view.
LOWER building is the long cream stone auditorium with two tiers of green glazed curved roofs, central white edged gable with small red tip, tiny lower entrance canopy with FOUR slender red pillars along the very bottom. TOP building is a wide red brick old university library viewed from the BACK: two long green tiled projecting side wings connected by a wide center with two centrally placed shorter green tiled roofs and two flat dark terrace details, two vertical slits on the central red wall. There is a narrow band of unobstructed paved road separating the buildings. Keep the tiny crosswalk and path. Preserve exactly which side is facing us and which side is hidden in FIRST image.
Use the same beautiful sharp, detailed miniature pixel map art style, subtle jade roof tile rows with sunlit ivory upturned ridges, golden afternoon light, richly painted sun dapples and crisp blue-green shadows as the SECOND image. The woodland surrounding these 2 buildings fills the entire frame to all edges. Change polygonal trees into lush layered dark green camphor forest, golden ginkgo highlights and a few deep coral and russet maples with rich sparkling pixel detail in clusters of leaves. Benches, standing globe lamps, two or three tiny parked campus cars, scattered pairs of tiny students with backpacks and bicycles on paths, yellow leaves on stone pavers. No sky, horizon, graphic elements, labels, logos, writing, words, letters, border, fog or blur. Cozy, richly textured and crisp.
```

### [横屏暮色](../modeling/art/campus/dusk.png)

```text
Relight my FIRST image only, which is our illustrated campus map of both Hunan University landmarks. Maintain the exact same wide landscape format 3:2, 1536x1024. The SECOND image is my artwork of just one of the buildings, provided only as a night color palette reference. Preserve all shapes and details of the first: the two separate complete buildings, roof lines and perspective, old red brick library in the back, cream stone auditorium in the foreground, golden trees, tiny cars, students, cobbles, stairs, lamps, cycles, paths, narrow street and all the eaves. Do not zoom or crop or move anything. Do not add or remove architecture. Every corner, lamp, plant and figure must remain at its original pixel coordinates. Repaint ONLY the light to convey a serene luminous campus at the end of blue hour in the same detailed rich miniature pixel-art style as my second picture. Deep moonlit teal and blue-violet canopy shadows, burnt gold and copper autumn trees, cool teal lacquered roof tiles with pearly highlights, a welcoming amber glow from some but not all of the gridded windows of both buildings, soft warm pools of light on paving and fallen leaves from the small globe lamps lining the pathways. Keep beautiful sharp botanical detail, gently luminous tree tops, brick red and yellow ochre walls. Not a dark overlay. Cozy and jewel-like, no typography, no labels, no text, absolutely no sky or horizon, no blur, no haze.
```

### [竖屏暮色](../modeling/art/campus/dusk-tall.png)

```text
Relight my FIRST image only, which is our illustrated campus map of both Hunan University landmarks. Maintain the exact same VERTICAL portrait format 2:3, 1024x1536. The SECOND image is my artwork of the same buildings from another angle, provided only as a night color palette reference. Preserve all shapes and details of the first: the two separate complete buildings one above the other, roof lines and perspective, old red brick library in the back, cream stone auditorium in the foreground, golden trees, tiny cars, students, cobbles, stairs, lamps, cycles, paths, narrow street and all the eaves. No change of camera angle. Keep the vertical path extending through the forest to the top and bottom edges and the full original vertical crop, do not zoom or move anything. Do not add or remove architecture. Every corner, lamp, plant and figure must remain at its original pixel coordinates. Repaint ONLY the light to convey a serene luminous campus at the end of blue hour in the same detailed rich miniature pixel-art style as my second picture. Deep moonlit teal and blue-violet canopy shadows, burnt gold and copper autumn trees, cool teal lacquered roof tiles with pearly highlights, a welcoming amber glow from some but not all of the gridded windows of both buildings, soft warm pools of light on paving and fallen leaves from the small globe lamps lining the pathways. Keep beautiful sharp botanical detail, gently luminous tree tops, brick red and yellow ochre walls. Not a dark overlay. Cozy and jewel-like, no typography, no labels, no text, absolutely no sky or horizon, no blur, no haze.
```

切换图块的明暗版本时保留原投影。用 `npm run art -- campus` 重新编码这一个区域，再运行 `npm run thumbs`，检查两组轮廓、道路与标签的相对位置。单栋原画独立保存。
