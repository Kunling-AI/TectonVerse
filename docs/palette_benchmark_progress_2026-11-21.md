# TectonVerse 配色评估进度（2026-11-21）

## 目标与实施

本轮把已有 CPT 色表接入后的结果扩展到四个固定场景，以原配色库和扩展配色库在同一数据、同一科学分析、同一数值到颜色映射和同一绘图配置下的图件做对照。同时在 Streamlit 页面记录人工清晰度评分、偏好和理由，为后续调整推荐规则积累证据。评分目前**不会自动训练模型或改变权重**。

## 已完成

1. `scripts/run_palette_benchmark.py` 从 `sample_data/sample.nc` 生成可重复使用的 `benchmark_absolute_temperature.nc`、`benchmark_velocity.nc` 和 `benchmark_signed_anomaly.nc`，并生成 `benchmark_topography.nc`。高程场是专门测试正负值配色的**合成场**，并非实测地形或海底地形。
2. 脚本分别使用原始 35 色表 Registry 和已扩展的 Registry，生成每场景各三张候选图。输出在 `outputs/palette_benchmark/`，总表是 `benchmark_summary.json`。
3. 发现并修复连续数据可能选到分类色表的问题；跨零连续场只能进入发散色表候选池。
4. Streamlit 的“Demo scenario”可直接选择三个基准 NetCDF，自动带入对应变量、深度、科学重点和提示语。上传文件仍优先于内置演示数据。
5. 页面新增“固定场景配色评估与人工反馈”：并排看原库和扩展库的首选图，分别打 1–5 分，选择偏好并说明理由。记录保存在 `outputs/palette_benchmark/human_feedback.json`；已有实际绘图候选评分继续独立保存在各次输出目录。
6. 修正详细 CPT 在色条上产生过密刻度和分隔线的问题。地图仍使用完整色表，色条用整齐的数值刻度显示；原始分析值、候选排序和数值范围不变。
7. 修正正负场中“以零为中心”与实际色阶映射不一致的问题：保留科学参考值 0，并使 0 精确对应发散色表的中点；旧库和扩展库仍共享同一映射。
8. 新增 100 km 地震波速度场（单位 km/s）作为非温度连续场。Streamlit 中可选，完整后端工作流和旧/新 Registry 对照均已跑通。速度色条按数值跨度自动显示小数刻度，避免 7.4、7.6、7.8 全被四舍五入成相同整数。
9. 新增 `palette_decision_trace.py`，从现有 manifest 和质量报告提取推荐证据，不改变排序算法。Streamlit 在实际绘图结果和四组固定场景中展示：数据类型与跨零判断、暂不绘图与类型不匹配的色表数量、质量/多样性筛选实例、三名候选的入选理由、质量分与局限。各阶段统计来自不同范围，页面明确提示不可相加。

## 当前基准结果

| 场景 | 原库前三 | 扩展库前三 | 首选是否变化 |
| --- | --- | --- | --- |
| 100 km 绝对温度 | `cns_c03_anchors`, `viridis`, `batlow` | `cptcity_cmocean_thermal`, `cptcity_cmocean_solar`, `cptcity_fc_navia` | 是 |
| 100 km 地震波速度 | `viridis`, `batlow`, `cns_c03_anchors` | `viridis`, `cptcity_cmocean_solar`, `batlow` | 否 |
| 100 km 正负温度异常 | `vik`, `cork`, `cns_c04_anchors` | `vik`, `cork`, `cns_c04_anchors` | 否 |
| 合成地形型高程 | `vik`, `cork`, `cns_c04_anchors` | `vik`, `cork`, `cns_c04_anchors` | 否 |

四组对照的 `shared_range` 与 `rendering_quality` 均完全一致，基准脚本会自动检查。温度场首选变化表明新色表已进入自动推荐；速度场仍首选 `viridis`，但扩展库的通用顺序色表进入比较；另两个正负值场景保持原候选。**这些结果不等于扩展色表在审美上已被证明更好**，需要人工评分和更多真实数据检验。

## 复现与演示

在已有 `tectonverse-pygmt` 环境中从项目根目录执行：

```bash
conda activate tectonverse-pygmt
python scripts/run_palette_benchmark.py
streamlit run app.py
```

打开 Streamlit 后，先在 Step 1 的 “Demo scenario” 中选择场景。展开页面下方“固定场景配色评估与人工反馈”可直接查看预生成对照图并评分；输入自然语言并点击 “Analyze & Generate Figures” 可运行完整 AI 绘图流程。完整流程仍需有效的 `OPENAI_API_KEY`；固定基准图和评价界面无需重新调用 Planner。

## 检验

- 61 项测试通过；其中新增了四种基准数据、速度推荐依据与 manifest 一致性、正负异常发散色表约束、零值中点校验、人工评价汇总与校验、详细 CPT 的色条标签数量测试。
- Streamlit 页面自动化启动及速度 Demo scenario 切换没有异常；页面中四组对照及推荐依据可加载。
- 速度、正负温度异常和合成高程 NetCDF 已经通过完整工作流，在离线解释回退模式下生成三张图。
- 温度与速度图已人工查看；完整色表与对应精度的色条刻度显示正常。

## 后续可汇报的验证任务

邀请地学领域评审者在三种场景下分别给旧/新图评分，记录他们对异常可辨识性、色觉友好性、连续性和论文适用性的理由。积累足够评价后，再按数据类型校准推荐权重；避免仅凭色表名称或少量演示图宣布“最佳配色”。
