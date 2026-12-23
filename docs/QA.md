# 质量检查

## 2026-12-23 · 中国语言文学学院

开发提交 `85d610b`、`fab848e`，发布 `6dd7a74`。本轮沿用下文环境和命令。

- 4 份 .blend 逐一重开，007 楼体与前后庭各 19 个网格。完整三角面数分别 155239 和 140736。简模从 91252 减至 44476 三角面，639324 字节。独立解压 007 模型包，从脚本重新渲染门廊并导出网格，按仓库工具压缩后 3 份 GLB 与发布文件逐字节一致。
- 27 项 Node 测试、5 个地点 × 23 种视口共 115 组布局通过。增加三维题字边界、球场、横竖命中与专属机位测试。实拍扫描仍为 97 张，未新增。
- 本地 Chromium、断网 HTML 和 GitHub Pages 均通过交互回归，无页面及控制台报错。模拟 390 × 844 手机点开[学院门廊](../renders/web/literature-portal-phone.jpg)，能读出自右向左的七个字，四根柱子与三道拱窗都在画面内。测试放大可用、复位、楼体拾取、切侧面与返回老图书馆，返回后隐藏专属按钮。新增 [7 张截图](../renders/web/)，累计 35 张。
- 离线版 60,839,749 字节。网站 49 个响应共 45,795,852 字节，与正式构建逐一比较相同。另有 .nojekyll。网页首屏不下载三维模型。
- 本地首个礼堂模型提交约 1.13 秒，完整模型可见约 3.06 秒。软件渲染连续转动的 24 次动画回调约 12.8 次/秒。样本会受并发任务影响，未验证实际手机、Windows 显卡或 Safari。

## 2026-12-22 · 吹香亭

本轮基准为源码 `a2b7bcf`，静态发布 `52a320a`。Linux x64，Node.js 24.22.3、npm 11.19.1、Blender 4.3.2、Chromium 156.0.8078.79。浏览器由 Playwright 驱动，WebGL 2 通过 SwiftShader 软件渲染。所有检查均使用作品自己的模型、渲染或测试生成的假照片。

## 重跑方法

在项目根目录先运行 `npm ci`。浏览器脚本优先使用 CHROMIUM_PATH 或 Linux 的 /usr/bin/chromium，也可通过 Playwright 安装。

```sh
npx playwright install chromium
npm test
npm run build
npm run test:layout
npm run test:browser
npm run standalone
node tests/browser.mjs --standalone
node tests/browser.mjs --url=https://guiii007.github.io/Small-HNU/
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P modeling/scripts/validate.py
```

`node tests/browser.mjs --captures --perf` 重新截取[网页实图](../renders/web/)并附加旋转采样。默认截图只保存在忽略的 test-results。不要让两个截图任务同时覆盖同一批归档。单个性能样本仅用于观察，复测时关闭其他渲染工作。

## 结果与边界

| 对象 | 实测与修正 |
| --- | --- |
| 模型 | 重开 001、002、005，分别 33、35、31 个可编辑网格。材质、顶点色、正交相机、网格合法性和无外链通过。005 模型 79432 三角面，池桥 81092，运动版合计 41170。侧面机位隐藏近岸树，便于复核桥券。 |
| 构建 | 10 套档案及链接通过。23 项 Node 测试全过，含 GLB 实际解码、材料、相对坐标、轮廓、命中、照片去重与导出拒绝非登记文件。树冠超出底座，改为实测 Layered_plinth 的 28 × 30 米模型边界，并另测冠幅。 |
| 响应式 | 23 种视口 × 4 个地点 = 92 组。修复 380 × 380 吹香亭标签被隐藏。检查标签数、控件遮挡和越界，禁 WebGL 后仍可打开详情。首屏只请求一幅主画且没有 GLB。 |
| 浏览器 | 正式预览通过点击、缩放、平移、拖动旋转、键盘、模拟触摸、缩放后点选、复位、音效开关、昼暮和地点切换。测试联览空地与两栋分别点选、近景切换与返回、亭身三维拾取与近距离放大。未捕获页面异常或控制台错误。 |
| 离线 | 49,134,993 字节 HTML。首次并行测试在注入页面时超出 20 秒，仅将注入等待调整到 120 秒。重跑 Chromium 断网加载完整 HTML，交互通过，未请求 HTTP 资源。云端限制直接访问 file URL，使用 setContent，尚未验证 Windows 双击和手机文件管理器。单独验证照片工具去 EXIF、报错与清空，未联网，工具不做人脸打码。 |
| 独立复现 | 早期 `1ee3cce` 从 GitHub 克隆，重导两栋和联览。此次全新浅克隆 `a2b7bcf`，稀疏检出跳过实拍子目录，安装依赖，重开三份工程，从脚本重新导出 005、压缩三个 GLB、转换四幅原稿与重建缩略图。23 项测试通过，Git 干净，dist 逐文件比较相同。 |
| 发布 | GitHub Pages 构建 built。入口及所有公开运行文件共 41 个响应，合计 37,017,012 字节，与 dist 原始字节一致。另有 .nojekyll 标记。线上 Chromium 完整交互回归通过，无页面及控制台错误。这个数是全站合计，浏览时按需下载。 |

## 目视检查与性能

检查[大礼堂正面](../renders/web/model-front.jpg)与[夜景](../renders/web/dusk.jpg)、[老图书馆](../renders/web/library-3d.jpg)、[联览](../renders/web/map.jpg)、[地点菜单](../renders/web/locations.jpg)、吹香亭[庭院](../renders/web/pavilion-model.jpg)、[正面](../renders/web/pavilion-front.jpg)、[手机日景](../renders/web/pavilion-phone.jpg)与[手机暮景](../renders/web/pavilion-phone-dusk.jpg)。重点看主屋脊未被控件盖住、各楼入口与背墙可辨、切换时段构图稳定。宽屏画面可裁去桥头近岸，竖幅保留完整桥头。细节变化见[美术规范](ART_DIRECTION.md)。

本次从点 3D 到大礼堂首帧提交、完整模型可见，本地分别约 3.74 和 8.32 秒，离线注入后约 2.83 和 7.24 秒。线上在其他任务并行时为 6.34 和 17.26 秒。1024 × 680 连续转动的 24 次动画帧回调里，23 次用运动版，约 8.6 次/秒。不同负载下数值波动大，软件渲染有明显迟滞，不能据此承诺真机帧率。当前首屏与三维解耦，先显示轻量版，再切完整模型。真实 Windows 集显、独显、安卓 Chrome、iOS Safari 和弱网仍待复测。
