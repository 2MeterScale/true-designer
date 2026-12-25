# Agent tools

The skill says what to do, not which tool does it. Three things depend on where you run.

**Pictures of pages.** `scripts/look.py` needs Python 3 and a Chromium-family browser that is already installed (Chrome, Edge, Brave, Chromium, or the one Playwright downloads). Any other way to take a picture at a given size works as well. Two traps: a headless window may refuse to be narrower than 500 px and lay the page out wide while the picture still has the size you asked for (check `window.innerWidth` in the page), and pictures that load on scrolling stay empty until you scroll. Then open the picture and look at it; a tool that cannot see pictures has to hand them to somebody who can, and say so.

**Strangers.** A reader is a stranger only when nothing of yours is in its context. Sub-agents often inherit the project's instructions and memory files, and then they already know what you hope to hear. Best is a session of its own in an empty folder with only the pictures in it (Claude Code: `claude -p --setting-sources project,local` there; whoever owns the machine has to be content with that). Otherwise an ordinary sub-agent: end its errand with the question which notes about good design it had been given, and count its praise for little. In both cases give it the person and the errand in a line or two, and let the file names say nothing (`lineup --blind` saves them as `A.png`, `B.png`). Ready-made reader agents called `design-reviewer-...` serve for the person, with the same question at the end.

**What a trial costs.** Seven makers and readers took about 1.1 million tokens: in a project with long notes and many tools every fresh agent began at about 76,000 before it had seen anything (a clean session at about 22,000). Do it rarely, and small.

**Everything else** is in the table. If a row says "not available", do the step yourself, in order, in the main thread.

| Capability | Claude Code | Codex CLI | Gemini CLI | OpenCode | Cursor | Copilot / VS Code | Goose | Amp |
|---|---|---|---|---|---|---|---|---|
| Skill location | `.claude/skills/` | `.agents/skills/` | `.gemini/skills/` or `.agents/skills/` | `.opencode/skills/`, `.claude/skills/`, `.agents/skills/` | `.cursor/skills/` | `.github/skills/` | `.agents/skills/` | unverified |
| Invoke by hand | `/name` | `$name` or `/skills` | ask by name (`activate_skill`) | ask by name | unverified | `/name` | unverified | unverified |
| Read a file | Read | shell / file tool | file tool | read tool | file tool | file tool | developer tools | unverified |
| Run a shell command | Bash | shell | shell tool | bash tool | terminal | terminal tool | shell | unverified |
| Run a shell command in the background | Bash `run_in_background` | unverified | unverified | unverified | unverified | unverified | unverified | unverified |
| Spawn a sub-agent | Agent tool; `.claude/agents/*.md` | ask "spawn an agent"; `.codex/agents/*.toml` | `.gemini/agents/*.md` | `subagent` tool; `.opencode/agents/*.md` | `.cursor/agents/` (unverified) | skill `context: fork` (experimental) | unverified | unverified |
| Several sub-agents in parallel | several Agent calls in one message | yes; cap `agents.max_concurrent_threads_per_session` | unverified | child sessions run in background | unverified | not available (unverified) | unverified | unverified |
| Message a running agent | SendMessage | steer by asking; `/subagents` | not available | unverified | unverified | not available | unverified | unverified |
| Cheap model for mechanical jobs | `model: haiku` | `model` in agent TOML | `model:` in agent file | `model: provider/model` | unverified | unverified | unverified | unverified |
| Strong model for design and hard causes | `model: opus` | `model`, `model_reasoning_effort` | `model:` | `model: provider/model#high` | unverified | unverified | unverified | unverified |
| Persistent memory file | CLAUDE.md and memory dir | AGENTS.md | GEMINI.md | AGENTS.md | rules / AGENTS.md | `.github/copilot-instructions.md` / AGENTS.md | unverified | AGENTS.md |
| Scheduled or periodic wake-up | `/loop`, `schedule` | not available (use OS cron + CLI) | not available (use OS cron + CLI) | not available (use OS cron + CLI) | unverified | unverified | unverified | unverified |
| Ask the user a question | AskUserQuestion | plain message | plain message | plain message | plain message | plain message | plain message | plain message |
| Keep a checklist | TodoWrite | plan tool | unverified | todo tool | unverified | unverified | unverified | unverified |

Cells marked unverified in this template were not confirmed from primary sources on 2026-12-12; confirm before relying on them, and replace with the exact value or "not available".

## Fallback when the harness has no skills
1. Add to the always-on file (AGENTS.md or equivalent): "For <task>, read `<path>/SKILL.md` first."
2. Or paste the SKILL.md body into the rules file or first message.
3. Read `references/` files on demand from disk; if the harness cannot read disk, paste only the one needed.

## Fallback when a capability is "not available"
- Sub-agent: do the job in the main thread, then re-read the result as a reviewer would.
- Parallel: run one after another, smallest first.
- Message a running agent: end each hand-off with a final report; start a new agent for follow-ups.
- Model choice: use the one model you have; shorten the step instead.
- Wake-up: ask the user to re-run, or use OS cron.
