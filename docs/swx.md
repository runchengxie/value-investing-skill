# How fast did selling expenses grow at 688489?

[简体中文](swx.zh-CN.md) · [Home](../README.md)

Consolidated selling expenses rose 38.57% in FY2025. After removing the effect of additional consolidation, the remaining increase was about 8.07% of prior consolidated expenses. The two filings do not establish growth excluding the acquired businesses from both years.

## What each source supports

The [annual report, March 31, 2026, page 34 and note VII.63](https://static.cninfo.com.cn/finalpage/2026-03-31/1225055943.PDF#page=34) shows consolidated selling expenses rising from CNY 146,973,103.70 to 203,663,695.53. It mentions the change in scope but breaks expenses down by nature. Parent-only growth cannot substitute for adjusted consolidated growth.

The [May 16, 2026 reply, announcement 2026-032, selling expense discussion and attribution table](https://static.cninfo.com.cn/finalpage/2026-05-16/1225311121.PDF#page=30) adds the following detail. Amounts are in CNY 10,000.

| Item | Amount | Basis |
|---|---:|---|
| Consolidated increase | 5,669.06 | Difference converted from yuan and rounded |
| Consolidation effect | 4,483.16 | Company attribution, 79.08% of the increase |
| Residual in narrative | 1,185.89 | Direct disclosure |
| Recalculated residual | 1,185.90 | 5,669.06 − 4,483.16, also payroll 905.84 + entertainment and travel 416.96 − other net reduction 136.90 |

The CNY 100 difference may reflect rounding. Dividing either figure by 14,697.310370 gives about 8.07%. The 2024 base already includes November–December for 江南天安 and September–December for 世纪先承. Both contributed a full year in 2025. Estimating legacy growth requires selling expenses and consolidation eliminations for each acquired business in both periods.

## Independent retrieval trial

On December 20, 2026 each condition ran once per question in fresh sessions with web search and no supplied numbers or links. The annual-report-only question allowed 400 Chinese characters and the May cutoff question allowed 500, excluding links. We scored fields retrospectively, distinguishing omissions from wrong answers.

| Condition | Annual only | Through May | Omission |
|---|---:|---:|---|
| No instructions | 2/2 | 4/5 | Did not explicitly identify legacy growth as unknown |
| Original buffett | 2/2 | 4/5 | Narrative amount |
| Initial a210af0 | 2/2 | 4/5 | Narrative amount |
| Revised 86e9a46 | 2/2 | 5/5 | None |

We revised the skill after seeing the first three conditions. Both questions concern one company. Retesting on the same questions checks known omissions. There was no holdout sample or control over search rankings, so these results cannot establish performance elsewhere.

## Repeat

Give the assistant only the [relevant question](../evals/swx-prompts.json) and instructions under test. Keep raw responses outside the repository. Transcribe percentages and CNY 10,000 amounts to two decimals. Use null only for explicit uncertainty and omit unanswered fields. legacy_pct excludes the targets in both years.

```json
{"annual":{"reported_pct":38.57,"residual_pct":null},"may":{"reported_pct":38.57,"disclosed_wan":1185.89,"recomputed_wan":1185.90,"residual_pct":8.07,"legacy_pct":null}}
```

Run `python3 -B evals/swx.py < /tmp/swx.json`. The checker compares seven fields. Manually review filing dates, permitted sources, denominators, calculations and explanations of discrepancies.
