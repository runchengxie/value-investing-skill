# 价值投资研究 Skill

[English](README.md)

企业增长有多少来自并购？股东每年能取走多少现金，同时维持企业的竞争力？这份[研究指令](skills/value-investing/SKILL.md)让 AI 从长期股东的角度查阅公告、核对财务口径并估算企业价值。

## 使用方法

将整个 `skills/value-investing` 目录复制到所用工具的技能目录，或在新对话中把 SKILL.md 的内容作为指令提供给模型。指令用中文编写，默认跟随提问语言。请提供财报，或使用能访问原始披露的助手。

- `$value-investing 微软` 默认展开完整研究。
- `$value-investing 苹果 快筛` 先判断最值得深挖的问题。
- `剔除并购后销售费用涨了多少？` 沿用上一轮标的，只回答追问。

## 检验回答

[三未信安案例](docs/swx.zh-CN.md)比较无指令、原版和两次迭代，检验模型能否区分报表增长与剔除并表影响后的增长。

[原版 buffett 指令](baseline/buffett.zh-CN.md)和初版 a210af0 在三道历史财报短题上打平。[评测说明](docs/evaluation.zh-CN.md)列出计算过程和局限。使用 Python 3.11 或以上版本运行离线评分程序测试。

```sh
python3 -B -m unittest discover -s evals -v
```

本项目不提供行情数据或交易接口。重要结论请回到原始披露核实。[MIT 许可证](LICENSE)。
