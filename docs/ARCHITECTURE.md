# 技术架构与返修方法

[运行入口](../README.md) · [验收](QA.md) · [美术](ART_DIRECTION.md) · [档案](../BUILDING_REGISTRY.md)

## 资产怎样走到网页

1. 每栋的 `buildings/编号-名称/asset.json` 记录固定编号、锚点、入口方位、资料等级、未知项与源文件。`scripts/registry.mjs` 检查路径和 ID，生成每栋 README、总表、`src/data/placements.json`。`STATUS.md` 记录历次返修。拍摄证据由 F 编号索引，照片路径不从网页引用。
2. `modeling/components/` 用 Python 生成几何、顶点色 Pigment 与材质。建筑、底座按集合独立，`MotionStudio` 用同一组位置重建简化版本。`build.py` 的 ASSETS 按 ID 选组件与机位。Blender 4.3.2、Cycles CPU、AgX、固定种子、正交相机。GLB 使用 +Y 向上。`pack.mjs` 依次去重、焊接、剔除无用数据和 Meshopt 压缩。保留原始颜色与法线，无需公网解码服务。
3. 检查多视角之后，用同机位底图制作横、竖与日、暮插画。生成式绘制有差异，原稿保存在 `modeling/art/`。从原稿运行 `npm run art -- 005` 与 `npm run thumbs` 即可重建网页文件。绘画步骤独立于网站构建。
4. `src/data/places.js` 登记地点、路径、集合名和缩略图。单栋描述、画面尺寸、标签和点击多边形在对应的 JS 中。`campus.js` 的 plotsInArt 表示当前联览包含的建筑。每栋只维护一份详细 GLB。`scripts/check-build.mjs` 从地点清单计算允许发布的文件，核验 public 与 dist，拒绝陌生文件和符号链接。`standalone.mjs` 从同一清单嵌入单文件资源。

## 坐标、方向与高度

- 统一 WGS84，锚点取已核对的外包框近似中点。`frontBearing` 表示从真北顺时针到入口向外方向的度数。Blender 单体 +Z 向上，入口朝局部 −Y。`location.js` 按校园所在纬度取经度每度 98180 米、纬度每度 110830 米，求相对东向和南向偏移并绕礼堂朝向旋转。这是小范围近似，禁止直接混用 GCJ-02。
- 001 在原点，002 的局部平面坐标约 (−0.514, 54.774) 米，转 180°。若缺任一实测地坪高度暂令相对 z 为 0。Three.js 位置取 (x,z,−y)，旋转绕 Y 轴。005 只有亭心锚点，朝向留空。007、009、010 位置按图上轮廓估计，入口朝向取照片与临路关系。登记坐标不自动加入联览。没有实测高程、路径规划和 GPS 服务。
- 联览重用单栋网格，另建 `precinct` 地面，避免庭院重叠。改一面墙通常只需重导该楼和运动模型。若改变位置、足迹或高差，运行 `npm run registry` 后检查 `precinct.py`、`grounds.py` 的步道、台阶、接触阴影和俯视净空，再重做受影响的图块。新增联览成员也须同步更新绘制脚本、两种构图和两种时段的热点。

## 运行时

- 原生 ES 模块、Vite、Three.js r180。`src/main.js` 协调模式、地点、时段、状态及弹窗，旧请求不能覆盖最近的选择。使用本地字体子集和 SVG 图标，音景由浏览器合成。
- `painting.js` 首屏只加载当前一幅 WebP，宽高比小于 0.96 时选竖幅。`controls/map.js` 的 artFrame 利用轮廓计算初始比例与边界。点击先逆变换至原始像素，再做点在多边形内判断。多栋各有独立区域。注意漂移、超宽屏边缘和画幅切换。`air.js` 用低频画布表现落叶与萤光，响应减少动态效果设置。
- `world.js` 按需加载 WebGL 2、GLTFLoader 和 MeshoptDecoder，按 URL 缓存源场景，浅克隆组装。轻量几何先显，详细模型就绪后替换。慢设备拖动时降低像素负载并用简模，静止后恢复细节。复用阴影贴图，拾取时保留底座对楼体的遮挡。单体检查视角隐藏庭院。没有 WebGL 2 时保留可用插画。联览只提供全景，选择楼体才进入单栋视角。

## 重建和补充

Windows 见首页。以下为仓库根目录 Bash 示例。`--save` 会覆盖同名工程，手工改过的工程先单独保留。仅检查渲染时删去 `--save --export`。不传 `--views` 可以只导出。默认 `build/` 保存中间文件，archive 要求该组机位齐全。

