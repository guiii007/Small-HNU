# 位置依据

© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，数据采用 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)。仅用于识别与尺度核查。模型为独立绘制的示意外观，非导航、施工或文保测绘成果。

1. G40-3 是湖南大学学校地图页的**南校区总平面——功能分区图**，590×835。能看出西侧人文片区与校园主体的关系，不能读出建筑尺寸。图中未辨出可靠比例尺、坐标基准或测绘年份，文件元数据中的 2010 年不是更新承诺。无明确开放许可，不重发。
2. G49 为 [OSM 0.6 地图接口](https://api.openstreetmap.org/api/0.6/map?bbox=112.936,28.180,112.943,28.185) 于 2026-12-13 返回的 XML。经纬度按 WGS84 读取，无固定图幅比例。用 [大礼堂 v2](https://www.openstreetmap.org/way/337142416/history/2)（2026-07-24）外包框中点作**粗略**锚点，约东经 112.93706°、北纬 28.18360°。在 28.18°N 附近，小范围经纬度差分别乘以约 98,180 与 110,830 米/度，投影到局部东、北平面。按长边方向旋正约 2° 后，端墙段间距约 49 m，中段宽约 26 m，两端宽约 31 m，计两端突出部分总长约 55 m。线条可能含出檐、台地，以上只给量级。更新日期为 way 的版本时间，不保证全部节点同日测量。
3. [特藏分馆](https://www.openstreetmap.org/way/272516790)外包框中心约在其东侧 55 m，[东方红广场](https://www.openstreetmap.org/way/266616554)约在东南方向，书院东门在西侧。S01-6 的下方是特藏，因此图下约为东，不能当作北向上看。西端有独立门廊与中心短檐，和 W41/46 对得上。S02-3 能看到东端与特藏间隔的硬地。[南侧道路](https://www.openstreetmap.org/way/337142445)约在中心以南 44 m，地图对门前细路和停车区不完整。展示范围内的支路、树池和台阶均为构图推断。
4. [Copernicus DEM](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM) 的 GLO-30、GLO-90 是地表模型，含建筑、植被。资料页列主测 2011–2015，多次发布至 2024_1，DGED/DTED 水平基准 WGS84-G1150，垂直 EGM2008，全球产品有免费许可，使用前需核对具体版本和署名。约 30 m 格网与本栋宽度相近，未用作屋高或台阶高程。

不混用 GCJ-02、BD-09 和 WGS84。未获控制点前不要将上述读数伪装成精准坐标。以后做多栋拼接需统一局部原点、基准和正北方向，单独维护带版本和许可的地理层。
