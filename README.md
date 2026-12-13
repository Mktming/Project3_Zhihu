# 中美 AI 博弈下，知乎风险暴露因子与交易策略

**[在线阅读完整研究报告](https://mktming.github.io/Project3_Zhihu/)**　[交互估值](https://mktming.github.io/Project3_Zhihu/valuation.html)　[切换回测窗口](https://mktming.github.io/Project3_Zhihu/#backtest)　[检索两份 AI 对话](https://mktming.github.io/Project3_Zhihu/#ai)

[阅读 10 页报告](report/report.pdf) · [完整研究记录与原图](research/README.md) · [模型演示下载](https://github.com/Mktming/Project3_Zhihu/raw/refs/heads/main/valuation.html) · [数据字典](metadata/README.md) · [AI 对话与分工](prompts/README.md)

**知乎投入基金的 15 亿元，三年后需要净收回多少，才足以覆盖持有成本？** 在 13 亿元情景市值、2.36 亿元年现金消耗和 7% 年化机会成本下，临界值为 **7.91 亿元**。按 5.2 亿元净回款估计，三年后可回收 13.22 亿元，折现后约为 10.79 亿元，低于情景市值。按认缴面值全额收回，持有选择发生变化。

这里的 13 亿元和 5.2 亿元是事后设定的比较情景。认缴额、实际出资和股东最终可得的回款分开处理。原稿中的穿透持股比例属于估算，详见[财报与基金公告](sources_zhihu.md)。

## 如何复算

下载 [仓库 ZIP](https://github.com/Mktming/Project3_Zhihu/archive/refs/heads/main.zip) 后解压，在含有 `analyze.py` 的目录打开终端。使用 Python 3.10 或以上版本，只需标准库，无需联网。

```bash
python analyze.py
python verify.py
```

第一条命令读取[估值输入](inputs.json)和[首日为 100 的行情序列](market_index.csv)，更新 `results/` 内的九张表。第二条命令用交付时的参数和文件对照结果，适合在改动参数之前运行。调整模型时可先复制一份目录。

也可以下载 [HTML 模型](valuation.html) 后用浏览器打开，或使用 [Excel 工作簿](valuation.xlsx) 检查公式。试着把回款从 5.2 改为 7.91 亿元，观察可承受的买入市值如何变化。两份演示各自独立，网页和工作簿中的改动不会同步写回 Python。

| 复核问题 | 对照材料 | 复核位置 |
|---|---|---|
| 现金能支撑多久 | [财务拆解](results/accounts.csv) · [估值汇总](results/summary.csv) | 立即兑现的临界年限约 2.21 年，延至第三年才兑现约 1.85 年 |
| 算力政策通过什么环节影响股东 | [政策依据](policy.md) · [事件与出处](policy.csv) · [冲击敏感度](results/geopolitical.csv) | 区分事件日期、文件日期与情景冲击幅度 |
| 什么情况下改变持仓 | [70 条持仓计算](results/factor_signal.csv) · [Python 程序](analyze.py) | 从面值 15 亿元起算，全部回款受影响时，降幅超过约 47.3% 转持短债 |
| 回撤与对照如何计算 | [72 条回放](results/replay.csv) · [首个窗口净值](results/replay_path.csv) | 与报告第 6 页核对，按入场日、费用和策略筛选 |
| 参数变化会怎样 | [42 组情景](results/cases.csv) · [逐月轨迹](results/path.csv) · [单因素测试](results/sensitivity.csv) | 对比持有年限、净回款、现金消耗和机会成本 |

## 从冲击到交易信号

设净回款基准为 F，受影响份额为 w，冲击比例为 s。调整后的回款为 `F × (1 + w × s)`。回款变动折为现值后除以买入市值，即每元市值所受影响。政策公告用于判断传导环节，w 和 s 属于压力测试假设。

三年回款门槛为 `13 × 1.07³ + 2.36 × 3 − (42.4 − 12.3 − 15) = 7.905559` 亿元。达到门槛时持有知乎美股 ZH，否则持有短债 ETF SGOV。每个窗口只在入场时判断一次。

### 首个窗口的结果

2026 年 11 月 25 日至 12 月 11 日，共 12 个收盘价、11 个日收益。收益与最大回撤按美元复权价格计算，末列仅扣一次 0.13% 建仓费。

| 情景或基准 | 持有 | 区间收益 | 最大回撤 | 扣费后收益 |
|---|---|---:|---:|---:|
| 按 5.2 亿元回款 | SGOV | 0.19% | 0.00% | 0.06% |
| 按 15 亿元面值回款 | ZH | 23.51% | −4.76% | 23.35% |
| 面值组回款下降 50% | SGOV | 0.19% | 0.00% | 0.06% |
| 5.2 亿元组回款上升 50% | SGOV | 0.19% | 0.00% | 0.06% |
| 中概互联网 ETF | KWEB | 5.76% | −4.79% | 5.63% |
| 持有知乎 | ZH | 23.51% | −4.76% | 23.35% |

主情景在这个窗口落后于持有知乎和行业基准。四个入场窗口共享终点，覆盖的行情合计只有 18 个交易日。结果能用来检查选仓、回撤和入场日敏感性，无法据此验证三年收益或归因于某项政策。

## 研究过程与数据范围

- [研究底稿](research/README.md) 按原稿顺序保留图文。早期的 [22 只行业 ETF 轮动](history/README.md) 单独列出，训练期与检验期分开统计。行业轮动、创业板 PB 和知乎回放各自使用不同样本。
- [数据字典](metadata/README.md) 与 [JSON 元数据](metadata/datasets.json) 列出原包 16 份结构化文件的字段、样本范围、单位、主键、来源与校验值，并单列公开版行情序列。原始价格来自 Stock Analysis 的 [ZH](https://stockanalysis.com/stocks/zh/history/)、[KWEB](https://stockanalysis.com/etf/kweb/history/) 和 [SGOV](https://stockanalysis.com/etf/sgov/history/)。原始报价和前期 ETF 收益资格表随本地课程核验包存放。没有在此授予第三方数据再分发许可。
- [AI 使用记录](AI_USAGE.md) 区分小组判断、辅助计算和本次整理工作。[两份对话](prompts/README.md) 保留原有问答顺序，移除私人信息。对话中的试算、观点和历史版本以当时语境为准。
- [课程项目要求](https://elysium4eva.github.io/bigdata/projects.html) · [文件校验清单](metadata/SHA256SUMS)。本仓库于整理交付材料时集中归档，提交时间反映归档过程。

