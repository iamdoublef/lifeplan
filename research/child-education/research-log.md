# research-log.md — child-education 研究过程日志

> 项目：敏感型儿童（HSC）教育方法研究
> 启动日期：2026-03-08
> 状态：研究完成，进入实践阶段

---

## 2026-03-08 全流程一日完成

### 研究路径

```
初始化 → 方法论调研 → 数据采集(v1) → 分析报告(v1)
  → 孩子画像采集 → 画像分析 → 数据升级(v2) → 场景手册+避坑清单
  → 综合手册 + 个性化行动计划 → 审计 → 第一周行动方案
```

### 阶段 0：初始化
- 建立 d0-research-brief.md，明确 7 项研究需求
- 约束：中文输出、中国大陆家庭背景、实操优先、科学来源

### 阶段 1：方法论调研
- 调研 6 个核心框架：Aron HSC、Thomas & Chess、Gottman、正面管教、SDT、Vygotsky ZPD
- 确定三层架构组合策略：认知底座 → 互动模式 → 操作工具
- 产出：methodology/framework-research.md

### 阶段 2：数据采集（v1）
- 第一轮采集 3 个维度：场景策略（d1）、避坑清单（d2）、长期视角（d3）
- 产出：d1-scenario-strategies.md, d2-pitfall-checklist.md, d3-long-term-perspective.md

### 阶段 3：分析报告（v1）
- 输出第一版综合分析报告：问题诊断 + 三层策略 + 操作工具 + 评估指标 + 速查卡
- 产出：analysis/hsc-education-report.md

### 关键转折：引入孩子具体画像
- 设计 d0-child-profile.md 问卷，用户（父亲）填写
- 核心发现：**情绪-认知驱动型 HSC**（非感官驱动型）
  - 困难场景 6/6 全选 → 系统性启动困难
  - 情绪 5/6 → HSC 确认
  - 感官 1/6 → 感官敏感偏低是保护因素
- 这一步让后续所有产出从"通用建议"升级为"个性化方案"
- 产出：d1-child-profile-analysis.md

### 阶段 2 升级：基于画像的数据重写
- D1-HSC科学基础重写：加入 DOES 画像个性化映射、神经科学解释、HSC/ADHD/ASD 区分
- D2-教育策略重写：五大沟通技术 + SDT 三需求 + 习惯建立 + 学业辅导 + 学校适应
- D3-场景手册新建：6 个高频场景，每个含 HSC 视角 + 错误做法 + 推荐做法 + 对话示范
- D4-避坑与长期视角新建：10 项避坑清单 + 差异易感性模型 + 发展展望
- 产出：d1-hsc-science.md, d2-education-strategies.md, d3-scenario-playbook.md, d4-pitfalls-and-longterm.md

### 阶段 3 升级：个性化实操方案
- 综合手册（6章完整家长手册）：analysis/comprehensive-report.md
- 个性化行动计划（三阶段渐进）：data/d2-action-plan.md（原 d2-education-strategy.md）
- 最终实操报告（针对父亲的定制指南）：analysis/final-report.md

### 阶段 4：审计
- 审计结果：**PASS**（0 ERROR, 4 WARN）
- 需求覆盖率：5/5 = 100%
- 数据一致性：通过
- 产出：analysis/audit-report.md

### 阶段 4.5：第一周行动计划
- 7 天逐日方案，可立即启动
- 核心：停止提高音量 → 预告制 → Special Time → 流程表
- 产出：analysis/week1-action-plan.md

---

## 经验与教训

### 有效的做法
1. **画像驱动**：引入 d0-child-profile.md 问卷后，所有产出从通用变为个性化，价值倍增
2. **迭代升级**：v1→v2 的重写策略比一次到位更务实，v1 帮助理清框架，v2 融入画像细节
3. **三层架构**（认知→互动→操作）：让理论和实操之间有清晰的桥梁

### 待改进
1. **v1 数据文件冗余**：d1-scenario-strategies.md 与 d3-scenario-playbook.md 内容高度重叠，应在升级时及时归档 v1（已于 2026-03-08 清理，v1 移入 _inbox）
2. **命名不够清晰**：d2 出现两个文件（strategies vs strategy），已重命名为 d2-action-plan.md
3. **全程未 commit**：所有指针均为 `file:` 而非 `git:`，稳定性差（待本次 commit 后修复）

---

## 文件清单（当前）

