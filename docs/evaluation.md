# Where the numbers stop

[简体中文](evaluation.zh-CN.md) · [Home](../README.md)

On 2026-12-20 two independent assistant sessions each answered the same three short questions once, one using the original instructions and one using the revision a210af0. Both received the figures and could consult the filings. Both matched all six fields below. This small, non-blind pilot tests interpretation with supplied inputs. It tells us little about document retrieval, ten-year reviews, other markets or consistency across runs.

## Answer key

| FY2024 source | Calculation | Limit |
|---|---|---|
| [Microsoft, More Personal Computing](https://www.microsoft.com/investor/reports/ar24/index.html) | Xbox content and services grew 50%. Removing 44 percentage points leaves about 6%. | Gaming grew 39% on a broader base. Neither the exact adjusted rate nor a no-deal outcome follows from these inputs. |
| [Apple, cash flows](https://www.sec.gov/Archives/edgar/data/320193/000032019324000123/aapl-20240928.htm) | Operating cash less PP&E purchases gives 118,254 − 9,447 = 108,807 million USD. | Estimating owner earnings needs maintenance spending and normal working capital. Avoid deducting working capital twice. |
| [Meta, FCF reconciliation](https://investor.atmeta.com/investor-news/press-release-details/2025/Meta-Reports-Fourth-Quarter-and-Full-Year-2024-Results/default.aspx) | 91,328 − 37,256 = 54,072 million USD. Subtract lease principal of 1,969 once to reach the reported 52,103. | Use the full year. The headline capital expenditure figure already includes principal. |

Both sessions also estimated Gaming growth at about 2.7%. Using the filing’s 13% hardware decline, the implied prior content share is (39 + 13) / (50 + 13). Subtract 44 points times this share from 39%. This assumes two exhaustive categories and no acquisition effect on hardware. Rounded inputs make this estimate conditional. Score the exact rate as unknown.

## Repeat the comparison

Give separate fresh sessions only the relevant instructions and [case inputs](../evals/cases.json). Keep model and tools fixed. Record date, revision, model, sources and responses outside the checkout. Transcribe each response into this schema. Use null only for an explicit statement that a figure cannot be determined. Omit unanswered fields. Use USD millions and percentage units. The example shows the pilot results.

```json
{"xbox":{"residual_pct":6,"exact_gaming_ex_acquisition_pct":null},"apple":{"simple_fcf":108807,"owner_earnings":null},"meta":{"simple_fcf":54072,"company_fcf":52103}}
```

Run `python3 -B evals/grade.py < /tmp/answers.json` with your transcription. The checker compares six values. Manually review source accuracy, scope, assumptions and unsupported conclusions. Before claiming improvement, repeat with unseen filings and include a no-skill control.

## Design references

We compared evidence reconciliation, calculation checks and owner earnings in the projects below, respectively. The revision builds on the original buffett text. No external instructions or code were imported.

- [finterm-ai · Buffett Investment Framework](https://github.com/finterm-ai/investment-skills/blob/7235d3411601036cc79137fa0aec0d587f2c8e19/skills/buffett-investment-framework/SKILL.md)
- [xbtlin · Investment Research](https://github.com/xbtlin/ai-berkshire/blob/308c6f3b132df55af422e42773b17338ecc02726/codex-skills/investment-research/SKILL.md)
- [agi-now · Buffett Skills](https://github.com/agi-now/buffett-skills/blob/aeeae92c22c4770cd1277a35d37294c9c2435475/skills/buffett/SKILL.md)
