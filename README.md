# Go What

**Know what to do next — and when to stop.**

[简体中文](README.zh-CN.md)

A lightweight, cross-domain Agent Skill for choosing the next valuable action when a task is uncertain, blocked, or approaching completion. Not an autonomous execution loop.

## Quick start

From your project root (Codex):

```sh
git clone https://github.com/yeqiana/go-what.git .agents/skills/go-what
```

For Claude Code, use `.claude/skills/go-what` as the destination. For other hosts, consult their Agent Skills documentation. Keep the folder name go-what and ensure it contains SKILL.md. No additional scripts, database or API key are required by the skill itself.

## Usage

Ask naturally: "What should I do next?", "Is this worth continuing?", or "We are blocked; what now?" Where supported, explicitly invoke go-what, e.g. `$go-what` in Codex or `/go-what` in Claude Code. Automatic invocation depends on the host. Provide goals, verified results, constraints and acceptance criteria if missing. Asking for advice does not authorize execution.

| Situation | Expected decision |
|---|---|
| Unit tests pass but integration is unverified | CONTINUE: verify integration |
| Report meets all acceptance criteria | STOP: freeze the report |
| Essential external permission is missing | WAIT: identify resumption conditions |
| Research disproves the core assumption | PIVOT: validate an alternative |
| Draft is ready but historical facts are unchecked | CONTINUE: verify facts |

Illustrative examples, not measured outputs.

## How it works

Restore task state, check evidence and authorization, compare up to five feasible actions, and normally recommend one. Consider goal contribution, unlocking value, information gain, cost, risk, reversibility and timing.

- CONTINUE: choose a valuable action.
- WAIT: identify blockers and resumption conditions.
- PIVOT: change direction based on evidence.
- STOP: finish when the goal is met or further effort is not worthwhile; disclose remaining gaps.

Clarify missing critical information. Bypass simple questions and explicit routine continuation unless new risks or blockers emerge. Destructive actions, extra costs and major changes require confirmation.

## Validation

V0.1.2 passed eight local static checks; the official validator was not run. There are 14 basic cases and 30 synthetic scenarios in tests/cases.json and benchmark/datasets/real-world.json. See benchmark/RUNNER.md for the offline runner. An exploratory GPT-6.2 Sol Low pilot stopped after 14/20 calls, with five complete pairs. Blind scoring and account routing verification remain incomplete. No superiority claim is made.

## License

See [LICENSE](LICENSE).
