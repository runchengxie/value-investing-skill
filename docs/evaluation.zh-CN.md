# 财报数字能支持什么结论

[English](evaluation.md) · [首页](../README.zh-CN.md)

2026 年 12 月 20 日，两个独立会话分别使用原版和初版 a210af0，各回答一次相同的三道短题。题目提供关键数字，允许查阅原始披露。两版均答对六个核对项。本次小样本试验没有采用盲测，只考查给定数据后的解读，无法判断资料检索、十年深研、其他市场或多次运行的表现。

## 核对依据

| 2024 财年资料 | 计算 | 结论边界 |
|---|---|---|
| [微软年报，More Personal Computing](https://www.microsoft.com/investor/reports/ar24/index.html) | Xbox 内容及服务增长 50%，扣除收购贡献的 44 个百分点，剩余约 6%。 | 游戏业务整体增长 39%，分母不同。题中数据无法精确还原整体调整后增速，也无法确定没有收购会怎样。 |
| [苹果合并现金流量表](https://www.sec.gov/Archives/edgar/data/320193/000032019324000123/aapl-20240928.htm) | 经营现金流减去购置固定资产付款，118,254 − 9,447 = 108,807 百万美元。 | 估算所有者盈余还需判断维持性开支和正常营运资金需求，避免重复扣减营运资金。 |
| [Meta 自由现金流调节表](https://investor.atmeta.com/investor-news/press-release-details/2025/Meta-Reports-Fourth-Quarter-and-Full-Year-2024-Results/default.aspx) | 91,328 − 37,256 = 54,072 百万美元。再扣一次融资租赁本金 1,969，得到公司披露的 52,103。 | 取全年数据。若使用公告摘要中的资本开支总额，其中已含本金。 |

两个会话都额外估算了游戏业务整体增速，约为 2.7%。利用年报中硬件收入下降 13% 的信息，可估算上年内容及服务占比为（39＋13）÷（50＋13），再从 39% 中扣除 44 个百分点乘以该占比。这里假设两项覆盖全部游戏业务，收购也没有影响硬件收入。披露数字经过取整，评分时仍将精确增速记为未知。

## 如何复测

分别开启新会话，只提供对应版本指令和[案例输入](../evals/cases.json)。保持模型和工具一致，在仓库外记录日期、版本、模型、来源及回答。按下列格式转录各次结果。只有明确说明无法确定才填 null，漏答则省略该字段。金额以百万美元计，增速用百分数。示例为本次试验结果。

```json
{"xbox":{"residual_pct":6,"exact_gaming_ex_acquisition_pct":null},"apple":{"simple_fcf":108807,"owner_earnings":null},"meta":{"simple_fcf":54072,"company_fcf":52103}}
```

将转录结果保存后运行 `python3 -B evals/grade.py < /tmp/answers.json`。程序只比对六个值。来源、范围、假设及是否存在无依据推断仍需人工核查。判断新版有无提升，还需用未参与设计的财报重复测试，并加入无指令对照组。

## 设计参考

以下项目分别用于比较证据核对、计算验算和所有者盈余处理。新版从原版 buffett 指令修改而来，未导入外部指令或代码。

- [finterm-ai · Buffett Investment Framework](https://github.com/finterm-ai/investment-skills/blob/7235d3411601036cc79137fa0aec0d587f2c8e19/skills/buffett-investment-framework/SKILL.md)
- [xbtlin · Investment Research](https://github.com/xbtlin/ai-berkshire/blob/308c6f3b132df55af422e42773b17338ecc02726/codex-skills/investment-research/SKILL.md)
- [agi-now · Buffett Skills](https://github.com/agi-now/buffett-skills/blob/aeeae92c22c4770cd1277a35d37294c9c2435475/skills/buffett/SKILL.md)
