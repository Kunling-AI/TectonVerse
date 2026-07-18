# TectonVerse

**TectonVerse** 是一个面向地球科学研究的智能绘图 Python 库。项目尝试将高水平地学论文图件中的科学配色语义、视觉层级、无障碍要求和出版规范，转化为可复用、可检查、可追溯的绘图规则。

当前版本为 **0.1.0 MVP**。它采用 NumPy 与 Matplotlib 实现五类地学绘图模板，并依据变量元数据提供规则驱动的配色推荐、质量检查和论文级导出。

> 当前的“智能”指由科学变量属性和设计规则数据库驱动的自动推荐，不是深度学习或大语言模型。

![TectonVerse gallery](gallery_overview.png)

## 项目目标

传统地学绘图往往需要研究者在多个工具之间切换，并手工处理色带、色标、面板布局、标注和导出。TectonVerse 希望建立一条可复现的工作流：

```text
科学数据
  → 变量元数据
  → 配色与模板规则
  → 地学可视化
  → 自动质量检查
  → 论文级图件与可追溯记录
```

项目第一阶段从 20 张已核对的 Nature 地学主图中归纳五类图件，并选取 10 张典型图作为初始结构模板。数据库中的十六进制颜色是基于原图目视归类得到的设计近似值，不代表论文作者矢量文件中的精确色号。

## 当前功能

### 五类地学绘图模板

| 类别 | 主要函数 | 适用场景 |
|---|---|---|
| 地图与空间分布 | `regional_geology_map()`、`global_distribution_map()` | 区域地质、台站、火山、全球样点和空间统计 |
| 剖面与二维机制 | `multi_profile_section()`、`mechanism_section()` | 速度—深度剖面、Moho/LAB、地质过程示意 |
| 定量统计与实验 | `geo_scatter_stats()`、`uncertainty_plot()` | 散点、分布、误差棒、观测—模型对比 |
| 数值模拟与演化 | `simulation_grid()`、`evolution_evidence_grid()` | 多物理场、多时间步和阶段证据链 |
| 三维综合可视化 | `conceptual_3d()`、`volume_fusion_view()` | 地质概念块体、地震点云和岩浆储库 |

### 规则驱动的科学配色

- 分类变量采用离散色板，并建议使用形状、线型或轮廓作为冗余编码。
- 温度等连续热变量优先采用 `inferno`。
- 深度、年龄和时间优先采用感知均匀的顺序色带。
- 浓度、厚度和熔体比例采用适合非负连续量的顺序色带。
- 速度异常、残差和形变采用中心明确的分歧色带。
- 默认禁止 `jet`、`rainbow`、`gist_rainbow` 和 `nipy_spectral`。
- 同一科学变量跨面板应共享方向、量程和归一化方式。

### 质量检查与导出

- 检查禁用色带、异常中心值、最小字号和多面板字母。
- 提示透明度语义和关键不确定性缺失风险。
- 支持 PDF、SVG 和高分辨率 PNG 导出。
- 生成 `provenance.json`，记录绘图模板、变量元数据、参数、软件版本和检查结果。

完整设计数据库定义了科学变量配色、模板路由和 CNS 质量指标；0.1.0 仅自动实现其中的核心子集，其余规则将在后续版本逐步程序化。

## 环境要求

- Python 3.10 或更高版本
- NumPy 1.24 或更高版本
- Matplotlib 3.7 或更高版本

TectonVerse 0.1.0 不要求预先安装 GMT 或 PyGMT。

## 安装

### 从 GitHub Release 安装 wheel

下载 `tectonverse-0.1.0-py3-none-any.whl` 后执行：

```bash
python -m pip install tectonverse-0.1.0-py3-none-any.whl
```

建议始终使用 `python -m pip`，以确保安装到当前项目实际使用的 Python 解释器。

### 从源代码安装

```bash
git clone <repository-url>
cd TectonVerse
python -m pip install -e .
```

如需读取 Excel：

```bash
python -m pip install -e ".[excel]"
```

## 安装验证

```bash
python -c "import tectonverse; print(tectonverse.__version__)"
```

预期输出：

```text
0.1.0
```

## 快速开始

下面的示例绘制一个正负速度异常场。用户只需要说明变量名称、属性和单位，不需要手工指定具体色带。

```python
import numpy as np
import matplotlib.pyplot as plt

from tectonverse import VariableSpec, smart_plot

x = np.linspace(-4, 4, 160)
y = np.linspace(-3, 3, 120)
xx, yy = np.meshgrid(x, y)

velocity_anomaly = (
    2.5
    * np.sin(xx)
    * np.cos(yy)
    * np.exp(-0.08 * (xx**2 + yy**2))
)

fig, axes, recipe = smart_plot(
    velocity_anomaly,
    variable=VariableSpec(
        name="Velocity anomaly",
        kind="signed",
        units="%",
        center=0,
    ),
    x=x,
    y=y,
    title="Shear-wave velocity anomaly",
)

plt.show()
```

## 区域地图示例

```python
import numpy as np
import matplotlib.pyplot as plt

from tectonverse import VariableSpec, regional_geology_map

rng = np.random.default_rng(42)
lon = np.linspace(32, 44, 180)
lat = np.linspace(-6, 8, 150)
xx, yy = np.meshgrid(lon, lat)

topography = 800 * np.sin(xx / 2.8) * np.cos(yy / 3.2)

points = {
    "Volcanoes": (
        rng.uniform(34, 42, 15),
        rng.uniform(-3, 6, 15),
    ),
    "Stations": (
        rng.uniform(33, 43, 22),
        rng.uniform(-5, 7, 22),
    ),
}

fig, ax, recipe = regional_geology_map(
    lon,
    lat,
    topography,
    points=points,
    variable=VariableSpec(
        name="Topography",
        kind="sequential",
        units="m",
    ),
    scale_length=2,
)

print(recipe.parameters["projection_recommendation"])
plt.show()
```

