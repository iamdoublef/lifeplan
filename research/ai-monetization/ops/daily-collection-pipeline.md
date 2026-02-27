# 变现情报采集 Pipeline

> 版本：v1.0
> 创建日期：2026-02-27
> 适用工具：Claude Code（含 Playwright MCP、WebFetch、WebSearch）

---

## 一、触发方式

用户说以下任一表达时触发：
- "跑一次变现情报采集"
- "采集今日变现情报"
- "run daily collection"

**输入**：日期（默认当天 `YYYY-MM-DD`）
**输出**：`research/ai-monetization/data/daily/YYYY-MM-DD.md`

---

## 二、数据源清单

### 英文市场（5源）

| # | 数据源 | 采集方式 | 查询/URL | 预期耗时 | 可靠性 |
|---|--------|---------|---------|---------|--------|
| EN1 | Hacker News | WebFetch（Algolia API） | `https://hn.algolia.com/api/v1/search?query=side+project+revenue&tags=story&numericFilters=points>50&hitsPerPage=20` + 补充查询 `passive+income+developer`、`indie+hacker+revenue` | 3min | 高 |
| EN2 | ProductHunt | WebFetch | `https://www.producthunt.com/` 首页 Today's Top | 2min | 中（页面结构可能变） |
| EN3 | Gumroad 热门 | Playwright | `https://gumroad.com/discover?sort=highest_rated` + 搜索 `ai template`、`automation workflow`、`saas boilerplate` | 5min | 高 |
| EN4 | AppSumo 新品 | Playwright | `https://appsumo.com/browse/?ordering=-start_date` AI 类筛选 | 3min | 高 |
| EN5 | IndieHackers | WebSearch | 搜索 `site:indiehackers.com revenue milestone 2026` | 2min | 中（搜索结果不稳定） |

### 中国市场（5源）

| # | 数据源 | 采集方式 | 查询/URL | 预期耗时 | 可靠性 |
|---|--------|---------|---------|---------|--------|
| CN1 | V2EX | WebFetch | `https://www.v2ex.com/go/create` 创意节点 + `https://www.v2ex.com/go/share` | 2min | 高 |
| CN2 | 即刻 | WebSearch | 搜索 `site:okjike.com 独立开发 收入` 或 `即刻 独立开发者 变现 2026` | 2min | 中 |
| CN3 | 少数派 | WebFetch | `https://sspai.com/tag/独立开发` 或 WebSearch `site:sspai.com 独立开发 变现` | 2min | 中高 |
| CN4 | 掘金 | WebFetch | `https://juejin.cn/tag/独立开发者` 或 WebSearch `site:juejin.cn 副业 程序员 收入 2026` | 2min | 中 |
| CN5 | 知识星球热门 | WebSearch | 搜索 `知识星球 程序员 AI 变现 2026` | 2min | 低（数据封闭） |

---

## 三、执行步骤

### Step 0：初始化（30s）

```
1. 确认日期参数（默认今天）
2. 确认输出路径：research/ai-monetization/data/daily/YYYY-MM-DD.md
3. 检查该文件是否已存在（避免重复采集）
```

### Step 1：英文市场采集（15min）

按 EN1-EN5 顺序执行。每个源采集后立即提取符合条件的案例。

**EN1 — Hacker News（Algolia API）**
```
WebFetch 3次查询（并行）：
  1. query=side+project+revenue  tags=story  points>50  hitsPerPage=20
  2. query=passive+income+developer  tags=story  points>30  hitsPerPage=10
  3. query=indie+hacker+revenue  tags=story  points>30  hitsPerPage=10
提取：标题含收入数字/变现关键词的帖子 → 逐条 WebFetch 读取详情
```

**EN2 — ProductHunt**
```
WebFetch 首页 → 提取 Today's Top 5 产品
筛选：与独立开发者/AI/自动化/工具相关的产品
```

**EN3 — Gumroad**
```
Playwright 打开 discover 页面 → 按类别浏览：
  - AI & Machine Learning
  - Software Development
  - Business & Money
提取：评价数>10 或 价格>$20 的产品
```

**EN4 — AppSumo**
```
Playwright 打开新品页 → 筛选 AI 类
提取：评分>4.0 或 评价数>10 的产品
```