| 层级 | 文件 | 说明 |
|------|------|------|
| 方法论 | methodology/framework-research.md | 6 框架三层架构 |
| 数据 | data/d0-research-brief.md | 研究需求画像 |
| 数据 | data/d0-child-profile.md | 孩子特征问卷（已填写）|
| 数据 | data/d1-hsc-science.md | HSC 科学基础（v2）|
| 数据 | data/d1-child-profile-analysis.md | 个性化画像分析 |
| 数据 | data/d2-education-strategies.md | 教育策略库（理论+方法）|
| 数据 | data/d2-action-plan.md | 三阶段行动计划（个性化）|
| 数据 | data/d2-pitfall-checklist.md | 避坑清单 |
| 数据 | data/d3-scenario-playbook.md | 6 场景应对手册（v2）|
| 数据 | data/d3-long-term-perspective.md | 长期视角 |
| 数据 | data/d4-pitfalls-and-longterm.md | 避坑+长期视角综合版 |
| 分析 | analysis/hsc-education-report.md | 综合分析报告（v1）|
| 分析 | analysis/comprehensive-report.md | 家长手册（v2）|
| 分析 | analysis/final-report.md | 个性化实操报告 |
| 分析 | analysis/audit-report.md | 审计报告 |
| 分析 | analysis/week1-action-plan.md | 第一周行动方案 |
| 归档 | data/_inbox/d1-scenario-strategies-v1.md | v1 场景策略（已被 d3 取代）|
| 归档 | data/_inbox/d2-pitfall-checklist-v1.md | v1 避坑清单（已被 d4 覆盖）|
| 归档 | data/_inbox/d3-long-term-perspective-v1.md | v1 长期视角（已被 d4 覆盖）|
| 数据 | data/d0-family-survey.md | 家庭系统调研原始数据 |
| 数据 | data/d5-professional-assessment-guide.md | 专业评估决策指南+Aron量表 |
| 数据 | data/d6-father-emotion-toolkit.md | 父亲情绪管理工具箱 |
| 数据 | data/d7-family-assessment.md | 家庭系统评估问卷（40题）|
| 数据 | data/d8-teacher-communication.md | 老师沟通模板（3套）|
| 数据 | data/d9-development-milestones.md | HSC发展里程碑参照表 |
| 数据 | data/d10-family-system-protocol.md | 全家统一行动协议 |
| 数据 | data/d11-mom-guide.md | 妈妈版简化指南 |
| 数据 | data/d12-grandma-card.md | 奶奶极简说明卡（可打印）|
| 分析 | README-reading-guide.md | 爸爸分层阅读指南 |

---

## 2026-03-08 后续阶段记录

### 专家审查第1轮
- 审查发现 7 个改进项，补充 D5-D9 和 D1 SPS 理论局限性章节
- 重写 week1-action-plan 为渐进 4 周模型

### 专家审查第2轮 + 家庭系统发现
- 发现缺失家庭系统视角（12项 gap）
- 采集全家数据：妈妈(40岁)、奶奶(60岁)、弟弟(1岁)同住，3大人催促>30次/天
- 创建 D10(全家协议)、D11(妈妈指南)、D12(奶奶卡)、week1 全家版重写
- 两轮时间表修正（7:10起床、托管老师温和、周末课外班时间）

### 专家审查第3轮（10项修复）
- 修复信息架构（报告未引用D10/D11/D12）、D10时间/编号/托管状态、D11弟弟场景、英语移托管风险评估
- 归档 d2-pitfall-checklist 和 d3-long-term-perspective 至 _inbox
- 创建 README-reading-guide.md 爸爸阅读指南

### 最终合规检查 + 第4轮临床审计（14项修复）
- 合规：4 WARN（时间残留、research-log过时、audit过时、通用报告时间参考）
- 临床审计10项：安全追踪(摔东西)、分离焦虑评估、奶奶预期降低、妈妈陪伴增加、英语暂停建议、修复仪式、维护计划、外向型HSC特异场景、夫妻认知一致性、微小成功信号

### 经验与教训（补充）
- **PowerShell 编码陷阱**：用 PowerShell 批量替换中文文件内容会导致 UTF-8 编码损坏（出现 U+FFFD），必须用 Python 脚本处理
- **家庭系统视角不可缺**：早期只聚焦父子互动，遗漏了 3 大人催促叠加效应。家庭系统诊断应在研究启动时就纳入
- **迭代 > 一步到位**：4 轮审查逐步深化，每轮都发现上一轮不可能发现的问题（如"小伙伴走了就崩溃"只有在采集实际数据后才暴露）
