# Typography: English and Japanese

| | |
|---|---|
| Decides | The type families and their roles, the size set, and how English and Japanese text is set |
| Needs | The chosen structure; the final copy; the platform's text sizes (`interaction.md`, platform table) |
| Hands over | The type scale: each level's family, size, weight and line height, and where each level is used |
| Done when | About three sizes in the content, about two families with fixed roles, and Japanese text passes J1-J7 with no typed spaces |

## Rules

### Both languages

| # | Rule (checkable) | Source |
|---|---|---|
| T1 | Want: a hierarchy the eye reads at once. Start with a small set of related sizes, about 3 per screen counted in the content (system chrome excluded), headings only as much larger as needed, and as few heading levels as the structure needs (usually 2, rarely 3). Leave the counts when the brief or the references give a reason. | Bringhurst 3.1.1 [S]; Butterick, Headings [P]; NN/g Visual Hierarchy [P] |
| T2 | Want: the stressed word stands out because little else does. Start with one channel per emphasis (bold or italic, not both) used sparingly, bold in sans serif. In Japanese use emphasis dots, a gothic switch, color or brackets, since the typographic tradition has no italic (JLReq). Leave it when the genre's own voice stacks emphasis. | Butterick [P]; JLReq 3.3.9 [P] |
| T10 | Want: the heading is read first, unmediated. Start with no explanatory micro-label above a heading (a small tag or kicker that only restates the section). Keep one when it carries information the heading cannot (a date, a category the reader filters by). | frontend-design 1.1.1, avoid unneeded kickers [P, practitioner]; T2, E5 |
| T3 | Want: characters that must line up, line up. Start with monospace for code and data that must align by character; leave it when the brief's genre uses monospace as its voice. | Butterick [P] |
| T4 | Tabular figures (`font-variant-numeric: tabular-nums`) in tables, columns of prices, timers and changing counters. Proportional figures in running text. | OpenType `tnum` spec [P]; Butterick [P] |
| T5 | Want: headings read as one unit and body text ends without a stranded word. Start with headings unhyphenated, kept with the text that follows and balanced (`text-wrap: balance`), and body text with `text-wrap: pretty`; leave it when a measure or a language makes another break better. | Butterick [P]; MDN `text-wrap` [P] |
| T6 | Layout survives user text spacing: line-height 1.5, paragraph spacing 2x, letter spacing 0.12em, word spacing 0.16em. Text boxes grow with their text instead of clipping it. | WCAG 2.2 SC 1.4.12 [P] |
| T7 | Want: even word spacing and a clean left edge. Start with left-aligned body text on screens; justify when the layout engine handles it (Japanese solid setting does, see J1). | WCAG 2.2 SC 1.4.8 [P] |
| T8 | Want: a voice that stays one voice. Start with about two families per piece, each with one role (for example display and text), switching family between roles and not inside a line, label or paragraph; leave it when the brief or the references mix on purpose (a logotype set into a line). | Butterick, Mixing fonts [P] |
| T9 | Small UI text, labels, prices and data use the clearest family available; in Japanese UI that is usually a gothic (sans). In blind tests human raters called a gothic easier to read and objected to a serif used for one element only. | Butterick [P]; small blind test (two raters, no external source) |

### English

| # | Rule (checkable) | Source |
|---|---|---|
| E1 | Body measure 45-75 characters including spaces, about 66 ideal; 40-50 in multi-column layouts. Over 80 is where WCAG 1.4.8 stops (limit kept). | Bringhurst 2.1.2 [S]; Butterick [P]; WCAG SC 1.4.8 [P] |
| E2 | Line spacing 120-145% of the type size for body text. | Butterick [P] |
| E3 | Body size 15-25 px on the web, 10-12 pt in print; on iOS follow Dynamic Type (body 17 pt). | Butterick [P]; Apple HIG Typography [P] |
| E4 | Want: capitals that do not crowd and lowercase that stays tight. Start with capitals and small caps letter-spaced 5-12%, lowercase body text unspaced, all caps kept under one line, and real small caps rather than scaled-down capitals; leave it when the typeface's own design or the references say otherwise. | Bringhurst 2.1.6, 3.2.2 [S]; Butterick [P] |
| E5 | Want: headings that read as words. Start with headings in sentence or title case, not underlined, left-aligned; leave it when the references centre or capitalise for a reason. | Butterick [P] |

Research note: longer lines can be read faster on screen, but people prefer moderate lengths (Dyson 2004, Behaviour & IT 23(6)) [P]. Use E1 for comfort; do not claim shorter lines read faster.

### Japanese

| # | Rule (checkable) | Source |
|---|---|---|
| J1 | Want: an even grain in running text. Start with body text set solid (ベタ組): `letter-spacing: 0`, without `palt`, and keep tightened or proportional setting (`palt`, 詰め組) for headings, display and advertising; leave it when the references set body text differently. | JLReq 2.1.3 [P] |
| J2 | Line length at most about 40 characters horizontally. On screens about 30-35 is comfortable; not under about 10. | JLReq 2.4 [P]; WCAG SC 1.4.8 (40 if CJK) [P]; jlreq-d [D] |
| J3 | Line gap 50-100% of the character size (CSS line-height 1.5-2.0). Match it to line length: 35+ characters about 2.0, about 30 characters 1.75, 20 or fewer 1.5, headings and captions about 1.25-1.33. Japanese needs more line gap than Latin text. | JLReq 2.4 [P]; jlreq-d [D] |
| J4 | Between kana/kanji and Latin letters or numerals, a quarter-em gap made by the layout engine (`text-autospace`), never a typed space. | JLReq 3.2.4, 3.2.6 [P]; CSS Text 4 [P] |
| J5 | No typed half-width or full-width spaces inside running Japanese text, whether as punctuation, as a comma substitute or as an indent. | 公用文作成の考え方 2022 and くぎり符号の使ひ方 1946 define 、 as the comma [P]; jlreq-d on U+3000 indents [D] |
| J6 | Line breaking follows kinsoku (law): no closing brackets, 、。, small kana or ー at line start; no opening bracket at line end; …… and digit strings are not split. Use `line-break: strict`. Want: headings that read in phrases. Start by breaking at phrase boundaries (`word-break: auto-phrase` with `lang="ja"`, or manual breaks) so no line holds a single character or a lone particle. | JLReq 3.1.7-3.1.10 [P]; CSS Text 4 [P] |
| J7 | Use 、。 throughout, or ，。 consistently in horizontal text; pick one pair per piece, as mixing reads as a slip. Half-width digits for data and amounts, consistent within one piece. | 公用文作成の考え方 2022 [P] |

読点 and copy rules (K, W) are in `copy.md`.

Source marks ([P], [S], [U], [D], [?]) and full citations: `references/sources.md`.