**EN5 — IndieHackers**
```
WebSearch 搜索最近的 revenue milestone 帖子
提取：有具体收入数字的案例
```

### Step 2：中国市场采集（10min）

按 CN1-CN5 顺序执行。

**CN1 — V2EX**
```
WebFetch 创意/分享节点 → 提取独立开发/副业/变现相关帖子
```

**CN2 — 即刻**
```
WebSearch 搜索独立开发者变现相关内容
```

**CN3 — 少数派**
```
WebFetch 或 WebSearch → 提取独立开发/工具/效率类文章
```

**CN4 — 掘金**
```
WebFetch 或 WebSearch → 提取程序员副业/变现经验帖
```

**CN5 — 知识星球**
```
WebSearch → 搜索热门技术/AI类星球动态
```

### Step 3：案例结构化 + 快速评分（10min）

对每个新发现的案例，填写标准字段（见第四节模板），并做 G1-G4 准入 + D1-D6 粗评。

**粗评规则**（1分钟/案例）：
- G1-G4：快速 Pass/Fail，不写详细理由
- D1-D6：凭直觉打 0-5 分，一句话依据
- 总分 = SUM(Dx * 权重)，自动计算
- 标注数据置信度：🟢确认 / 🟡估算 / 🔴猜测

### Step 4：写入日报 + 更新索引（5min）

```
1. 将所有案例写入 research/ai-monetization/data/daily/YYYY-MM-DD.md
2. 在文件头部写当日摘要（新案例数、亮点、趋势）
3. git add + commit
4. 追加 INDEX.md 阶段节点
```

---

## 四、案例采集模板

每个新案例使用以下格式：

```markdown
### 案例 XX：<产品名>
- URL: <产品官网或商店链接>
- 变现方式: <SaaS订阅/一次性购买/广告/接单/...>
- 收入: <具体数字，无则写"未公开"> <如为估算加 ⚠️>
- 定价: <具体价格>
- 技术栈: <已知的技术栈>
- 类别: <9大类别之一>
- 来源URL: <发现该案例的页面URL>
- 采集日期: YYYY-MM-DD
- 市场: EN / CN / 双市场

#### 快速评分
- 准入: G1 ✅/❌ | G2 ✅/❌ | G3 ✅/❌ | G4 ✅/❌
- D1 首次收入时间: X/5 — <一句话>
- D2 技术栈匹配度: X/5 — <一句话>
- D3 收入天花板: X/5 — <一句话>
- D4 市场验证度: X/5 — <一句话>
- D5 被动收入潜力: X/5 — <一句话>
- D6 竞争壁垒: X/5 — <一句话>
- **总分: XX/100**（Tier X）
```

9大类别编号：
1. 软件产品（SaaS/工具/桌面应用）
2. 数字产品（模板/电子书/Prompt包/数据库）
3. 内容创作（YouTube/Newsletter/播客）
4. 技术咨询/接单
5. 在线教育（课程/训练营/辅导）
6. 社区/会员（付费社群）
7. 自动化服务（工作流/AI集成）
8. 电商/实物（POD/Dropshipping）
9. 投资/被动收入（工具网站/数字资产）

---

## 五、日报输出格式

文件路径：`research/ai-monetization/data/daily/YYYY-MM-DD.md`

```markdown
# 变现情报日报 — YYYY-MM-DD

> 采集方式：Claude Code Pipeline v1.0
> 数据源：<本次实际采集的源列表>
> 新案例数：X 个（EN: X / CN: X）

## 当日摘要
- 亮点 1：...
- 亮点 2：...
- 趋势观察：...

## 数据源采集状态

| 数据源 | 状态 | 采集量 | 备注 |
|--------|------|--------|------|
| EN1 HN | ✅/⚠️/❌ | X条 | ... |
| ... | ... | ... | ... |

## 新案例

（按案例模板逐条列出）

## Tier 1 案例速览（80+分）

| 案例 | 总分 | 变现方式 | 收入 |
|------|------|---------|------|
| ... | ... | ... | ... |

## 与历史数据对比
- 新增类别分布：...
- 是否发现新趋势：...
```

---

## 六、周汇总规范

