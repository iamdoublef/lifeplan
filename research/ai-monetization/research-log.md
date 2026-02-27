# 研究过程日志 — AI变现路径研究

> 项目：ai-monetization
> 研究周期：2026-02-26 ~ 2026-02-27

---

## 研究时间线

| 阶段 | 完成日期 | 内容 |
|------|---------|------|
| 阶段0: 初始化 | 2026-02-26 | 建立 research/ai-monetization/ 目录结构 + INDEX.md |
| 阶段0.5: 需求画像 | 2026-02-26 | 采集委托方背景（Java/Python全栈，在职，10-15h/周），用户确认不排斥任何方向 |
| 阶段1: 方法论 | 2026-02-26 | methodology-researcher 调研6个分析框架，确定6维度加权评分体系 |
| 阶段2: 数据采集 | 2026-02-26 | V1情报采集（9类31案例）+ 评分矩阵 + 中国市场补采 |
| 阶段3: 分析产出 | 2026-02-26 | 横向对比分析报告，Top 3推荐 + 行动计划 |
| 阶段4: 审计 | 2026-02-27 | research-auditor 审计，B级，3 ERROR + 9 WARNING |
| 阶段5: 归档+修复 | 2026-02-27 | 修复3个ERROR，写research-log，更新INDEX.md |

---

## 使用的方法论和工具

### 方法论
- 6阶段研究流程（需求画像 -> 方法论 -> 数据采集 -> 分析 -> 审计 -> 归档）
- 6维度加权评分体系：启动速度(D1)、技术匹配(D2)、收入天花板(D3)、时间弹性(D4)、市场验证(D5)、护城河(D6)
- 权重分配：D1*5 + D2*4 + D3*4 + D4*3 + D5*2 + D6*2 = 总分（满分100）

### 工具
- Claude Code + Playwright MCP（浏览器自动化采集 Gumroad/AppSumo/Google）
- Hacker News Algolia API（HN帖子搜索）
- WebFetch / WebSearch（补充数据）
- 多Agent并行（数据采集agent、评分agent、分析agent、审计agent）

### 数据源评价

| 数据源 | 评价 | 说明 |
|--------|------|------|
| Hacker News Algolia API | 好用 | 结构化API，数据丰富，社区讨论质量高 |
| Gumroad（Playwright） | 好用 | 产品数据完整（价格、评价数），但需浏览器自动化 |
| AppSumo（Playwright） | 好用 | AI产品集中，定价数据清晰 |
| WebSearch | 不稳定 | 搜索结果有时为空，需改用WebFetch补充 |
| Google Search（中国市场） | 一般 | 中文内容需要多次搜索，AI Overview摘要有用但需验证原始来源 |
| X/Twitter | 有限 | 需登录才能看完整内容，URL验证困难 |

---

## 关键决策点

1. **用户确认不排斥任何方向**（阶段0.5）：委托方明确表示对所有变现路径持开放态度，不预设偏好。这决定了我们采用全品类扫描而非聚焦特定领域。

2. **方法论选择**（阶段1）：从6个候选框架中提取维度，最终确定6维度加权体系。用户确认维度和权重后进入采集。

3. **中国市场补采**（阶段2）：V1情报以英文市场为主，用户要求补充中国市场数据。单独创建d2-china-market.md。

4. **评分矩阵独立文件**（阶段2）：将评分过程从分析报告中分离为d1-scoring-matrix.md，便于审计和复查。

---

## 遇到的问题和教训

### 问题1: V1缺方法论
- 现象：最初直接开始采集数据，没有先确定分析框架
- 教训：方法论先行是必要的。先确定维度和权重，再采集数据，避免采集后发现维度不匹配

### 问题2: URL验证困难
- 现象：审计阶段发现curl超时、WebFetch被安全策略阻断，无法批量验证URL
- 教训：数据采集时就应该验证URL可达性，而不是留到审计阶段。Playwright浏览器是更可靠的验证方式

### 问题3: B站视频URL格式可疑（E-02）
- 现象：av115814430672253 看起来av号过长（15位），审计标记为ERROR
- 实际验证结果：URL有效，但指向美食/生活类UP主（橙飞一下，224万粉），非技术类。内容与引用上下文不完全匹配
- 教训：URL格式异常不等于无效，但内容匹配度也需要验证

### 问题4: X/Twitter帖子内容与引用不完全对应（E-03）
- 现象：@ityouknows的推文被引用为"20-30万粉技术UP主单条广告可达10万元"的来源
- 实际验证结果：推文内容是推荐程序员小灰（70万粉技术大V）的转型故事，未直接提及广告单价数据
- 教训：引用来源时必须确保来源内容与引用的具体数据点直接对应

### 问题5: 单一HN帖子被过度引用（E-01）
- 现象：7个不同案例全部指向同一个HN帖子
- 实际验证结果：确认是"Ask HN: Those making $500/month on side projects in 2024"汇总帖，包含多个参与者自报数据
- 教训：汇总帖作为来源时必须注明性质，避免读者误以为每个案例有独立来源

### 问题6: 估算数据标注
- 现象：早期版本部分估算数据未标注
- 解决：审计后全面补标，最终约40处标注，覆盖收入、时间、汇率等不确定数据

---

## 产出清单

| 文件 | 用途 |
|------|------|
| data/d0-research-brief.md | 研究需求画像 |
| methodology/framework-research.md | 方法论调研（6个框架） |
| methodology/analysis-dimensions.md | 6维度加权评分体系 |
| data/hn-raw-2026-02-26.md | HN原始数据 |
| data/gumroad-raw-2026-02-26.md | Gumroad原始数据 |
| data/appsumo-raw-2026-02-26.md | AppSumo原始数据 |
| data/websearch-raw-2026-02-26.md | WebSearch补充数据 |
| data/d1-scoring-matrix.md | 11类别评分矩阵 |
| data/d2-china-market.md | 中国市场数据 |
| reports/2026-02-26.md | V1变现情报（9类31案例） |
| analysis/monetization-analysis-report.md | 横向对比分析报告 |
| analysis/audit-report.md | 审计报告（B级） |
| ops/daily-collection-pipeline.md | 日常采集流水线设计 |
| research-log.md | 本文件 |
