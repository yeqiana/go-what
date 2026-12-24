# Go What

**Know what to do next — and when to stop.**

A lightweight Agent Skill for choosing the next valuable action across work, research, learning and creative projects. [中文指南](README.zh-CN.md)

## Installation

Choose the command for your host:

```bash
# Codex
git clone https://github.com/yeqiana/go-what.git ~/.agents/skills/go-what
# Claude Code
git clone https://github.com/yeqiana/go-what.git ~/.claude/skills/go-what
```

For project-scoped installation use the corresponding project-relative skill directory. Other hosts may use different paths. Keep the folder name `go-what` and `SKILL.md` inside it. Reload the host if discovery fails.

## Usage

In Codex use the skill picker or `$go-what` where supported; in Claude Code use `/go-what` where supported. Or ask naturally: “What should I do next?” Automatic activation depends on the host. Supply the goal, progress, constraints and evidence if missing from the conversation. Advice does not authorize execution; explicitly request execution when needed.

| Example | Expected direction |
|---|---|
| Unit tests pass. What next? | CONTINUE: integration validation |
| Report meets all criteria. Polish again? | STOP: freeze the version |
| Draft ready but facts unchecked. Next? | CONTINUE: fact-check |
| External feedback required; no independent work remains | WAIT: identify resume condition |
| Evidence disproves our core assumption | PIVOT: propose an alternative |

Examples are illustrative, not measured outputs.

## How it works

Recover state, check evidence and authorization, compare up to five candidate actions, and recommend one next step with a reason and observable completion condition. CONTINUE advances the goal; WAIT identifies prerequisites; PIVOT changes direction based on evidence; STOP ends low-value or completed work while disclosing remaining gaps. Missing essential context prompts clarification. Simple questions and clear execution requests bypass the workflow unless a material blocker appears.

## Requirements and limits

No additional scripts, database, API keys or network dependencies are required by the skill itself. The host supplies model access and tools. The skill does not grant permissions, guarantee activation or run an autonomous loop.

## Validation

V0.1.2: static checks passed; 14 basic cases and 30 generalized benchmark scenarios. An exploratory GPT-6.2 Sol Low A/B run stopped after 14/20 responses, with five complete pairs observed. Blind scoring was not completed; account routing was not fully verified. No performance advantage is claimed. See `tests/cases.json`, `benchmark/README.md` and `benchmark/RUNNER.md`. The runner is optional for everyday use.

## License

See [LICENSE](LICENSE).