**触发**：每周日，或用户说"跑周汇总"
**输入**：本周一至周日的日报文件
**输出**：`research/ai-monetization/reports/YYYY-WXX.md`

### 周汇总模板

```markdown
# 变现情报周报 — YYYY 第 XX 周（MM-DD ~ MM-DD）

## 本周概览
- 采集天数：X/7
- 新案例总数：X 个（EN: X / CN: X）
- Tier 1 案例：X 个
- Tier 2 案例：X 个

## Tier 1 案例详情（80+分）

（从日报中提取，完整字段）

## Tier 2 案例列表（60-79分）

| 案例 | 总分 | 类别 | 变现方式 | 收入 | 来源 |
|------|------|------|---------|------|------|
| ... | ... | ... | ... | ... | ... |

## 类别分布

| 类别 | 本周新增 | 累计总数 |
|------|---------|---------|
| 1. 软件产品 | X | X |
| ... | ... | ... |

## 趋势变化
- 与上周对比：...
- 新兴模式：...
- 衰退信号：...

## 本周数据源可靠性回顾

| 数据源 | 本周成功率 | 平均采集量 | 建议 |
|--------|-----------|-----------|------|
| ... | ... | ... | ... |

## 行动建议
- 本周最值得深入研究的方向：...
- 建议下周重点关注：...
```

### 周汇总执行步骤

```
1. 读取本周所有日报文件：research/ai-monetization/data/daily/YYYY-MM-DD.md
2. 汇总所有案例，去重（按产品名+URL去重）
3. 按总分排序，提取 Tier 1/2 案例
4. 统计类别分布
5. 与上周周报对比（如有）
6. 写入周报文件
7. git add + commit
8. 追加 INDEX.md 阶段节点
```

---

## 七、INDEX.md 更新规则

### 日报节点格式
```markdown
### YYYY-MM-DD 每日变现情报采集：X个新案例（EN:X/CN:X），Tier1:X个
commit: <shortsha>
- ptr: `git:<shortsha>:research/ai-monetization/data/daily/YYYY-MM-DD.md`
```

### 周报节点格式
```markdown
### YYYY-MM-DD 第XX周变现情报汇总：X个新案例，Tier1:X个，趋势:<一句话>
commit: <shortsha>
- ptr: `git:<shortsha>:research/ai-monetization/reports/YYYY-WXX.md`
```

---

## 八、执行时间预估

| 环节 | 每日采集 | 每周汇总 |
|------|---------|---------|
| Step 0 初始化 | 0.5min | 0.5min |
| Step 1 英文市场 | 15min | — |
| Step 2 中国市场 | 10min | — |
| Step 3 结构化+评分 | 10min | — |
| Step 4 写入+索引 | 5min | — |
| 汇总分析 | — | 15min |
| 写入周报+索引 | — | 5min |
| **合计** | **~40min** | **~20min** |

注：首次执行可能偏慢（熟悉数据源结构），后续趋于稳定。如某数据源不可用，跳过并在状态表标注，不阻塞整体流程。

---

## 九、容错与降级

| 场景 | 处理方式 |
|------|---------|
| 某数据源 WebFetch 失败 | 降级为 WebSearch 搜索该平台近期内容 |
| Playwright 页面加载超时 | 重试1次，仍失败则跳过，标注 ❌ |
| 某日无新案例 | 仍生成日报，摘要写"无新案例"，不追加 INDEX.md |
| API 返回空结果 | 检查查询参数，尝试备用查询词 |
| 案例与历史重复 | 标注"已收录于 YYYY-MM-DD"，不重复评分 |

---

## 十、查询词库（定期更新）

### HN Algolia 查询词
- `side project revenue`
- `passive income developer`
- `indie hacker revenue`
- `solo founder MRR`
- `bootstrapped SaaS`
- `quit job side project`

### WebSearch 查询词（英文）
- `indie hacker revenue report 2026`
- `solo developer passive income`
- `gumroad top sellers developer`
- `appsumo ai tools new`

### WebSearch 查询词（中文）
- `独立开发者 收入 2026`
- `程序员副业 变现 经验`
- `AI工具 变现 案例`
- `知识星球 技术 热门`
- `少数派 独立开发`
