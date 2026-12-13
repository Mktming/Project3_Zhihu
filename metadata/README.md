# 数据字典与来源说明

[返回项目首页](../README.md)　·　[机器可读元数据](datasets.json)　·　[公开文件校验清单](SHA256SUMS)

## 公开版行情序列

[market_index.csv](../market_index.csv) 由原课程包的 market.csv 逐列换算，共 18 行。每列当日复权收盘价除以该列首日复权收盘价，再乘 100，保留 12 位小数。两日点位之比等于两日复权收盘价之比，计算时仅存在小数舍入差。四个入场窗口的 72 条回放均按结果表精度核对。

| 字段 | 类型 | 单位 | 口径 |
|---|---|---|---|
| date | 日期 | 交易日 | 三个标的共同交易日，升序，唯一 |
| ZH | 数值 | 点 | 知乎美股，首日定为 100 |
| KWEB | 数值 | 点 | 中概互联网 ETF，首日定为 100 |
| SGOV | 数值 | 点 | 短期美债 ETF，首日定为 100 |

下表记录原始课程包。market.csv 和 history/daily.csv 只在本地核验包内。原始文件哈希供复核原包，当前 GitHub 文件的哈希见 SHA256SUMS。

## 数据范围

- 资料日期为 2026-12-13，沿用项目记录。字典根据包内文件编制，未对网页原件或授权状态另作外部核验。
- 知乎案例的政策材料覆盖 2022—2026 年，价格仅含 2026 年 11—12 月。行业 ETF 样本自 2017-12-01 起，属于较早的独立研究，不能据此延长知乎回放区间。
- 人民币金额若无另注均以亿元计。美股及 ETF 报价以美元计。收益、费率和冲击均用小数表示，0.01 表示 1%。日期使用 YYYY-MM-DD。
- CSV 以逗号分隔，首行为字段名。读取时可用 utf-8-sig 兼容有无 BOM 的文件。记录数不含表头和空行。哈希按原压缩包各文件解压后的完整字节计算，换行或编码改变也会影响校验值。

共 16 份结构化数据，含 1 份 JSON 配置和 15 份 CSV。下表路径相对于原项目根目录，字段、缺失数和校验值见 [datasets.json](datasets.json)。

| 文件 | 内容 | 记录数 | 样本或期限 | 来源 |
|---|---|---:|---|---|
| [inputs.json](../inputs.json) | 估值输入 | 1 个对象 | 2026 年上半年、第三季度及 11—12 月情景 | FIN、TEAM |
| <code>market.csv</code>（本地） | 三只标的的复权收盘价 | 18 | 2026-11-17 至 2026-12-11 | QUOTES |
| [policy.csv](../policy.csv) | 政策事件与技术证据 | 6 | 2022-10-07 至 2026-11-19，文件最晚至 2026-12-01 | POL |
| [results/accounts.csv](../results/accounts.csv) | 财报拆解 | 11 | 2026 年上半年及第三季度，含 2025 年同期比较 | FIN、TEAM、MAIN |
| [results/summary.csv](../results/summary.csv) | 估值与回款门槛 | 13 | 2026 年案例，期限相对估值日计算 | FIN、TEAM、MAIN |
| [results/cases.csv](../results/cases.csv) | 退出情景 | 42 | 1、2、3、4、5、7 年 | FIN、TEAM、MAIN |
| [results/path.csv](../results/path.csv) | 资产与机会成本轨迹 | 85 | 0 至 7 年，按月 | FIN、TEAM、MAIN |
| [results/sensitivity.csv](../results/sensitivity.csv) | 单变量敏感性 | 12 | 2026 年案例，期限相对估值日计算 | FIN、TEAM、MAIN |
| [results/geopolitical.csv](../results/geopolitical.csv) | 回款冲击敏感性 | 35 | 2026 年案例，期限相对估值日计算 | FIN、TEAM、MAIN |
| [results/factor_signal.csv](../results/factor_signal.csv) | 情景回款与持有选择 | 70 | 2026 年案例，期限相对估值日计算 | FIN、TEAM、MAIN |
| [results/replay.csv](../results/replay.csv) | 区间表现与费用 | 72 | 2026-11-25 至 2026-12-11 | MAIN、QUOTES、FIN、TEAM |
| [results/replay_path.csv](../results/replay_path.csv) | 首个窗口净值 | 72 | 2026-11-25 至 2026-12-11 | MAIN、QUOTES、FIN、TEAM |
| <code>history/daily.csv</code>（本地） | 行业 ETF 日收益和资格 | 2177 | 2017-12-01 至 2026-11-23，含预热期 | ETF |
| [history/metrics.csv](../history/metrics.csv) | 行业轮动分段绩效 | 56 | 2020-01-02 至 2026-11-23，四个统计区间 | ETF、HIST |
| [history/curves.csv](../history/curves.csv) | 行业轮动净值 | 1671 | 2019-12-31 至 2026-11-23，含两段起始锚点 | ETF、HIST |
| [history/sensitivity.csv](../history/sensitivity.csv) | 行业轮动检验段压力测试 | 6 | 2025-01-02 至 2026-11-23 | ETF、HIST |

