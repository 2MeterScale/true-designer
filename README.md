# true-designer

An agent skill (SKILL.md, the open Agent Skills format) for anything people look at or tap: web pages, app screens, ads, posters, slides, thumbnails, dashboards, forms, UI animation. In English and Japanese.

It teaches an agent to look before it measures. The earlier version was a set of sourced rules with a score. A page that passed every one of them was called dowdy by the client who had asked for it. What mended that page was looking: at the best of its kind on one sheet with ours in the middle, one picture given the whole screen, things taken away three times. That is now the skill. The measuring comes last and says only that nothing is broken.

## Install

Copy or symlink the `true-designer` folder into the skills directory of your agent tool. Keep the real files in one place and link to them.

Tested in Claude Code. The other tools in this table read the same format; their paths were checked against each tool's docs, not run.

| Tool | Project | User |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex CLI | `.agents/skills/` | `~/.agents/skills/` |
| Gemini CLI | `.gemini/skills/` or `.agents/skills/` | `~/.gemini/skills/` or `~/.agents/skills/` |
| OpenCode, Goose | `.agents/skills/` (also `.claude/skills/`) | `~/.agents/skills/` |
| VS Code / Copilot | `.github/skills/` | `~/.copilot/skills/` |

Example: `ln -s "$PWD" ~/.claude/skills/true-designer`. If your tool has no skills, add one line to its always-on file (AGENTS.md or equivalent): "for design work, read `true-designer/SKILL.md` first".

It needs a way to turn a page into a picture and an agent that can see pictures. The script uses Python 3 and a Chromium-family browser you already have; it installs nothing.

## What is in it

- `SKILL.md`: the work. Two questions first (one screen or a whole house? what is this screen for?), then: stand beside the best, one thing, take away until it breaks, make doses, split the cause, the floor. And what to hand over so that somebody else can judge.
- `references/`: `pictures.md` (the longest: choosing, cutting, light, colour, posters), `house.md` (more than one screen), `type.md` (English and Japanese setting), `words.md`, `use.md` (forms, dashboards, apps), `motion.md`, `ios-native.md`, `floor.md` (the measuring), `harnesses.md` (agent tools), `sources.md`.
- `scripts/look.py`: puts the first screens of any pages on one sheet, yours among them, by name or blind; a contact sheet of photographs; and the measuring (contrast against the real pixels, sizes, targets, overflow, Japanese setting).

## What it was tried on

An invented bakery, one brief, eight openly licensed photographs of mixed quality, one mid-sized model as maker and as reader. Most readers had notes about good design in their context and said so. Their praise counts for little here; what they said against the new version counts in full.

- **Front page, the version before against this one, two tries each.** Both old pages gave the screen to the loudest photograph, with a dark slab and a bar of bold buttons under it. Both new ones took the better photograph and set nothing bold. Three readers, shown them unmarked among three real bakeries, put both new first screens above both old ones and called only the old ones cheap. A reader without any notes put one of the new ones first of six, the other five being real bakeries.
- **Where the new version lost.** Too safe, asleep in the second half, the loaf cut too close. For the whole page one reader put an old one, its prices beside small pictures, above a new one. After the text had been mended, a further page got a line of its own and a better cut, and three readers of three still preferred the first new page: the paper had turned cold, the telephone number came back on five screens of six, an apology opened a screen. And none of the six front pages, old or new, got away from the look of the trade: all wear a Mincho, on cream, white or black. The text now says so. It starts from what only this client has, takes the colour from one of their things, and gives letter heights for posters. None of these last mends has been tried.
- **An order book for the shop.** All customers and all numbers fitted on one screen, against seven of nine before. Two of three readers would rather use it daily and all three found it pleasanter, but all three missed the count of who was left and the list of who had been served.
- **A poster.** Six readers of six would rather go to the market on the new posters and called the old one a supermarket leaflet. All six also read the old one faster from a distance. That is still the weakest part.

No person outside has judged these yet.

## Nearby tools

- pbakaus/impeccable (4.13.20) has 24 commands and a detector of 63 rules that runs without a model. It finds what is wrong with a page. true-designer spends its words on what comes before: the picture, the one thing, how much. They go together well.
- Leonxlnx/taste-skill builds company websites, with scripts that need Node 22+ and a Chrome-family browser. true-designer is for any kind of screen or sheet and brings no look of its own.

## License

MIT, see `LICENSE`. Other people's work that was paraphrased is listed in `THIRD_PARTY.md`.

## 日本語

人が見る物、触る物（Web、アプリの画面、広告、ポスター、スライド、サムネイル、管理画面、フォーム、UI の動き）をデザインする時の、エージェント用スキル（Agent Skills 形式）です。英語でも日本語でも使えます。

**測る前に見る**ためのスキルです。前の版は、出どころのある規則と採点表でした。全部の規則を通った頁が、頼んだ人に「なんかダサい」と言われました。直したのは、見る事でした。同じ種類の一番良い頁を一枚に並べて、その真ん中に自分の頁を置く。写真一枚に画面を渡す。三度減らす。それを手順にしました。測るのは最後で、分かるのは「壊れていない」事だけです。

**導入:** フォルダを、お使いの道具のスキルの置き場（Claude Code なら `~/.claude/skills/`、Codex なら `~/.agents/skills/` など、上の表）にコピーするか symlink します。

**要る物:** 頁を絵にする手段と、絵を見られるエージェント。同梱の台本は Python 3 と、入っている Chromium 系のブラウザだけで動きます。何も入れません。

**中身:** `SKILL.md`（手順）、`references/`（写真、家の骨、文字、言葉、道具の画面、動き、iOS、床の測り）、`scripts/look.py`（良い頁と並べた一枚を作る、写真の一覧を作る、床を測る）。

**試した事:** 作り話のパン屋で、前の版と比べました。入口の頁は、読み手の AI 三人が三人とも、新しい方の最初の画面を上に置きました。ただし三人の手元には良いデザインの覚え書きが在ったので、重くは見ていません。負けた所も在ります。初めの版は無難すぎて、後半が眠い。文を直して作った頁は、直す前の文で作った頁に、三人とも負けと言いました（紙の白が冷たい、電話番号が何度も出る、いきなり謝る）。六つの頁は前の版も新しい版も見出しが明朝で、どこの店でも通る顔のままでした。訳は文に戻しました（その店にしか無い物から始める、色は店の物から取る、ポスターの字の高さ）。それを試すのはまだです。ポスターは、遠くからの読み取りで、六人とも前の版の方が速いと言いました。人の目での評も、まだです。
