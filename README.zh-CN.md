# Go What

**知道下一步该做什么，也知道什么时候应该停下。**

[English](README.md)

轻量跨领域决策 Skill，帮助 AI 在方向不明、遇到阻塞或接近完成时选择最有价值的下一步，而非无休止地推进。

## 安装

在项目根目录执行（Codex）：

```sh
git clone https://github.com/yeqiana/go-what.git .agents/skills/go-what
```

Claude Code 可使用 `.claude/skills/go-what` 作为目标路径。其他宿主请参考其 Agent Skills 文档。保持目录名 go-what，确保其中存在 SKILL.md。无需额外脚本、数据库或 API Key。

## 使用

直接询问“下一步做什么？”“还有必要继续优化吗？”“遇到阻塞怎么办？”。也可以在支持显式调用的宿主中选择 go-what，例如 Codex 的 `$go-what` 或 Claude Code 支持时的 `/go-what`。自动触发取决于宿主。必要时补充目标、已完成成果、约束和验收条件。询问建议不等于授权执行。

| 场景 | 预期决策 |
|---|---|
| 单测通过但集成未验证 | CONTINUE：验证集成链路 |
| 报告满足全部验收条件 | STOP：冻结版本 |
| 缺少必要外部权限 | WAIT：明确恢复条件 |
| 核心需求假设被证伪 | PIVOT：验证替代方向 |
| 文稿完成但史实未核查 | CONTINUE：先核查史实 |

以上为示例而非实测输出。

## 决策机制

恢复任务状态，核查证据与授权，比较最多五个可行行动，默认只推荐一个。综合目标贡献、解锁价值、信息价值、成本、风险、可逆性和时机。

- CONTINUE：选择有价值的行动。
- WAIT：说明阻塞和恢复条件。
- PIVOT：依据证据调整方向。
- STOP：目标达成或继续投入不划算，明确剩余差距。

关键信息不足时先澄清。简单问答和明确的常规连续执行指令直接处理，除非出现新的风险或阻塞。不可逆操作、额外费用和重大方向变化需要确认。

## 验证状态

V0.1.2 通过八项本地静态检查，未运行官方验证器。基础用例 14 个，扩展合成场景 30 个，见 tests/cases.json 和 benchmark/datasets/real-world.json。离线执行器见 benchmark/RUNNER.md。GPT-6.2 Sol Low 探索性实验完成 14/20 次调用、五组完整配对后停止；尚未完成盲评，账号路由未完全核实，不宣称优于原生模型。

## 许可证

见 [LICENSE](LICENSE)。
