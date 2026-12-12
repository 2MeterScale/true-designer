# true-designer

An agent skill (SKILL.md, the open Agent Skills format) for design work that people look at or tap: app screens, web pages, mockups, ads, posters, slides, thumbnails, dashboards, UI animation. It gives the agent a checkable process instead of taste-by-default, so results stop looking generic, cluttered or templated.

## Install

Copy or symlink the `true-designer` folder into the skills directory of your harness. Keep the real files in one place and link to them.

| Harness | Project | User |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex CLI | `.agents/skills/` | `~/.agents/skills/` |
| Gemini CLI | `.gemini/skills/` or `.agents/skills/` | `~/.gemini/skills/` or `~/.agents/skills/` |
| OpenCode, Goose | `.agents/skills/` (also `.claude/skills/`) | `~/.agents/skills/` |
| VS Code / Copilot | `.github/skills/` | `~/.copilot/skills/` |

Example: `ln -s "$PWD" ~/.claude/skills/true-designer`. If your harness has no skills, add one line to its always-on file (AGENTS.md or equivalent): "for design work, read `true-designer/SKILL.md` first". Tool-by-tool differences (reviewers, rendering): `references/harnesses.md`. The agent loads the skill when a task matches the description in `SKILL.md`.

## Contents

- `SKILL.md`: the entry point and the process (brief, research, layout, look, copy, review).
- `elements/`: twelve decision files (brief, research, content, layout, typography, color, imagery, interaction, motion, accessibility, copy, review). Each states what it decides, what it needs, what it hands over, how to tell it is done, and its rules, with sources.
- `references/rubric.md`: a scoring rubric built from sourced rules.
- `references/ios-native.md`: extra rules for native iOS and iPadOS (SwiftUI) work.
- `references/sources.md`: the bibliography for every rule.
- `references/harnesses.md`: how to do the capabilities named in the skill (reviewers, shell, rendering) in each agent harness.

## How it works

Design is split into twelve decisions. For each one the agent opens its element file, writes a short hand-over, and moves on. Every rule names its source (standards, research, canonical texts) and is marked by strength: platform and perception facts are hard, the rest are defaults that you may leave when the brief gives a reason. A review pass scores the result against the rubric and compares it side by side with references. The score measures compliance with sourced rules, not appeal; treat it as a floor.

The review step can use independent reviewers (sub-agents or fresh sessions), described there as one-line personas. They are optional; the skill works without them.

## License

MIT, see `LICENSE`. Third-party sources that were paraphrased are listed in `THIRD_PARTY.md`.

## 日本語

人が見る物、触る物（アプリ画面、Web、モック、広告、ポスター、スライド、サムネイル、ダッシュボード、UI の動き）をデザインする時のためのエージェント用スキル（Agent Skills 形式）です。「なんとなく」ではなく、確かめられる手順と、出どころのある規則で作らせます。

導入: フォルダを、お使いの道具のスキルの置き場（Claude Code なら `~/.claude/skills/`、Codex なら `~/.agents/skills/` など）にコピーするか symlink します。

仕組み: デザインを十二の決めに分け、決めごとに `elements/` のファイルを開いて、短い引き渡しを書いて進みます。規則は出どころを明記し、知覚とプラットフォームの事実だけを硬く、残りは「始めの既定」として、依頼に理由があれば外せます。最後に採点表と見比べで確かめます。点は規則への適合を測るもので、魅力は測りません。下限として使ってください。