## 数据来源与使用范围

原始行情、行业研究底稿和含个人信息的报告宜通过课程指定的非公开渠道提交。以下说明记录原项目中的授权情况，不授予额外使用权。

### FIN　财报与交易公告

摘录已披露的中期经营现金流、三季度财务项目与基金认购条款。页码沿用资料索引，披露日决定信息何时可用。公司、交易所及监管网站公开信息。仅摘录数值并链接原件，未见原件再分发许可。

详见 [sources_zhihu.md](../sources_zhihu.md)。

[知乎 2026 年中期报告](https://www.sec.gov/Archives/edgar/data/1835724/000110465926107213/tm2625359d1_ex99-3.pdf)、[知乎 2026 年第三季度业绩公告，11 月 24 日](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/1124/2026112400568.pdf)、[基金认购交易通函，9 月 24 日](https://www.sec.gov/Archives/edgar/data/1835724/000110465926110224/tm2626074d1_ex99-3.htm)、[基金认购完成公告，10 月 21 日](https://www.sec.gov/Archives/edgar/data/1835724/000110465926117840/tm2628073d1_ex99-1.htm)、[基金投资 DeepSeek 公告，11 月 23 日](https://www.hkexnews.hk/listedco/listconews/sehk/2026/1123/2026112301443_c.pdf)、[知乎投资者关系常见问题，第 4、7 问](https://ir.zhihu.com/en/investor-resources/)、[知乎 2024 年第一季度业绩公告，注 4](https://ir.zhihu.com/media/cqdcbymb/1q-2024.pdf)、[截至 2026 年 11 月 30 日的证券变动月报表](https://www.sec.gov/Archives/edgar/data/1835724/000110465926134960/tm2631367d1_ex99-5.htm)、[知乎 2025 年 20-F 年报，风险因素](https://www.sec.gov/Archives/edgar/data/1835724/000110465926044557/zh-20251231x20f.htm)

### TEAM　小组情景假设

源于小组《Quant_12.10 答疑》《数据决策》的假设与取整口径。小组内部研究记录，未开放原文档共享权限。

详见 [README.md](../README.md)。

### QUOTES　Stock Analysis 行情

取三个历史行情页的共同交易日与美元复权收盘价，保留页面显示精度。分红后历史复权值可能变化。公开网页可查。项目未提供整库再分发授权，原始行情仅供课程复核。

详见 [README.md](../README.md)。

[ZH](https://stockanalysis.com/stocks/zh/history/)、[KWEB](https://stockanalysis.com/etf/kweb/history/)、[SGOV](https://stockanalysis.com/etf/sgov/history/)

### POL　政策与技术证据

逐项摘录监管文件、企业公告和技术报告，保留事件日与文件日。沿用公开文件的出处和定位，权利归各原权利人。未见统一开放许可。

详见 [policy.md](../policy.md)。

[美国《联邦公报》87 FR 62186，Summary 与 Dates](https://www.govinfo.gov/content/pkg/FR-2022-10-13/pdf/2022-21658.pdf)、[NVIDIA 表格 8-K，正文首段及签署日期](https://www.sec.gov/Archives/edgar/data/1045810/000104581023000221/nvda-20231023.htm)、[DeepSeek-V3 Technical Report，摘要，日期为初稿提交日](https://arxiv.org/abs/2412.19437v1)、[NVIDIA 表格 8-K，正文首段及签署日期](https://www.sec.gov/Archives/edgar/data/1045810/000104581025000082/nvda-20250409.htm)、[BIS 对华半导体出口许可审查政策公告，首段与申请条件](https://www.bis.gov/press-release/department-commerce-revises-license-review-policy-semiconductors-exported-china)、[BIS 远程访问规则问答，RIN 0694-AK50，第1至2页](https://www.bis.gov/media/documents/faq-12.1.2026.pdf)

### ETF　早期行业轮动存档

由小组 2026-11-24 研究交接包的总收益、债券水平、成交额、公告规模加工。公开网页为核验入口，原始商业数据未随包提供。研究用派生数据，无转授权声明。限小组与课程评审核对，不建议公开上传。

详见 [history/README.md](../history/README.md)。

[中证指数 H00300](https://www.csindex.com.cn/csindex-home/perf/index-perf?indexCode=H00300&startDate=20100101&endDate=20261123)、[中债指数](https://www.chinabond.com.cn/)、[159650 基金资料概要](https://static.cninfo.com.cn/finalpage/2025-06-26/1223981660.PDF)、[天天基金净值示例](https://fund.eastmoney.com/159997.html)、[基金规模公告示例](https://fund.eastmoney.com/gonggao/159997,AN202007201392940923.html)、[搜狐场内成交示例](https://q.stock.sohu.com/cn/159928/lshq.shtml)

### MAIN　知乎情景与回放

按原脚本公式计算。财务比较项中的上年同期成本 255288、收入 658929（千元）直接写在脚本内。包中未附开放许可。对外使用须先核对输入数据授权。

详见 [analyze.py](../analyze.py)。

### HIST　行业轮动复算

按时点资格与回看收益构建组合并分段统计，详见 history/README.md。沿用原研究的课程复核范围。未提供独立再分发许可。

详见 [history/replay.py](../history/replay.py)。

## 估值与回放口径

- 按原始配置，拨备后资产为 42.4 − 12.3 − 15 = 15.1 亿元。以 F 表示净回款，B 表示年消耗，t 表示持有年限，r 表示目标年化，最高买入市值为 max(0, 15.1 + F − B × t) ÷ (1 + r)ᵗ。
- 以 13 亿元为情景买入市值，按三年、7% 年化、年消耗 2.36 亿元计算，所需净回款为 7.905559 亿元。5.2 亿元情景选择 SGOV，15 亿元面值情景选择 ZH。两项回款均为情景输入。
- 回放净值为当日复权收盘价除以入场价，再乘以一减单边建仓费率。最大回撤取净值除以截至当日最高净值再减一的最小值，初始净值为 1。四个窗口共享终点，只检验入场日敏感性。

## 逐表字段

未另注明时，表中的主键是本次数据中可唯一定位一行的字段组合。主键字段的排列与 CSV 原列顺序可不同。

### 1. 估值输入　`inputs.json`

一个配置对象，点号表示嵌套字段。金额以人民币计。42.4 和 12.3 为取整值。扣足认缴额属于全额拨备假设，实际付款进度未获确认。

| 字段 | 类型 | 单位 | 说明 | 配置值 |
|---|---|---|---|---:|
| `cash` | number | 亿元 | 广义现金合计，含定期存款、短期投资和受限资金 | 42.4 |
| `liabilities` | number | 亿元 | 合并负债总额 | 12.3 |
| `commitment` | number | 亿元 | 基金现金认缴额 | 15 |
| `price` | number | 亿元 | 案例假设买入市值，未用实际股价反推 | 13 |
| `annual_burn` | number | 亿元/年 | 以半年经营净流出近似年化 | 2.36 |
| `net_fund` | number | 亿元 | 假设扣费后净回款 | 5.2 |
| `required_return` | number | 小数 | 机会成本年化门槛 | 0.07 |
| `years` | number | 年 | 假设兑现期限 | 3 |
| `entry_dates` | date[] | 日 | 四个回放入场日 | 2026-11-25、2026-11-27、2026-12-01、2026-12-07 |
| `financials.mix` | integer[] | 人民币千元 | 依次为营销、付费内容及 IP 运营、其他收入 | 197977、393541、67091 |
| `financials.cost` | number | 人民币千元 | 第三季度收入成本，按正数列示 | 281829 |
| `financials.expenses` | number | 人民币千元 | 第三季度经营费用，按正数列示 | 487752 |
| `financials.cash_parts` | integer[] | 人民币千元 | 依次为现金及等价物、流动与非流动定存、短期投资、受限资金 | 2713166、582843、110000、825103、9247 |
| `financials.liability` | number | 人民币千元 | 9 月末合并负债 | 1225239 |
| `financials.burn_H1` | number | 人民币千元 | 上半年经营现金净流出绝对值 | 117835 |

### 2. 三只标的的复权收盘价　`market.csv`

每行记录一个共同交易日。主键为 `date`。价格均为正，交易日严格递增。首个回放只使用其中 12 个收盘价。

| 字段 | 类型 | 单位 | 说明 | 空值数 |
|---|---|---|---|---:|
| `date` | date | 日 | 交易日期 | 0 |
| `ZH` | number | 美元/ADS | 知乎美股 | 0 |
| `KWEB` | number | 美元/份 | 中概互联网 ETF | 0 |
| `SGOV` | number | 美元/份 | 美国超短期国债 ETF | 0 |

### 3. 政策事件与技术证据　`policy.csv`

每行记录一条证据。主键为 `事件日期`、`原始出处URL`。该表用于追溯证据。政策冲击值由情景设定，未从六条事件拟合。

| 字段 | 类型 | 单位 | 说明 | 空值数 |
|---|---|---|---|---:|
| `事件日期` | date | 日 | 发生、生效或首次提交日期 | 0 |
| `来源日期` | date | 日 | 采用文件的日期 | 0 |
| `证据性质` | string | — | 文件或证据类别 | 0 |
| `方向` | string | — | 影响方向的文字概括 | 0 |
| `可核事实` | string | — | 从材料中摘录的事实 | 0 |
| `适用限制` | string | — | 可支持的推断范围 | 0 |
| `来源与定位` | string | — | 文件名、页码或段落 | 0 |
| `原始出处URL` | uri | — | 原文链接 | 0 |

### 4. 财报拆解　`results/accounts.csv`

每行记录一个财务指标。主键为 `项目`。经营平衡收入假设毛利率和经营费用不变。精确口径现值使用未取整的财报数。

输入文件为 `inputs.json`。

| 字段 | 类型 | 单位 | 说明 | 空值数 |
|---|---|---|---|---:|
| `项目` | string | — | 财务指标名 | 0 |
| `数值` | number | 按单位列 | 原表千元数除以 100000 换算为亿元，比例保留小数 | 0 |
| `单位` | string | — | 亿元或比率 | 0 |

### 5. 估值与回款门槛　`results/summary.csv`

每行记录一个估值指标。主键为 `项目`。三年和七年对应不同退出期。停止消耗后等到三年兑现的最迟时点，假定其余时间没有新增收益。

输入文件为 `inputs.json`。

| 字段 | 类型 | 单位 | 说明 | 空值数 |
|---|---|---|---|---:|
| `项目` | string | — | 指标名，单位见指标表 | 0 |
| `数值` | number | 依项目 | 年限、金额或比率 | 0 |

| 汇总指标 | 单位 |
|---|---|
| 交点_年 | 年 |
| 零要求回本_年 | 年 |
| 三年终值 | 亿元 |
| 三年替代终值 | 亿元 |
| 最高市值 | 亿元 |
| 每元净现值 | 小数 |
| 达到目标所需净回款 | 亿元 |
| 最高年消耗 | 亿元/年 |
| 回款暴露比_折现 | 小数 |
| 七年最低净回款 | 亿元 |
| 七年最高市值 | 亿元 |
| 七年按面值回款的最高市值 | 亿元 |
| 停止消耗且等到三年兑现的最迟时点 | 年 |

### 6. 退出情景　`results/cases.csv`

每行记录一个期限与净回款组合。主键为 `兑现年`、`基金净回款_亿元`。每个期限分别测试七种回款水平。

输入文件为 `inputs.json`。

| 字段 | 类型 | 单位 | 说明 | 空值数 |
|---|---|---|---|---:|
| `兑现年` | number | 年 | 退出时点 | 0 |
| `基金净回款_亿元` | number | 亿元 | 扣费后净回款 | 0 |
| `年消耗_亿元` | number | 亿元/年 | 每年现金消耗 | 0 |
| `目标年化` | number | 小数 | 最低年化回报率 | 0 |
| `期末资产_亿元` | number | 亿元 | 到期剩余资产，下限为零 | 0 |
| `替代终值_亿元` | number | 亿元 | 本金按目标年化复利计算的终值 | 0 |
| `最高买入市值_亿元` | number | 亿元 | 期末资产折回估值日 | 0 |
| `每元净现值` | number | 小数 | 最高买入市值除以假设买入市值后减一 | 0 |
| `追平年限` | number | 年 | 剩余资产与替代终值相等的时间 | 0 |
| `达到要求` | boolean | — | 最高买入市值是否达到假设买入市值 | 0 |

### 7. 资产与机会成本轨迹　`results/path.csv`

每行记录一个相对月份。主键为 `年`。含起点和第 84 个月。最低回款小于零表示无需基金回款也可达到门槛。

输入文件为 `inputs.json`。

| 字段 | 类型 | 单位 | 说明 | 空值数 |
|---|---|---|---|---:|
| `年` | number | 年 | 相对年数，月数除以 12 | 0 |
| `剩余资产` | number | 亿元 | 含假设回款的剩余资产 | 0 |
| `替代终值` | number | 亿元 | 目标年化下本金终值 | 0 |
| `本金` | number | 亿元 | 假设买入市值 | 0 |
| `最低回款` | number | 亿元 | 追平替代终值所需净回款，未截零 | 0 |

### 8. 单变量敏感性　`results/sensitivity.csv`

每行记录一个变量与变动倍数组合。主键为 `变量`、`倍数`。每次仅调整年限、回款、消耗、年化中的一个参数。

输入文件为 `inputs.json`。

| 字段 | 类型 | 单位 | 说明 | 空值数 |
|---|---|---|---|---:|
| `变量` | string | — | 本次变动参数 | 0 |
| `倍数` | number | 倍 | 相对于原值的乘数 | 0 |
| `兑现年` | number | 年 | 退出时点 | 0 |
| `基金净回款_亿元` | number | 亿元 | 扣费后净回款 | 0 |
| `年消耗_亿元` | number | 亿元/年 | 每年现金消耗 | 0 |
| `目标年化` | number | 小数 | 最低年化回报率 | 0 |
| `期末资产_亿元` | number | 亿元 | 到期剩余资产，下限为零 | 0 |
| `替代终值_亿元` | number | 亿元 | 本金按目标年化复利计算的终值 | 0 |
| `最高买入市值_亿元` | number | 亿元 | 期末资产折回估值日 | 0 |
| `每元净现值` | number | 小数 | 最高买入市值除以假设买入市值后减一 | 0 |
| `追平年限` | number | 年 | 剩余资产与替代终值相等的时间 | 0 |
| `达到要求` | boolean | — | 最高买入市值是否达到假设买入市值 | 0 |

### 9. 回款冲击敏感性　`results/geopolitical.csv`

每行记录一个受影响份额与冲击组合。主键为 `影响份额假设`、`回款冲击`。以 5.2 亿元为回款基准。受影响份额不等同于基金持股比例。

输入文件为 `inputs.json`。

| 字段 | 类型 | 单位 | 说明 | 空值数 |
|---|---|---|---|---:|
| `影响份额假设` | number | 小数 | 对冲击敏感的回款份额 | 0 |
| `回款冲击` | number | 小数 | 敏感部分的相对变动，可正可负 | 0 |
| `总回款` | number | 亿元 | 冲击后的净回款 | 0 |
| `基准市值损益占比_现值` | number | 小数 | 相对无冲击情景的现值变化除以假设买入市值 | 0 |
| `最高买入市值` | number | 亿元 | 调整后期末资产折现值 | 0 |

### 10. 情景回款与持有选择　`results/factor_signal.csv`

每行记录一个基准、受影响份额及冲击组合。主键为 `回款基准`、`受影响份额`、`政策冲击`。两个基准分别为认缴额和小组净回款假设。

输入文件为 `inputs.json`。

| 字段 | 类型 | 单位 | 说明 | 空值数 |
|---|---|---|---|---:|
| `回款基准` | number | 亿元 | 冲击前净回款 | 0 |
| `受影响份额` | number | 小数 | 对冲击敏感的回款份额 | 0 |
| `政策冲击` | number | 小数 | 敏感部分假设变动率 | 0 |
| `调整回款` | number | 亿元 | 回款基准乘以（1＋受影响份额×政策冲击） | 0 |
| `现值` | number | 亿元 | 含调整回款的期末资产折现值 | 0 |
| `选择` | string | — | 现值达到假设市值取 ZH，低于则取 SGOV | 0 |

### 11. 区间表现与费用　`results/replay.csv`

每行记录一个入场日、费用与规则组合。主键为 `入场`、`单边建仓成本`、`规则`。四个重叠窗口，共同终点。只在入场时选择一次标的，单边费用扣一次，初始净值 1 纳入回撤。

输入文件为 `inputs.json`、`market.csv`。

| 字段 | 类型 | 单位 | 说明 | 空值数 |
|---|---|---|---|---:|
| `入场` | date | 日 | 首个收盘价日期 | 0 |
| `结束` | date | 日 | 最后收盘价日期 | 0 |
| `收益观察数` | integer | 交易日 | 价格点数减一 | 0 |
| `单边建仓成本` | number | 小数 | 建仓时一次扣减的费率 | 0 |
| `规则` | string | — | 持有选择规则或比较基准 | 0 |
| `持有` | string | — | 实际模拟标的代码 | 0 |
| `收益` | number | 小数 | 期末净值减一，未年化 | 0 |
| `最大回撤` | number | 小数 | 相对历史最高净值的最大跌幅，非正数 | 0 |

### 12. 首个窗口净值　`results/replay_path.csv`

每行记录一个交易日与规则组合。主键为 `日期`、`规则`。仅含零建仓费的首个窗口。多条规则可能选择同一标的。

输入文件为 `inputs.json`、`market.csv`。

| 字段 | 类型 | 单位 | 说明 | 空值数 |
|---|---|---|---|---:|
| `日期` | date | 日 | 交易日 | 0 |
| `规则` | string | — | 回放规则或比较基准 | 0 |
| `标的` | string | — | 模拟标的代码 | 0 |
| `净值` | number | 净值 | 当日复权收盘价除以入场价 | 0 |

### 13. 行业 ETF 日收益和资格　`history/daily.csv`

每行记录一个交易日。主键为 `date`。22 只 ETF 收益列的空白代表尚无历史，不应按零收益参与排名。资格要求公告规模至少 1 亿元，近 20 个交易日的日均成交额至少 1000 万元。

| 字段 | 类型 | 单位 | 说明 | 空值数 |
|---|---|---|---|---:|
| `date` | date | 日 | 交易日期 | 0 |
| `eligible_mask` | hex | 位图 | 十六进制资格标记，最低位对应第 1 只 ETF，1 表示有资格 | 0 |
| `159997` | number | 小数 | 第 1 只 ETF 日总收益，资格位为 0 | 558 |
| `512480` | number | 小数 | 第 2 只 ETF 日总收益，资格位为 1 | 369 |
| `515880` | number | 小数 | 第 3 只 ETF 日总收益，资格位为 2 | 431 |
| `515230` | number | 小数 | 第 4 只 ETF 日总收益，资格位为 3 | 787 |
| `159819` | number | 小数 | 第 5 只 ETF 日总收益，资格位为 4 | 685 |
| `562500` | number | 小数 | 第 6 只 ETF 日总收益，资格位为 5 | 991 |
| `512660` | number | 小数 | 第 7 只 ETF 日总收益，资格位为 6 | 0 |
| `560280` | number | 小数 | 第 8 只 ETF 日总收益，资格位为 7 | 1433 |
| `516110` | number | 小数 | 第 9 只 ETF 日总收益，资格位为 8 | 831 |
| `159667` | number | 小数 | 第 10 只 ETF 日总收益，资格位为 9 | 1188 |
| `512800` | number | 小数 | 第 11 只 ETF 日总收益，资格位为 10 | 0 |
| `512880` | number | 小数 | 第 12 只 ETF 日总收益，资格位为 11 | 0 |
| `515220` | number | 小数 | 第 13 只 ETF 日总收益，资格位为 12 | 544 |
| `512400` | number | 小数 | 第 14 只 ETF 日总收益，资格位为 13 | 0 |
| `516020` | number | 小数 | 第 15 只 ETF 日总收益，资格位为 14 | 791 |
| `515210` | number | 小数 | 第 16 只 ETF 日总收益，资格位为 15 | 544 |
| `159611` | number | 小数 | 第 17 只 ETF 日总收益，资格位为 16 | 997 |
| `512200` | number | 小数 | 第 18 只 ETF 日总收益，资格位为 17 | 0 |
| `159928` | number | 小数 | 第 19 只 ETF 日总收益，资格位为 18 | 0 |
| `159996` | number | 小数 | 第 20 只 ETF 日总收益，资格位为 19 | 554 |
| `159938` | number | 小数 | 第 21 只 ETF 日总收益，资格位为 20 | 0 |
| `512980` | number | 小数 | 第 22 只 ETF 日总收益，资格位为 21 | 43 |
| `defense` | number | 小数 | 防守资产日收益，159650 上市前使用 CBA11901 代理 | 0 |
| `CSI300` | number | 小数 | 沪深 300 全收益指数 H00300 日收益 | 0 |

### 14. 行业轮动分段绩效　`history/metrics.csv`

每行记录一个区间与策略组合。主键为 `period`、`strategy`。train 为 2020—2024 年，test 为 2025 年起，all 合并两段，listed 自 2022-10-31 起。统计日以实际交易日为准。

输入文件为 `history/daily.csv`。

| 字段 | 类型 | 单位 | 说明 | 空值数 |
|---|---|---|---|---:|
| `period` | string | — | 统计区间 | 0 |
| `strategy` | string | — | 回看天数与频率组合或基准。W、M、Q 为周、月、季。EW 为月等权。CSI300 为沪深 300 全收益 | 0 |
| `n_days` | integer | 交易日 | 纳入统计的交易日数 | 0 |
| `total_return` | number | 小数 | 累计收益率 | 0 |
| `cagr` | number | 小数 | 按实际经过天数和每年 365.25 天折算复合年化收益率 | 0 |
| `mdd` | number | 小数 | 最大回撤，按净值相对历史高点计 | 0 |
| `sharpe` | number | 倍 | 年化夏普比率，年无风险利率 2%，每年 252 个交易日 | 0 |
| `peak_date` | date | 日 | 最大回撤前的峰值日 | 0 |
| `trough_date` | date | 日 | 最大回撤谷值日 | 0 |

### 15. 行业轮动净值　`history/curves.csv`

每行记录一个区间与日期组合。主键为 `period`、`date`。两段各以净值 1 开始。2024-12-31 既是训练段终点，也是检验段起点，不能仅按日期去重。

输入文件为 `history/daily.csv`。

| 字段 | 类型 | 单位 | 说明 | 空值数 |
|---|---|---|---|---:|
| `period` | string | — | train 训练段或 test 检验段 | 0 |
| `date` | date | 日 | 交易日或起始锚点 | 0 |
| `126_Q` | number | 净值 | 训练段选出的 126 日回看、按季调仓策略 | 0 |
| `CSI300` | number | 净值 | 沪深 300 全收益指数 | 0 |
| `EW` | number | 净值 | 候选池月等权 | 0 |

### 16. 行业轮动检验段压力测试　`history/sensitivity.csv`

每行记录一个策略、费率、日期偏移和跳过天数组合。主键为 `strategy`、`bps_per_side`、`signal_shift`、`skip`。以训练期选定的 126_Q 为基准，分别改变费率、信号和执行日期、回看窗口终点。

输入文件为 `history/daily.csv`。

| 字段 | 类型 | 单位 | 说明 | 空值数 |
|---|---|---|---|---:|
| `strategy` | string | — | 被检验策略 | 0 |
| `bps_per_side` | integer | 基点 | 单边费率，10 基点为 0.10% | 0 |
| `signal_shift` | integer | 交易日 | 信号与执行日偏移量，负值提前 | 0 |
| `skip` | integer | 交易日 | 回看窗口末端跳过的交易日数 | 0 |
| `n_days` | integer | 交易日 | 纳入统计的交易日数 | 0 |
| `total_return` | number | 小数 | 累计收益率 | 0 |
| `cagr` | number | 小数 | 按实际经过天数和每年 365.25 天折算复合年化收益率 | 0 |
| `mdd` | number | 小数 | 最大回撤，按净值相对历史高点计 | 0 |
| `sharpe` | number | 倍 | 年化夏普比率，年无风险利率 2%，每年 252 个交易日 | 0 |
| `peak_date` | date | 日 | 最大回撤前的峰值日 | 0 |
| `trough_date` | date | 日 | 最大回撤谷值日 | 0 |

## 文件校验

[datasets.json](datasets.json) 的 `original_snapshot` 保存原始 ZIP 与其中全部文件的 SHA-256。校验值只对应收到的源版本。新增元数据、更新报告或重跑后，整包哈希会变化。

| 原始数据文件 | 字节数 | SHA-256 |
|---|---:|---|
| inputs.json | 525 | `7c9b10e9f7193e880e758e7a19a0a38c2e93a66ba63f8f4cfb5eff9fca6ee91c` |
| market.csv | 540 | `d981ddaa20647b91a337b3083bf01e95295ede34085bd1e926623e3376e736f9` |
| policy.csv | 2567 | `81e504d02b28c3ceb32dae01a22463954bfb68a0710e12bca5ee0c2f48574254` |
| results/accounts.csv | 459 | `e8688badef08d366f186b38b39554bce64df79e31a292d17db1c1998464057a7` |
| results/summary.csv | 453 | `068aa068ab0f489d33ba1c350cc93fe91b035a4da355ac19862dec4b6ae6b3bf` |
| results/cases.csv | 3160 | `c2e47721d0590e8146466d016b6ad661353e0921a0e81a264ed23ce4fc1c86a7` |
| results/path.csv | 3906 | `cd8f217763170d817c0b626de8076d7701c6a83cbb1e06ddeebfa7f59db0bc0c` |
| results/sensitivity.csv | 1219 | `e0b995ca79a96fb7d0159511a1d5eb16850f29689a71a871a25b82156e383ed7` |
| results/geopolitical.csv | 1268 | `8e21ec489d5f3e5a7ba0857b10681570c13d6a51fc002f1f9a84cf07537056cf` |
| results/factor_signal.csv | 2329 | `1e1c5438e6f6c0ca4267cd51fc171efd102f79511299f0abb74cf38607f0e09a` |
| results/replay.csv | 5933 | `92db70ff2eb40879f0da60a4a3bb4641e7b21e56fbd03e0b346452e58c42b5fd` |
| results/replay_path.csv | 3863 | `c7089c0353fae2ccf8392e5ea223f55a4b306fbea640de2ac3ef8df6f6b39350` |
| history/daily.csv | 796580 | `7b8e0c92f94701ab6a32a539fe1d176150bea4d384c34e26640b5d5bdd8cad6a` |
| history/metrics.csv | 5272 | `e7681eae58109919393afcb494c5809428475c936c197e6dde607a9710dd524f` |
| history/curves.csv | 93149 | `53f7bcb9954e1762463b49b033b3cccba911ca988573e5e512a1b77ab70b612e` |
| history/sensitivity.csv | 672 | `40b99399dc63e3ebbc0610bbb9e08b333e5344265a1980697e498e70fe34a659` |