当前地图模块在经纬度坐标上绘图并提供投影建议，尚未调用 PyGMT 或 Cartopy 执行真实地图投影。

## 论文级导出

```python
from tectonverse import audit_figure, export_publication

report = audit_figure(fig, recipe=recipe)
print(report.passed, report.score)

files, report = export_publication(
    fig,
    "results/velocity_anomaly",
    formats=("pdf", "svg", "png"),
    dpi=300,
    recipe=recipe,
)

print(files)
```

输出文件示例：

```text
velocity_anomaly.pdf
velocity_anomaly.svg
velocity_anomaly.png
velocity_anomaly.provenance.json
```

## 生成内置示例

安装完成后执行：

```bash
tectonverse-demo --output tectonverse_examples
```

或在源代码目录中执行：

```bash
python examples/generate_gallery.py --output tectonverse_examples
```

## 主要公共 API

| API | 说明 |
|---|---|
| `VariableSpec` | 描述变量名称、属性、单位、中心值、量程和色带 |
| `smart_plot()` | 根据变量元数据绘制二维场或一维序列 |
| `recommend_style()` | 推荐色带、归一化方法和冗余编码 |
| `choose_projection()` | 根据研究区范围推荐地图投影 |
| `regional_geology_map()` | 区域背景场与专题点位图 |
| `global_distribution_map()` | 全球点位与经验 CDF 组合图 |
| `multi_profile_section()` | 多区域深度剖面 |
| `mechanism_section()` | 二维地质机制剖面 |
| `geo_scatter_stats()` | 分类散点与分布统计 |
| `uncertainty_plot()` | 误差棒、模型族与约束窗 |
| `simulation_grid()` | 多物理场时间矩阵 |
| `evolution_evidence_grid()` | 多阶段证据链 |
| `conceptual_3d()` | 三维地质概念曲面 |
| `volume_fusion_view()` | 三维点云和储库融合预览 |
| `audit_figure()` | 执行自动质量检查 |
| `export_publication()` | 导出图件和可追溯记录 |
| `read_table()` | 读取 CSV、TSV、JSON、NPY、NPZ 和可选 Excel |

## 数据输入

`read_table()` 原生支持：

- CSV
- TSV
- JSON
- NPY
- NPZ

安装 Excel 扩展后支持 XLSX/XLS：

```python
from tectonverse import read_table

data = read_table("measurements.xlsx", sheet_name="Sheet1")
```

核心绘图函数直接接受 NumPy 数组，无需强制转换为 DataFrame。

## 项目结构

```text
TectonVerse/
├── README.md
├── LICENSE
├── pyproject.toml
├── src/
│   └── tectonverse/
│       ├── data/
│       │   └── design_database.json
│       ├── palettes.py
│       ├── maps.py
│       ├── sections.py
│       ├── stats.py
│       ├── simulation.py
│       ├── threed.py
│       ├── qa.py
│       └── export.py
├── examples/
├── tests/
└── docs/
```

## 测试

```bash
python -m unittest discover -s tests -v
```

当前测试覆盖：

- 正负变量的中心归一化
- 禁用色带拦截
- 分类色板数量
- 投影推荐
- 内置设计数据库完整性
- 智能二维场绘制
- 导出和 provenance 文件生成

## 当前限制

- 尚未接入自然语言绘图或大语言模型。
- 尚未通过 PyGMT/Cartopy 执行真实地图投影。
- 尚未自动下载地形、海岸线和板块边界。
- 尚未提供 NetCDF、xarray、GeoTIFF 和 Zarr 专用接口。
- 三维模块基于 Matplotlib，适合概念图和中小规模点云，不是 PyVista/VTK 级体渲染器。
- 完整 CNS 检查表尚未全部自动化。
- 色板推荐需要用户至少提供变量名称、属性和单位；程序不能仅凭数值数组可靠判断其科学含义。

## 路线图

### 0.2

- PyGMT/Cartopy 可选地图后端
- xarray、NetCDF 和 GeoTIFF 数据接口
- CIE Lab、ΔE 和明度单调性评价
- 红绿色觉缺陷模拟和灰度评分
- 更完整的标签碰撞与版式检查
- 地层柱、三元图、回归图和地震层析剖面

### 后续版本

- PyVista/VTK 三维体渲染
- 可验证的自然语言绘图 recipe
- 更多 Nature、Science、Cell 和地学专业期刊样本
- 可配置的期刊尺寸、字体和导出规范

## 设计数据库与可复现性

内置的 `design_database.json` 保存五类图件、10 个典型模板和科学变量配色规则。每个模板记录：

- 模板角色与适用场景
- 推荐函数
- 设计近似色卡
- 推荐色板
- 非颜色冗余方式
- 禁止项

论文来源应通过 DOI 和官方链接追溯。项目不声明设计近似色值是论文作者原始矢量文件中的精确颜色。

## 参与开发

建议通过独立分支和 Pull Request 提交修改：

```bash
git switch -c feature/your-feature
python -m unittest discover -s tests -v
git add .
git commit -m "feat: describe your change"
git push -u origin feature/your-feature
```

提交新模板时，请同时提供测试、示例和变量—视觉编码说明。

## License

本项目采用 [MIT License](LICENSE)。

## 版本状态

```text
Package: tectonverse
Version: 0.1.0
Status: MVP / research prototype
```
