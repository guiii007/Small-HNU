# 参考目录 · 2026-12-13 UTC

从 [ASSET_INDEX.csv](ASSET_INDEX.csv) 按编号查原网页、图片、时间、用途、可见特征与许可。以本次在云端取得的响应为准，外站随时可能变动。仅保留观察笔记和链接。没有将外部照片、图瓦、原始坐标表或街景贴进模型、网页或送交生成工具。

- [大礼堂证据与尺寸推断](buildings/auditorium/README.md) · [补拍优先级](FIELDWORK.md)
- [空中视角](campus/aerial/README.md) · [地理校核](campus/maps/README.md) · [校园气氛](campus/landscape/README.md)
- [特藏分馆](buildings/old-library/README.md) · [科学馆](buildings/science-hall/README.md) · [岳麓书院](buildings/yuelu-academy/README.md)
- [美术与交互参考](../docs/SMALL_SF_STUDY.md)

## 核查过程

逐个检查首批候选网页或图片。可访问的图集先核对图注和正文，再挑结构相关图逐张看，未下载整站。网页标题和图片成功解码分别检查。文中的发布日只代表文章，不推定快门时间。页面没有日期就留作未知。素材编号 S01–S27 对应最初链接按首次出现排序，后缀是本轮页面 img 元素的零基序号，存档后不要随页面改版重编号。W 是另找的 Commons 照片，G 是地理资料。一个链接多张图时每张采用的图各一行。未采用的候选页也可查。

**访问限制**　视觉中国 S03 返回 403，仅记录候选页。知乎专栏 S06/08/20/21 返回 403 验证页，直图 S07 返回 403。搜狐 S11/22 返回 403。微博 S24 的 HTTP 200 实为访客验证页。没有绕过验证。用 S04、W43/44/46 补正面，用 S05、W45 补侧面。S23 转载页能读，原微信文章连接被拒。S25 在 S23 的“12 后湖”段匹配到同一链接，仅查看其指向的原图 CDN，不用代理取图，发布权仍待核实。开源地图主 API 可用，Overpass 本次 503，不需要依赖它。

**重复与错名**　S12、S13 是同一雪景的不同尺寸，S05-19 与 S14-7 也属同一构图，两对各只算一次。S01-6、S02-8 同场景近似，不能用来独立验证不同年份。S04-14、W41、W42 中更靠近镜头的红砖多翼楼是老图书馆。S05-17 标“科学馆”的正面与 S09、S12 的校名牌立面吻合。S04 与 S14 中的“红楼”俗称需视具体图注解读，不能把所有红色墙体都归为一楼。未把财院校区的水上教学楼当成本期环境。

## 补充查找

从[学校首页](https://www.hnu.edu.cn/)导航到 G40。试探的 /hdgk/xydt.htm、/hdgk/xyfg.htm、/xysh/xydt/nxq.htm、/xysh/xyfg.htm、/xysh/hdjg.htm、/hdgk/xxls.htm 均为 404。[历史沿革](https://www.hnu.edu.cn/hdgk/lsyg.htm)和[学校简介](https://www.hnu.edu.cn/hdgk/xxjj.htm)可读，未将概况当作单体测绘。中文百科单独的“湖南大学大礼堂”页 404，改看整个早期建筑群条目与 [Commons 分类](https://commons.wikimedia.org/wiki/Category:Hunan_University)。维基英文[湖大](https://en.wikipedia.org/wiki/Hunan_University)及[书院](https://en.wikipedia.org/wiki/Yuelu_Academy)的点位只辅助确定查询范围。辅助开源项目未引入代码或资源。

## 继续入库

1. 在对应建筑目录维护证据表。新照片给新 ID，记录直接图链和上下文页、署名、图像尺寸、明示许可与访问日期，标注图像主体和方位。无法核实时写未知。补拍请先裁去人脸、车牌、敏感内容，去除不必要的定位和设备信息。
2. 前后角度先用屋脊方向、相邻建筑、地标核对。先查重复构图，再更新 A/B/C 判断，记录相关脚本参数、待核问题和修订原因。新图若推翻旧判断，保留历史记录。
3. 本地观察用原片放在仓库外。公开前逐项确认授权范围。开放授权图仍需遵守具体署名、相同方式共享或其他条款。此处的分发列描述原图许可，不表示本仓库收录了原图。
