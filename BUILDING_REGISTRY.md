# 建筑台账与实拍上传入口

拍好后点表格中的**上传目录**，选择 **Add file → Upload files**，挑选照片，再点 **Commit changes**。可多选，文件名和顺序随意。如果目录尚未合并到默认分支，先切到 `work`。**不知道楼名或没在表中，放进[待整理目录](buildings/inbox/)。**

这里是公开仓库。只传自己拍摄、愿意永久公开且没有隐私问题的照片，检查人物、车牌和定位。参见[上传说明](buildings/README.md)和[现场清单](FIELDWORK.md)。

| 编号和名称 | 照片上传目录 | 已核照片数 |
| --- | --- | ---: |
| [001 · 大礼堂](buildings/001-auditorium/README.md) | [上传到 001-auditorium](buildings/001-auditorium/field-photos/) | 0 |
| [002 · 老图书馆（特藏分馆）](buildings/002-old-library/README.md) | [上传到 002-old-library](buildings/002-old-library/field-photos/) | 0 |
| [003 · 科学馆（校办公楼）](buildings/003-science-hall/README.md) | [上传到 003-science-hall](buildings/003-science-hall/field-photos/) | 0 |
| [004 · 岳麓书院（院落群）](buildings/004-yuelu-academy/README.md) | [上传到 004-yuelu-academy](buildings/004-yuelu-academy/field-photos/) | 0 |
| [005 · 吹香亭](buildings/005-chuixiang/README.md) | [上传到 005-chuixiang](buildings/005-chuixiang/field-photos/) | 9 |
| [006 · 教学东楼](buildings/006-east-teaching/README.md) | [上传到 006-east-teaching](buildings/006-east-teaching/field-photos/) | 15 |
| [007 · 中国语言文学学院](buildings/007-chinese/README.md) | [上传到 007-chinese](buildings/007-chinese/field-photos/) | 22 |
| [008 · 知心楼](buildings/008-zhixin/README.md) | [上传到 008-zhixin](buildings/008-zhixin/field-photos/) | 13 |
| [009 · 第九寄宿舍（公共管理学院）](buildings/009-dormitory-nine/README.md) | [上传到 009-dormitory-nine](buildings/009-dormitory-nine/field-photos/) | 16 |
| [010 · 马克思主义学院](buildings/010-marxism/README.md) | [上传到 010-marxism](buildings/010-marxism/field-photos/) | 22 |

## 开发进度

编号点进返修记录。已核数来自[实拍复核日志](buildings/PHOTO_LOG.md)，待判读照片用 `npm run photos:remote` 检查。楼栋总评与单个构件的可信度分别管理。

| 编号 | 资料 | 开发状态 | 建模进度 | 美术检查 | 待核与优化 | 场景 |
| --- | --- | --- | --- | --- | --- | --- |
| [001](buildings/001-auditorium/STATUS.md) | B | 单栋可交互 | 外观精模与轻量版，东端近似 | 多视角校核，横竖昼暮插画通过构图检查 | 东端开口、双侧窗列、檐口衔接 | 单栋与联览均支持插画、三维 |
| [002](buildings/002-old-library/STATUS.md) | B | 单栋可交互 | 外观与轻量版，侧翼窗列暂估 | 五视角已修穿檐，昼暮横竖构图已核 | 翼楼外墙、西侧低窗、连接体 | 单栋与联览均支持插画、三维 |
| [003](buildings/003-science-hall/STATUS.md) | C | 候选建档 | 未建模 | 未评 | 校核楼名与轮廓，补两翼转角和背面 | 未放置 |
| [004](buildings/004-yuelu-academy/STATUS.md) | C | 院落群索引 | 未分栋 | 未评 | 区分院落与各屋脊，核对门前高差 | 已识别范围，不以院界代替建筑 |
| [005](buildings/005-chuixiang/STATUS.md) | A | 单栋可交互 | 六角亭、双孔桥和荷池，含轻量版 | 已校正台基与桥侧机位，昼暮横竖已核 | 桥轴绝对方位、檐底和石凳数量 | 独立插画与三维，有锚点，朝向待核 |
| [006](buildings/006-east-teaching/STATUS.md) | B | 实拍已核 | 未建模 | 待建模 | 高处屋面、门廊数量和核对长边对应关系 | 有锚点，朝向待核 |
| [007](buildings/007-chinese/STATUS.md) | B | 单栋可交互 | 四柱门廊、三拱窗、两端凸翼与前后院，含轻量版 | 已修主坡穿翼，复核门廊题字及昼暮横竖画面 | 翼部进深、背墙门棚、屋脊及球场净空 | 单栋可用，已登记示意位置及朝向 |
| [008](buildings/008-zhixin/STATUS.md) | B | 实拍已核 | 未建模 | 待建模 | 主入口、全楼屋顶和端墙所属 | 有示意锚点，朝向待核 |
| [009](buildings/009-dormitory-nine/STATUS.md) | B | 单栋可交互 | 两层灰砖长墙、双天井、双狮门厅、弧台和端门 | 已查七机位和昼暮横竖构图，修复墙角重面 | 内院墙窗、屋面交接及端部进深 | 已登记位置和朝向，独立插画与三维 |
| [010](buildings/010-marxism/STATUS.md) | B | 单栋可交互 | 红砖三层、四柱券廊、双歇山翼端、两处内凹与后楼带窗 | 已查七机位与昼暮横竖构图，修正两翼檐下穿插 | 后楼顶、谷线及悬挑净深 | 已登记位置和朝向，独立插画与三维 |

- **A**　多方向证据充分，可细化主次构件。
- **B**　主体可确认，先做有依据的部分。遮挡、背面与尺寸分别标注。
- **C**　资料稀少，先存档或只放已确认的轮廓。避免猜建。

编号永久保留。由各目录的 `asset.json` 与实拍日志生成，更新请运行 `npm run registry`。
