# 变现路径评估方法论调研报告

> 调研日期：2026-02-26
> 调研目的：为AI变现路径研究（31个案例/9大类别）寻找系统化评估框架
> 调研范围：独立开发者社区、产品管理、精益创业、被动收入领域的评估方法论

## 一、调研的框架/方法论

### 1.1 RICE 评分模型

- 来源：Intercom 产品团队（Sean McBride）
- 原始URL：https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers/
- 领域：产品管理优先级排序

核心公式：**RICE Score = (Reach x Impact x Confidence) / Effort**

四个维度：
| 维度 | 含义 | 评分方式 |
|------|------|---------|
| Reach（触达） | 一定时间内影响的用户/事件数 | 实际数字（如每季度用户数） |
| Impact（影响） | 对单个用户的影响程度 | 3=巨大, 2=高, 1=中, 0.5=低, 0.25=极小 |
| Confidence（信心） | 对估算的把握程度 | 100%=高, 80%=中, 50%=低 |
| Effort（投入） | 所需人月数 | 人月为单位 |

优点：
- 量化程度高，减少主观偏差
- Confidence维度迫使评估者诚实面对不确定性
- 公式简单，易于比较

缺点：
- 原设计面向产品功能优先级，非商业模式评估
- Reach维度对尚未启动的项目难以估算
- 未考虑"技能匹配度""市场可达性"等个人约束

适用性评估：**部分适用**。公式结构值得借鉴，但维度需要替换为适合个人变现场景的指标。

### 1.2 ICE 评分模型

- 来源：Sean Ellis（Growth Hacking之父）
- 参考URL：https://www.productplan.com/glossary/ice-scoring-model/
- 领域：增长实验优先级排序

核心公式：**ICE Score = Impact x Confidence x Ease**

三个维度：
| 维度 | 含义 | 评分方式 |
|------|------|---------|
| Impact（影响） | 该想法对目标指标的潜在影响 | 1-10分 |
| Confidence（信心） | 对Impact估算的信心程度 | 1-10分 |
| Ease（容易度） | 实施的容易程度 | 1-10分 |

优点：
- 比RICE更简洁，三个维度即可快速评估
- Ease维度直接对应"启动门槛"
- 1-10分制直观易用

缺点：
- 过于简化，三个维度不足以覆盖变现路径的复杂性
- 1-10分主观性强，不同人打分差异大
- 缺少时间维度（多久见效）

适用性评估：**结构可借鉴**。乘法结构使得任一维度为低分时总分自然被拉低，这个特性适合筛选"有明显短板"的方案。

### 1.3 Rob Walling 的 Stair-Step 方法

- 来源：Rob Walling（MicroConf创始人，《Start Small, Stay Small》作者）
- 参考URL：https://robwalling.com/2015/03/26/the-stairstep-approach-to-bootstrapping/
- 领域：独立开发者/Bootstrapper 创业路径

核心模型：三阶梯递进

| 阶段 | 产品类型 | 特征 | 目标 |
|------|---------|------|------|
| Step 1 | 一次性购买产品 | WordPress插件、模板、小工具 | 学习营销+获取第一笔收入 |
| Step 2 | 订阅制SaaS（小规模） | 月费产品，MRR模式 | 建立经常性收入 |
| Step 3 | 更大规模的SaaS | 更复杂的产品 | 规模化 |

核心原则：
- 不要一开始就做SaaS，先从简单的一次性产品开始
- 每一步积累的技能（营销、客户支持、产品迭代）为下一步打基础
- 降低风险：Step 1失败的成本远低于直接做SaaS

优点：
- 专门为独立开发者设计，路径清晰
- 强调"先赚到第一块钱"的重要性
- 与用户"在职副业起步"的约束高度匹配

缺点：
- 是路径规划框架，不是评分模型，无法直接用于横向比较
- 主要面向英文市场（WordPress生态等）
- 未量化每一步的评估标准

适用性评估：**高度适用作为路径规划参考**。可以用来判断31个案例分别处于哪个阶段，帮助用户选择"从Step 1开始"的项目。

### 1.4 Lean Canvas（精益画布）

- 来源：Ash Maurya（《Running Lean》作者），基于Alexander Osterwalder的Business Model Canvas改编
- 参考URL：https://www.leanfoundry.com/tools/lean-canvas
- 原始论文：Osterwalder, A. (2010). Business Model Generation
- 领域：精益创业/商业模式设计

9个模块：
1. **Problem**（问题）：目标用户的前3个痛点
2. **Customer Segments**（客户群体）：目标用户是谁
3. **Unique Value Proposition**（独特价值主张）：为什么选你
4. **Solution**（解决方案）：针对每个问题的方案
5. **Channels**（渠道）：如何触达用户
6. **Revenue Streams**（收入来源）：如何赚钱
7. **Cost Structure**（成本结构）：主要成本
8. **Key Metrics**（关键指标）：衡量成功的指标
9. **Unfair Advantage**（不公平优势）：竞争壁垒

