# Go What

**知道下一步该做什么，也知道什么时候应该停下。**

[English](README.md)

轻量、跨领域的 Agent 决策 Skill，无需额外脚本、数据库或 API Key。

## 安装

```sh
git clone https://github.com/yeqiana/go-what.git
```

将克隆目录复制到宿主的技能目录，保持目录名 go-what 和根目录 SKILL.md。

| 宿主 | 常见项目级路径 |
| --- | --- |
| Codex | .agents/skills/go-what/ |
| Claude Code | .claude/skills/go-what/ |
| 其他宿主 | 宿主配置的技能目录 |

全局路径以宿主当前文档为准。必要时重新加载宿主，确认技能已被发现。

## 使用

Codex 支持显式技能提及时输入 `$go-what`；Claude Code 暴露技能命令时输入 `/go-what`。也可以直接要求 Agent 使用 Go What。

支持自动技能选择的宿主可通过自然语言触发：

- 下一步做什么？
- 还有必要继续优化吗？
- 遇到阻塞，还有什么值得推进？
- 使用 Go What 判断下一步，并在已有授权内执行。

提供目标、当前成果和约束，或让 Agent 从可访问上下文恢复状态。询问建议不等于授权执行。

## 示例

以下为预期行为，并非实测评分结果。

| 场景 | 决策 |
| --- | --- |
| 文稿完成，史实未核查 | CONTINUE：核查关键史实 |
| 验收全部满足 | STOP：冻结版本 |
| 缺少必要权限且无独立任务 | WAIT：明确恢复条件 |
| 核心假设被证伪 | PIVOT：提出替代方向 |

## 工作机制与边界

恢复目标、证据与约束，检查授权及验收状态，比较最多五个可行行动的价值、成本、风险和可逆性，默认只选择一个行动。缺少关键上下文时先澄清。

简单问答、明确的连续执行指令不需要重新规划。不替代专业技能，不扩大授权，不承诺后台工作。

## 验证状态

V0.1.3 通过八项本地静态检查。包含 14 个基础用例、33 个泛化场景和离线评估执行器。GPT-6.2 Sol Low 探索性 A/B 实验完成 14/20 次回答，五组完整配对后停止。盲评与官方规范验证器检查未完成，尚不能证明优于原生模型。实验显式注入 Skill，未验证自动触发。

参见 [benchmark](benchmark/) 和 [SKILL.md](SKILL.md)。

许可证见 [LICENSE](LICENSE)。

## Minimal installation / 最小安装

Copy only SKILL.md and optionally agents/openai.yaml and LICENSE. / 仅需复制 SKILL.md，可选 agents/openai.yaml 与 LICENSE。
