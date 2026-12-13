# 建筑台账与实拍上传入口

拍好后点表格中的**上传目录**，选择 **Add file → Upload files**，挑选照片，再点 **Commit changes**。可多选，文件名和顺序随意。如果目录尚未合并到默认分支，先切到 `work`。**不知道楼名或没在表中，放进[待整理目录](buildings/inbox/)。**

这里是公开仓库。只传自己拍摄、愿意永久公开且没有隐私问题的照片，检查人物、车牌和定位。参见[上传说明](buildings/README.md)和[现场清单](FIELDWORK.md)。

| 编号和名称 | 照片上传目录 | 已核照片数 |
| --- | --- | ---: |
| [001 · 大礼堂](buildings/001-auditorium/README.md) | [上传到 001-auditorium](buildings/001-auditorium/field-photos/) | 0 |
| [002 · 老图书馆（特藏分馆）](buildings/002-old-library/README.md) | [上传到 002-old-library](buildings/002-old-library/field-photos/) | 0 |
| [003 · 科学馆（校办公楼）](buildings/003-science-hall/README.md) | [上传到 003-science-hall](buildings/003-science-hall/field-photos/) | 0 |
| [004 · 岳麓书院（院落群）](buildings/004-yuelu-academy/README.md) | [上传到 004-yuelu-academy](buildings/004-yuelu-academy/field-photos/) | 0 |

## 开发进度

编号点进返修记录。已核数来自[实拍复核日志](buildings/PHOTO_LOG.md)，待判读照片用 `npm run photos:remote` 检查。楼栋总评与单个构件的可信度分别管理。

| 编号 | 资料 | 开发状态 | 建模进度 | 美术检查 | 待核与优化 | 场景 |
| --- | --- | --- | --- | --- | --- | --- |
| [001](buildings/001-auditorium/STATUS.md) | B | 单栋可交互 | 外观精模与轻量版，东端近似 | 多视角校核，横竖昼暮插画通过构图检查 | 东端开口、双侧窗列、檐口衔接 | 独立插画与沙盘、两楼三维联览 |
| [002](buildings/002-old-library/STATUS.md) | B | 单栋可交互 | 外观与轻量版，侧翼窗列暂估 | 五视角已修穿檐，昼暮横竖构图已核 | 翼楼外墙、西侧低窗、连接体 | 独立插画与沙盘、两楼三维联览 |
| [003](buildings/003-science-hall/STATUS.md) | C | 候选建档 | 未建模 | 未评 | 校核楼名与轮廓，补两翼转角和背面 | 未放置 |
| [004](buildings/004-yuelu-academy/STATUS.md) | C | 院落群索引 | 未分栋 | 未评 | 区分院落与各屋脊，核对门前高差 | 已识别范围，不以院界代替建筑 |

- **A**　多方向证据充分，可细化主次构件。
- **B**　主体可确认，先做有依据的部分。遮挡、背面与尺寸分别标注。
- **C**　资料稀少，先存档或只放已确认的轮廓。避免猜建。

编号永久保留。由各目录的 `asset.json` 与实拍日志生成，更新请运行 `npm run registry`。
