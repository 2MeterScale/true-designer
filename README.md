# true-designer

An agent skill (SKILL.md, the open Agent Skills format) for design work that people look at or tap: app screens, web pages, mockups, ads, posters, slides, thumbnails, dashboards, UI animation. It gives the agent a checkable process instead of taste-by-default, so results stop looking generic, cluttered or templated.

## Install

Copy or symlink the `true-designer` folder into the skills directory of your harness. Keep the real files in one place and link to them.

Tested in Claude Code. The other tools in this table read the same format; their paths were checked against each tool's docs, not run.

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

## Questions and answers

**Who is it for?**
Someone who asks an AI agent for a screen, web page, poster, slide, ad or dashboard, and wants the result to stop looking generic, cluttered or templated. It works in English and Japanese.

**What do I need first, and what does it cost?**
A tool that reads SKILL.md, plus a way to render the design to an image at real size (a headless browser such as Playwright or Chrome, or another image renderer). Tested in Claude Code; other tools in the table are format-supported (paths checked against their docs). The skill is plain text with no scripts, but it does need a way to render HTML or the design to an image at real size (any headless browser); that is stated in its `compatibility` line. Independent reviewers (sub-agents) are optional. No paid service besides the agent tool you already use. MIT-licensed.

**How is it different from nearby tools?**
- pbakaus/impeccable ships a set of commands (`critique`, `audit`, `polish` and others) and a detector of 62 rules that runs without an LLM. true-designer ships text only: twelve decision files and a rubric in which every rule names its source.
- Leonxlnx/taste-skill is written for building company websites, with scripts that need Node 22+ and a Chrome-family browser. true-designer is not limited to websites (posters, slides, ads, UI animation) and has no scripts.

**What does a session look like?**
You ask: "Design a poster." The agent writes a brief, a content list and the copy, compares three layout alternatives, builds on one set of tokens, renders the poster at its real size, and scores it against the rubric. The score measures compliance with sourced rules, not appeal; treat it as a floor.

## License

MIT, see `LICENSE`. Third-party sources that were paraphrased are listed in `THIRD_PARTY.md`.

## 日本語

人が見る物、触る物（アプリ画面、Web、モック、広告、ポスター、スライド、サムネイル、ダッシュボード、UI の動き）をデザインする時のためのエージェント用スキル（Agent Skills 形式）です。「なんとなく」ではなく、確かめられる手順と、出どころのある規則で作らせます。

導入: フォルダを、お使いの道具のスキルの置き場（Claude Code なら `~/.claude/skills/`、Codex なら `~/.agents/skills/` など）にコピーするか symlink します。

仕組み: デザインを十二の決めに分け、決めごとに `elements/` のファイルを開いて、短い引き渡しを書いて進みます。規則は出どころを明記し、知覚とプラットフォームの事実だけを硬く、残りは「始めの既定」として、依頼に理由があれば外せます。最後に採点表と見比べで確かめます。点は規則への適合を測るもので、魅力は測りません。下限として使ってください。

### よくある質問

- **誰のため?** AI に画面、Web ページ、ポスター、スライド、広告、ダッシュボードを作らせ、ありきたり、ごちゃごちゃ、テンプレっぽい出来を避けたい人。英語でも日本語でも使えます。
- **要る物、お金は?** SKILL.md を読む道具と、デザインを実寸の画像にする手段（Playwright や Chrome などのヘッドレスブラウザ、ほかの画像の描き出し）。Claude Code で試しています。Install の表の他の道具は、形式は対応で、置き場は各道具の文書で確かめました（動かしてはいません）。文章だけでスクリプトはありませんが、HTML やデザインを実寸の画像にする手段（ヘッドレスブラウザなら何でも可）は要ります。使っているエージェント自体の料金のほかに、有料のサービスは出てきません。MIT ライセンス。
- **似た物との違い:** pbakaus/impeccable は命令の一式と、LLM を使わない 62 の規則の検出器を持ちます。true-designer は文章だけで、十二の決めごとと、出どころを書いた採点表です。Leonxlnx/taste-skill は会社の Web サイト作りが対象で、Node 22 以上とブラウザが要ります。
- **例:** 「ポスターを作って」と頼むと、依頼文、内容、コピーを書き、配置案を三つ比べ、実寸で描いて、採点表で確かめます。点は魅力ではなく規則への適合を測ります。
