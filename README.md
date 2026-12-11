# true-designer

A Claude Code skill for design work that people look at or tap: app screens, web pages, mockups, ads, posters, slides, thumbnails, dashboards, UI animation. It gives the agent a checkable process instead of taste-by-default, so results stop looking generic, cluttered or templated.

## Install

Copy the folder into your skills directory.

- Personal: `cp -R true-designer ~/.claude/skills/true-designer`
- Per project: `cp -R true-designer <project>/.claude/skills/true-designer`

Claude loads it automatically when a task matches the description in `SKILL.md`.

## Contents

- `SKILL.md`: the entry point and the process (brief, research, layout, look, copy, review).
- `elements/`: twelve decision files (brief, research, content, layout, typography, color, imagery, interaction, motion, accessibility, copy, review). Each states what it decides, what it needs, what it hands over, how to tell it is done, and its rules, with sources.
- `references/rubric.md`: a scoring rubric built from sourced rules.
- `references/ios-native.md`: extra rules for native iOS and iPadOS (SwiftUI) work.
- `references/sources.md`: the bibliography for every rule.

## How it works

Design is split into twelve decisions. For each one the agent opens its element file, writes a short hand-over, and moves on. Every rule names its source (standards, research, canonical texts) and is marked by strength: platform and perception facts are hard, the rest are defaults that you may leave when the brief gives a reason. A review pass scores the result against the rubric and compares it side by side with references. The score measures compliance with sourced rules, not appeal; treat it as a floor.

Some review steps mention optional reviewer subagents named `design-reviewer-*`. They are not included; the skill works without them.

## License

MIT, see `LICENSE`. Third-party sources that were paraphrased are listed in `THIRD_PARTY.md`.

## 日本語

人が見る物、触る物（アプリ画面、Web、モック、広告、ポスター、スライド、サムネイル、ダッシュボード、UI の動き）をデザインする時の Claude Code 用スキルです。「なんとなく」ではなく、確かめられる手順と、出どころのある規則で作らせます。

導入: フォルダを `~/.claude/skills/` か、プロジェクトの `.claude/skills/` にコピーします。

仕組み: デザインを十二の決めに分け、決めごとに `elements/` のファイルを開いて、短い引き渡しを書いて進みます。規則は出どころを明記し、知覚とプラットフォームの事実だけを硬く、残りは「始めの既定」として、依頼に理由があれば外せます。最後に採点表と見比べで確かめます。点は規則への適合を測るもので、魅力は測りません。下限として使ってください。
