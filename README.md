# Small-HNU
A warm, interactive 3D miniature world of Hunan University, built with Blender, Three.js and AI-assisted development.

# 方寸湖大

**[打开南校区微缩世界](https://guiii007.github.io/Small-HNU/)**　·　[建筑台账](BUILDING_REGISTRY.md)　·　[实拍补充清单](FIELDWORK.md)　·　[进展与已知问题](PROGRESS.md)

[![大礼堂插画漫游，点击进入可交互网页](renders/web/desktop.jpg)](https://guiii007.github.io/Small-HNU/)

从岳麓山脚的大礼堂开始，沿着两楼之间的小路去老图书馆，再到荷池看吹香亭。也可以去中国语言文学学院，抬头看第二院山墙上的七个字。沿着[第九寄宿舍](https://guiii007.github.io/Small-HNU/#009)的白色腰线，找找藏在转角里的圆窗和弧形阳台。到[马克思主义学院](https://guiii007.github.io/Small-HNU/#010)可以沿池边看绿瓦翘角，或走近看拱窗上的卷纹。项目以湖南大学南校区为范围，用能独立返修的三维模型逐步搭建校园。借鉴 [Small SF 的制作思路](docs/SMALL_SF_STUDY.md)，用斜俯视的细像素插画表现林荫、窗灯和水面。切到 3D 可以绕到屋后看构造。

| 可访问地点 | 资料和可编辑模型 | 网页中的效果 |
| --- | --- | --- |
| 001 大礼堂 | [档案](buildings/001-auditorium/) · [Blender](modeling/blender/auditorium.blend) · [GLB](public/models/auditorium.glb) | [正面](renders/web/model-front.jpg) · [黄昏](renders/web/dusk.jpg) |
| 002 老图书馆（特藏分馆） | [档案](buildings/002-old-library/) · [Blender](modeling/blender/library.blend) · [GLB](public/models/library.glb) | [插画](renders/web/library.jpg) · [庭院](renders/web/library-3d.jpg) |
| 005 吹香亭 | [档案](buildings/005-chuixiang/) · [Blender](modeling/blender/pavilion.blend) · [GLB](public/models/pavilion.glb) | [荷池](renders/web/pavilion.jpg) · [石桥](renders/web/pavilion-model.jpg) |
| 007 中国语言文学学院 | [档案](buildings/007-chinese/) · [Blender](modeling/blender/literature.blend) · [GLB](public/models/literature.glb) | [门廊近景](renders/web/literature-portal.jpg) · [竖幅暮色](renders/web/literature-phone-dusk.jpg) |
| 009 第九寄宿舍（公共管理学院） | [档案](buildings/009-dormitory-nine/) · [Blender](modeling/blender/dormitory.blend) · [GLB](public/models/dormitory.glb) | [双院](renders/web/dormitory.jpg) · [弧台](renders/web/dormitory-balcony.jpg) · [门厅](renders/web/dormitory-portal.jpg) |
| 010 马克思主义学院 | [档案](buildings/010-marxism/) · [Blender](modeling/blender/marxism.blend) · [GLB](public/models/marxism.glb) | [池畔](renders/web/marxism.jpg) · [券廊](renders/web/marxism-portal.jpg) · [后院](renders/web/marxism-valley.jpg) |
| 两楼同览 | [定位说明](references/campus/maps/) · [地面](public/models/precinct.glb) | [联览](renders/web/map.jpg) · [沙盘](renders/web/campus.jpg) |

## 怎么玩

- 点地点菜单换景，点屋顶标签或建筑看介绍。联览可以独立选楼。点太阳或月亮换时段，声音默认关闭。
- 在插画上拖动、滚轮或双指缩放。3D 下拖动旋转，右键或双指平移，定位键回全景。介绍里的正面、侧面和屋顶会单独展示楼体。进入中国语言文学学院，点楼名再选「看门廊」，可以近看旧题字。
- 网页版复制地址即可分享地点、时段和预设机位。试试[马克思主义学院的券廊](https://guiii007.github.io/Small-HNU/#010/portal)、[后院暮色](https://guiii007.github.io/Small-HNU/#010/valley/dusk)、[九舍门厅](https://guiii007.github.io/Small-HNU/#009/portal)、[亮灯的圆窗与弧台](https://guiii007.github.io/Small-HNU/#009/balcony/dusk)或[第二院题字](https://guiii007.github.io/Small-HNU/#007/portal)。手动转动的角度不写入链接。
- 推荐使用支持 WebGL 2 的近期 Chrome 或 Edge。关闭 WebGL 仍可看插画。比例、地形和景观有艺术化推测，校园尚未连片，不能用于导航或测量。

## Windows 笔记本运行

安装 Git for Windows、Node.js 24 LTS（最低 22.13）。打开 PowerShell。照片和母版较大，仅浏览可直接用上方网页。

```powershell
git clone --branch work --single-branch https://github.com/guiii007/Small-HNU.git
cd Small-HNU
npm ci
npm run dev
```

浏览器打开终端所列的地址，通常为 http://localhost:5173/ 。按 Ctrl+C 停止。PowerShell 若限制执行 npm.ps1，可使用 npm.cmd。已打包 GLB、字体和插画随仓库提供，运行网页无需安装 Blender 或配置服务密钥。

如果只想运行和改模型，可以用下面的方式代替上面的完整克隆，跳过约 571 MiB 的首批实拍子目录。要做全量照片核验时使用完整克隆。

```powershell
git clone --depth 1 --filter=blob:none --no-checkout --single-branch --branch work https://github.com/guiii007/Small-HNU.git
cd Small-HNU
git sparse-checkout set --no-cone '/*' '!/buildings/inbox/*/'
git checkout work
npm ci
npm run dev
```

- 正式预览依次运行 `npm run build` 和 `npm run preview`。只部署生成的 `dist/`，保留 .nojekyll。禁止把仓库根目录作为网站发布。
- `npm run standalone` 输出单文件 `build/Small-HNU.html`，含所有地点、模型和许可。下载到本地再打开。如果浏览器限制本地文件，用上面的 HTTP 预览方式。
- 只带走一栋可运行 `npm run bundle -- 009`。生成的 `build/Small-HNU-009.zip` 取自当前 Git 提交，含 Blender 源文件、脚本、网页模型、插画和对照图，不含实拍。改编号可打包其他已开放单栋。
- 复核模型可安装 Blender 4.3.2。以下例子重建 005，**会覆盖对应 .blend 和网页模型**，手工改动请先另存。只检查渲染可省略 `--save --export` 及打包步骤。

```powershell
$blender = 'C:\Program Files\Blender Foundation\Blender 4.3\blender.exe'
& $blender -b --factory-startup --python-exit-code 1 -P modeling/scripts/build.py -- --building 005 --save --export --views plate island bridge front side rear study plan --width 1240 --samples 12
npm run models -- 005
npm run archive -- 005
& $blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P modeling/scripts/validate.py
```

重建 010 使用 `plate portal study side front rear plan valley island`，宽 1440，14 次采样。重建 009 的机位为 `plate portal balcony side front rear study plan island`，宽 1440，14 次采样。重建 007 时，将上例的 005 改为 007，视角改为 `plate island portal front side rear study plan`，宽度改为 1440。题字所需的 [Noto Serif CJK 字体子集](modeling/fonts/OFL.txt) 已随脚本提供。其他建筑机位、联览和打包见[技术架构](docs/ARCHITECTURE.md)。测试顺序、浏览器安装和实测范围见[质量检查](docs/QA.md)。

## 参与和接续

- 手上有校园照片时看[拍摄路线](FIELDWORK.md)和[上传说明](buildings/README.md)。上传到公开仓库会公开原片，先处理人脸、车牌和定位。照片会在下一次开发时核查。
- 开发者先读 [AGENTS](AGENTS.md)、[PROGRESS](PROGRESS.md)、[TODO](TODO.md)。`buildings/` 记录各栋编号、来源、状态、照片与文件指向。`references/` 收录[来源与许可判断](references/SOURCES.md)。
- `modeling/` 保存 Blender 工程、组件、脚本和插画原稿。`renders/` 收录多机位渲染和[真实网页截图](renders/web/)。见[美术规范](docs/ART_DIRECTION.md)与[创作记录](docs/ART_PROMPTS.md)。
- `src/` 含地点数据、视图和输入控制。`public/` 含浏览器直接读取的模型、插画与许可。`scripts/` 负责台账、照片扫描、发布检查和离线导出。`tests/` 含几何与交互测试。`docs/` 记录方案和复核方法。

## 声明与权利

「方寸湖大」为非官方、非商业性质的个人校园文化与数字艺术项目，与湖南大学官方无隶属关系。

本项目以校园文化展示、数字艺术创作及技术学习为目的。

项目代码、原创模型、美术与照片的最终许可由各权利人决定，尚未指定统一开放许可。第三方组件和字体遵循[各自条款](public/THIRD_PARTY_NOTICES.txt)。地理参考 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，ODbL 1.0。资料链接仅用于建筑研究。
