# Go What

**Know what to do next — and when to stop.**

[简体中文](README.zh-CN.md)

A lightweight, cross-domain Agent Skill for choosing the next valuable action. No additional scripts, database or API key required.

## Quick start

```sh
git clone https://github.com/yeqiana/go-what.git
```

Copy the cloned directory into your host's skill directory, keeping the name go-what and SKILL.md at its root.

| Host | Typical project-local destination |
| --- | --- |
| Codex | .agents/skills/go-what/ |
| Claude Code | .claude/skills/go-what/ |
| Other hosts | Configured skill directory |

Consult current host documentation for personal installation. Reload the host if necessary and verify skill discovery.

## Usage

In Codex, mention `$go-what` when explicit skill mentions are supported. In Claude Code, try `/go-what` when exposed as a command. Otherwise ask the agent to use Go What by name.

Natural language can trigger the skill on hosts supporting automatic skill selection:

- What should I do next?
- Is another optimization round worthwhile?
- We are blocked. What useful work remains?
- Use Go What to choose and execute the next action within existing permissions.

Provide the goal, evidence and constraints, or let the agent recover them from accessible context. Asking for advice does not authorize execution.

## Examples

Illustrative expected behavior, not measured benchmark outputs.

| Situation | Decision |
| --- | --- |
| Draft finished, facts unchecked | CONTINUE: verify key facts |
| Acceptance criteria satisfied | STOP: freeze the result |
| Required permission missing, no independent work | WAIT: identify the resumption condition |
| Core assumption disproved | PIVOT: propose an alternative |

## How it works

Recover goals, evidence and constraints; check authorization and completion; compare up to five feasible actions by value, cost, risk and reversibility. Select one action by default. Ask a focused question when essential context is missing.

Do not replan simple questions or clear execution instructions. Go What does not replace specialist skills, expand permissions or promise background work.

## Validation

V0.1.3 passed eight local static checks. The repository includes 14 basic cases, 30 generalized scenarios and an offline evaluation runner. An exploratory GPT-6.2 Sol Low A/B run stopped after 14 of 20 planned responses, including five complete pairs. Blind scoring and official specification validation remain incomplete. Superiority over the baseline has not been established. Explicit skill injection was tested, not automatic triggering.

See [benchmark](benchmark/) and [SKILL.md](SKILL.md).

## License

See [LICENSE](LICENSE).

## Minimal installation / 最小安装

Copy only SKILL.md and optionally agents/openai.yaml and LICENSE. / 仅需复制 SKILL.md，可选 agents/openai.yaml 与 LICENSE。
