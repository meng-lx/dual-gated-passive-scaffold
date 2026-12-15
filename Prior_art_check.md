# 先例检索与 novelty 定位

检索日期：2026-12-15  
范围：预印本/论文/会议摘要的公开网页与出版商页面；不是系统综述，也没有使用 Scopus、Web of Science 或专利数据库做全量检索。专利部分只做了旁支抽查。

## 一句话结论

**没有检索到与本文完全相同的“单型可扩散三臂 key 模块 + 非对称三槽底座 + 全局释放/局部阈值场双门 + reduced design-space/yield/cost model”工作。**  
但“用形状互补控制 DNA origami 取向”“电场操控 DNA origami”“用高维多面体研究自组装产率设计空间”都已有很强先例。因此论文的 novelty 不能写成“首次用几何/电场控制 DNA 组装”，只能写成：

> 把 keyed three-arm 模块、非对称 base、双门序列、布朗捕获、阈值场、良率和成本放进同一个可证伪的 reduced design-space model，并给出 negative results。

论文中已经按这个口径补了 prior-art 段落和参考文献 [11]–[19]。

## 最接近的先例

| 方向 | 代表工作 | 已经证明什么 | 与本文的关键差异 |
|---|---|---|---|
| DNA origami placement (DOP) | Zhou et al., *JACS Au* 2026, 6, 3414–3421, DOI: 10.1021/jacsau.6c00423 | 用 shape complementarity 让 origami 与光刻图案的 overlap 最大；~95% 单 origami 占据；orientation-matching yield 从 33.1±7.8% 提高到 77.1±4.8% | 底座是固定 patterned patch，模块不是可扩散的三臂 keyed module；没有第二道阈值场 gate。**这是最接近的实验先例。** |
| DOP 综述 | Shnitko et al., *Small Methods* 2026, 10, e01709, DOI: 10.1002/smtd.202501709 | 系统总结光刻图案上的 DNA 自组装/放置、表面化学与器件集成 | 综述，不是具体双门架构；说明 DOP 已是成熟方向，不能再把“形状匹配取向”本身当新发现。 |
| 形状互补/锁钥 | Gerling et al., *Science* 2015, 347, 1446–1452, DOI: 10.1126/science.aaa5372 | blunt-end/base-stacking 的 shape-complementary、non-base-pairing 3D 组件，可做动态器件和组装 | 不是可移动三臂模块 + 三槽底座的双门序列；但“几何 key/lock”本身有先例。 |
| 几何特异性与结合角 | Saha et al., *Nature Communications* 2025, 16, 11392, DOI: 10.1038/s41467-025-66195-9 | 模块化编程 DNA origami 的相互作用和几何特异性，可组装复杂曲面/角度结构 | 没有阈值场 gate，也没有本文的 capture-time/yield/cost 设计空间。 |
| 三臂 DNA origami | Journot et al., *ACS Nano* 2019, 13, 9973–9979, DOI: 10.1021/acsnano.8b07734 | 三臂 clathrin-mimic DNA origami 网络，可改变膜形态 | 三臂形状本身不是新事实；不是 keyed docking / 双门。 |
| 电场驱动 DNA origami | Pumm et al., *Nature* 2022, 607, 492–498, DOI: 10.1038/s41586-022-04910-y | 外电场驱动 DNA origami 旋转；说明电场可控 | 是机械旋转，不是“全局释放 + 局部阈值场开连接”的组装 gate。 |
| 表面电势调控组装 | Omoboye et al., *RSC Applied Interfaces* 2025, 2, 1424–1434, DOI: 10.1039/D5LF00169B | 基底电势调控 DNA origami 吸附/扩散/晶格有序度 | 是表面电势对吸附/扩散的影响；没有双门和阈值图案化激活。 |
| 设计空间/产率 | Hübl et al., *Nature Physics* 2026, 22, 294–301, DOI: 10.1038/s41567-025-03120-3 | 用高维凸多面体描述 patchy DNA origami 粒子的平衡态自组装产率/共存 | 最接近的“设计空间”方法论文；但它是平衡态产率，不是扩散限制捕获 + 阈值场激活，也没有成本/良率 accounting。 |
| 可制造性/成本 | Praetorius et al., *Nature* 2017, 552, 84–87, DOI: 10.1038/nature24650；Michelson et al., *Science Advances* 2025, 11, eadt5620, DOI: 10.1126/sciadv.adt5620 | 规模化生产 DNA origami；芯片集成 3D DNA 超晶格 | 不是本文的 field-gated assembly；但说明 manufacturing/cost 不是边缘问题。 |
| 专利旁支 | US11254972B2 / CN109790199B 中的 plug-and-socket 结合位点 | 用 strand-based plug/socket 做协同自组装 | 这里的 socket 是链互补/协同结合，不是本文的几何三槽；也没有双门阈值场。只能作为旁支，不是直接阻挡。 |