优点：
- 一页纸呈现完整商业模式，适合快速评估
- 强调"问题-解决方案匹配"
- Unfair Advantage维度对评估竞争壁垒有价值

缺点：
- 设计用于单个项目的深度分析，不适合31个案例的横向比较
- 填写9个模块对每个案例来说工作量过大
- 缺少量化评分机制

适用性评估：**部分适用**。不适合直接作为评分框架，但其中的"问题""渠道""不公平优势"等维度值得纳入评估体系。

### 1.5 Pat Flynn 的 "Will It Fly" 验证框架

- 来源：Pat Flynn（Smart Passive Income 创始人）
- 参考URL：https://www.smartpassiveincome.com/guide/validate-your-business-idea/
- 书籍：《Will It Fly?》(2016)
- 领域：被动收入/在线业务验证

五步验证法：
1. **Mission Design**（使命设计）：这个想法是否与你的人生目标一致？
2. **Development Lab**（开发实验室）：想法是否解决了真实问题？
3. **Flight Plan**（飞行计划）：市场规模和竞争格局如何？
4. **Runway**（跑道）：你是否有足够资源启动？
5. **Flight Simulator**（飞行模拟器）：能否在投入大量资源前验证？

核心工具：
- Airport Test：如果在机场遇到目标用户，你能否用一句话说清楚你的产品？
- Market Map：绘制竞争格局，找到差异化空间
- Validation：用最小成本验证需求（预售、Landing Page等）

优点：
- 强调"个人-项目匹配"（不只看市场，也看个人意愿和能力）
- Runway概念直接对应用户的资源约束
- 验证优先的思路降低风险

缺点：
- 定性为主，缺少量化评分
- 更适合单个想法的深度验证，不适合批量比较
- 部分步骤（如Market Map）对31个案例逐一执行不现实

适用性评估：**理念高度适用**。"个人-项目匹配"和"资源约束检查"的思路必须纳入评估框架。

### 1.6 Indie Hackers 社区常见评估维度

- 来源：Indie Hackers 社区讨论、Hacker News 讨论
- 参考URL：https://www.indiehackers.com/
- 领域：独立开发者社区经验总结

社区中反复出现的评估维度（非正式框架，但高度实用）：

| 维度 | 社区共识 |
|------|---------|
| Time to First Dollar | 多久能赚到第一块钱？越短越好 |
| Distribution Advantage | 你是否已有触达用户的渠道？ |
| Technical Moat | 技术壁垒是否足够？还是容易被复制？ |
| Market Validation | 是否有人已经在为类似方案付费？ |
| Solo-Friendly | 一个人能否完成MVP？ |
| Recurring vs One-time | 收入是一次性还是经常性？ |

优点：
- 来自实战经验，接地气
- "Time to First Dollar"和"Solo-Friendly"直接对应用户约束
- 社区有大量真实案例可参考

缺点：
- 非系统化框架，维度散落在各种讨论中
- 缺少统一的评分标准
- 英文市场偏向

适用性评估：**高度适用**。这些维度是最贴近独立开发者实际决策的考量因素。

## 二、框架对比

| 框架 | 量化程度 | 适合批量比较 | 覆盖个人约束 | 适合独立开发者 |
|------|---------|-------------|-------------|--------------|
| RICE | 高 | 是 | 否 | 部分 |
| ICE | 中 | 是 | 否 | 部分 |
| Stair-Step | 低（定性） | 否（路径模型） | 是 | 是 |
| Lean Canvas | 低（定性） | 否 | 部分 | 部分 |
| Will It Fly | 低（定性） | 否 | 是 | 是 |
| IH社区维度 | 中 | 是（如量化） | 是 | 是 |

## 三、方法论组合推荐

没有单一框架能完美满足本项目需求。推荐组合策略：

1. **评分结构**：借鉴 RICE/ICE 的乘法公式结构（任一维度为零则总分为零，避免"偏科"方案得高分）
2. **评估维度**：从 Indie Hackers 社区维度 + Will It Fly 的个人约束检查中提取
3. **路径规划**：用 Stair-Step 方法对推荐结果进行阶段排序
4. **深度分析**：对Top 3路径用简化版 Lean Canvas 做深度拆解

具体维度设计见 `analysis-dimensions.md`。

## 四、参考来源汇总

| # | 来源 | URL |
|---|------|-----|
| 1 | Intercom RICE Framework | https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers/ |
| 2 | ProductPlan ICE Scoring | https://www.productplan.com/glossary/ice-scoring-model/ |
| 3 | Rob Walling Stair-Step | https://robwalling.com/2015/03/26/the-stairstep-approach-to-bootstrapping/ |
| 4 | Lean Canvas (Ash Maurya) | https://www.leanfoundry.com/tools/lean-canvas |
| 5 | Pat Flynn Will It Fly | https://www.smartpassiveincome.com/ |
| 6 | Indie Hackers Community | https://www.indiehackers.com/ |
| 7 | Business Model Canvas | Osterwalder, A. (2010). Business Model Generation. Wiley. |