```sh
build_hnu() {
  blender -b --factory-startup --python-exit-code 1 -P modeling/scripts/build.py -- "$@"
}
build_hnu --building 001 --save --export --views west south east study plan --width 1240 --samples 18
build_hnu --building 001 --views island plate --width 1430 --samples 8
build_hnu --building 002 --save --export --views east south west study plan --width 1240 --samples 18
build_hnu --building 002 --views island plate --width 1500 --samples 10
build_hnu --building 005 --save --export --views plate island bridge front side rear study plan --width 1240 --samples 12
build_hnu --building 007 --save --export --views plate portal study side front rear plan island --width 1440 --samples 12
build_hnu --building 009 --save --export --views plate portal balcony side front rear study plan island --width 1440 --samples 14
npm run registry
blender -b --factory-startup --python-exit-code 1 -P modeling/scripts/precinct.py -- --export --views island plan --width 1350 --samples 8
blender -b --factory-startup --python-exit-code 1 -P modeling/scripts/precinct.py -- --views plate portrait --width 1380 --samples 8
for id in 001 002 005 007 009 campus
do
  npm run models -- "$id"
  npm run archive -- "$id"
  npm run art -- "$id"
done
npm run thumbs
```

新增一栋时先建档和证据卡，保留未知值。复制与本栋接近的组件结构，在建模、验证脚本中登记。在 [assets.mjs](../modeling/scripts/assets.mjs) 统一配置压缩、归档、插画与缩略图的文件名。给独立集合取稳定名字，运动版也须可用名字拆出建筑和底座。选定相机、缩放与平移边界，实测阴影覆盖、标签避让、缩略图、手机构图和拾取。补地点菜单、字体子集与许可说明，扩展单测、布局与交互脚本。最后更新进度和补拍表。

## 007 的屋面和题字

[建模脚本](../modeling/components/literature.py)的 SPAN 是横脊中心距的一半，RUN 是主坡水平进深，CROSS 是端翼坡宽，LENGTH 是端翼前后总长的一半。主坡和端翼内侧相接时，两边共用一条谷线。瓦条在各自的起点和终点之间生成，避免多个实体屋盖直接相穿。若获得新顶视，先改这些边界，再检查翼端、台阶和俯视图。

门廊在单栋介绍里拥有独立机位 portal。与 009 门厅共用视角名，各自控制目标和跨度。题字使用 Noto Serif CJK SC Bold 的七字[子集和许可](../modeling/fonts/OFL.txt)，文字按照片字序轮廓化为三角面，删去临时字体对象后再保存工程。网页直接加载网格。重做子集时用字体工具对 NotoSerifCJK-Bold.ttc 选择简中面并保留“湖南大學第二院”七字。书体仅为示意。插画不显示小字，照片也未用于贴图。


## 009 的回廊、机位和接缝

[墙线](../modeling/components/dormitory.py)采用局部米级坐标。RIM 表示逆时针外圈，COURTS 表示顺时针天井，均使用正交边。[屋面组件](../modeling/components/hipped.py)先外放出檐，再以到最近有限墙段的切比雪夫距离乘坡度求高。各小格内分割平面，用共线边的区间求交配对正脊、斜脊和谷线。瓦垄在分坡线处结束。用于近似等坡硬折面，不能直接套在礼堂的曲檐。用 `python -m unittest discover -s tests` 检查投影面积、冠部高度、瓦行端点与内院开口。外挑量改变时检查天井是否仍然开放。

[门窗组件](../modeling/components/masonry.py)在矩形墙上实际留窗洞，在直角外转角省去与相邻墙重合的端面。圆窗以径向填充接回方洞。题字使用建模字体子集 signs.otf，正文和字序在脚本里，保存前删除字体对象。夜间自发光按网页 GLB 线性顶点色量化后的 (9, 15, 22) 识别，动态与静止保持一致。

[地址片段](../src/data/routes.js)记录地点、预设视角与可选暮色。例如 `#009/portal`、`#009/balcony/dusk`、`#007/3d`。链接只解析登记的编号和机位，不接受外部模型路径。不支持 WebGL 时保留对应地点插画。模型机位参数后两项可单独指定 Three.js 的目标 X、Z，近景绕选定构件旋转。导出单栋请在提交后运行 `npm run bundle -- 009`，打包脚本只从 HEAD 列出明确的单栋文件和可复用组件。


## 010 的歇山、门廊与池岸

[`crossroof.py`](../modeling/components/crossroof.py)用同一个坡降参数控制主坡、两翼和四条谷线。在歇山交界处分段求每垄筒瓦的起止范围。搭瓦线跟随离散化后的坡面，水平段合并共线点。若改弯曲度或飞檐高度，重做俯视与后院渲染，再运行 `modeling/scripts/validate.py`。它复开源文件，沿竖直方向探测实际瓦面，若水平支撑的角点高过曲面或余量小于 2.5 厘米会报错。

[`arcade.py`](../modeling/components/arcade.py)在墙面局部坐标生成门厅、拱腹、扇形上亮、石卷纹和栏板。上栏短而浅，下层挑板覆过柱顶。[`glen.py`](../modeling/components/glen.py)按 [G66](../references/campus/maps/README.md) 简化东侧岸线，裁到独立底座的西缘。地形切片不包含 005，不能直接拼底座。动静两版保持相同植被种子和岸线。正式分区需重新计算统一地面。