## 检索到的会议摘要

这些是会议摘要，不是同行评审论文，只能作为“方向存在”的证据，不能当作已发表实验结论：

- Shao & Arya, *Precise placement of DNA origami on patterned surfaces*, APS Global Physics Summit 2026: 用 overlap energy landscape 消除取向简并，并做多物种放置。  
  https://meetings-archive.aps.org/smt/2026/mar-l70/14/
- Sensale, *A Reprogrammable System of DNA Origami Tiles Actuated with Electric Fields*, APS Global Physics Summit 2025: 电场驱动 DNA origami tile 的可重构器件。  
  https://meetings-archive.aps.org/smt/2025/mar-m00/11/

## 这批先例对论文的具体影响

1. **不能把“用形状互补取向”当作本文发现。** DOP 已经做到高占据率和高取向匹配；本文的“key arm + key socket”是几何 key，不是新的物理机制。
2. **不能把“电场操控 DNA origami”当作本文发现。** 电场驱动旋转、DEP 操控和表面电势调控都已有先例；本文只把电场作为第二道局部 gate，并把它放进阈值/相位误差模型。
3. **DOP 是最应该被审稿人问到的先例。** 论文现在的 intro 已经明确：DOP 是固定 pattern，本文是可移动 keyed module + 第二道 field gate；且本文没有实验，不声称首个实验实现。
4. **Hübl 的设计空间论文是最容易打击“design-space novelty”的先例。** 它的对象是平衡态多组分产率；本文是非平衡的扩散捕获 + 阈值激活 + 成本/良率，模型层级不同。论文需要保留这句区分。
5. **建议的 novelty 句式：**
   > To our knowledge, this is the first reduced design-space analysis that couples a mobile, single-type, geometrically keyed three-arm module, an asymmetric three-socket base, a two-gate global-release/thresholded-field sequence, and capture/yield/cost scaling. We do not claim the first shape-based orientation, the first electric-field actuation, or the first design-space treatment of self-assembly.

## 仍然存在的风险

- 这不是系统检索。Google Scholar、Scopus、Web of Science 未做完整检索；非英文文献、学位论文和专利全量未查。
- DOP 领域更新很快，2026–2027 年可能出现更接近的“patterned placement + 场触发”工作。
- 我们的“socket”术语与专利/文献中的 strand-based plug-and-socket 冲突，容易被误解。论文已经把它定义为几何 socket；如果审稿人追问，需要强调不是链互补 socket。
- 如果目标是“首个”priority claim，建议在正式投期刊前做一次专业查新；如果目标只是预印本公开，当前引用和定位已经足够诚实。

## 已做的论文修改

- Intro 新增两段 prior-art 定位，明确 DOP、shape complementarity、geometric specificity、field actuation、polyhedral design space。
- 新增参考文献 [11]–[19]。
- 保持原有结论：不声称 field-controlled DNA assembly 本身是新的；novelty 是耦合设计空间和 negative results。
