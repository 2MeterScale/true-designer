# Copy: every word

| | |
|---|---|
| Decides | Every word the audience reads: headline, labels, body, conditions |
| Needs | The brief; the kept elements from `content.md`; copy the client supplied |
| Hands over | The final text for each kept element, with anything you wrote labelled as a candidate; then the list of invented specifics |
| Done when | The headline names the thing, client copy is unchanged, every 読点 follows K1-K5, and every invented specific is on the placeholder list |

## How

- Start from the client's copy and keep it verbatim (W3).
- Write the headline so it names the thing (W1, H5).
- Invented specifics (names, prices, commands, data) are placeholders too, and your report lists them.
- Write the year and the conditions (tax, cancellation, refunds, limits) now. The attack pass in `review.md` reads every line the worst way.

## Rules

| # | Rule (checkable) | Source |
|---|---|---|
| W1 | Headlines and labels are specific and plain, front-load the key words, start without puns or teasers. The headline names the thing (what it is, and where or when if that is the point). A witty line may sit beside it; leave the plain headline when the brief wants intrigue and the references do the same. | NN/g Microcontent [P]; a small blind test: raters chose the poster whose title said what and where over the witty one |
| W2 | One sentence carries one idea. When a sentence needs several commas to be clear, split it. | 公用文作成の考え方 2022 (long sentences) [P] |
| W3 | When the client or user supplies copy, use it verbatim. Anything you wrote is labelled as a candidate. | Professional practice; no external source. Kept because changing client copy is outside a designer's authority. |
| W4 | Want: the person trusts that one action is one thing. Start by giving the same action the same name across a flow: the button, the confirmation and the later notice use one word (not Save, then Stored, then Done). Change it only when the meaning really changes. | frontend-design 1.1.1, copy guidance [P, practitioner]; Nielsen heuristic 4, consistency and standards [P] |
| H5 | Headlines are specific and front-load the key words. Start without puns or teasers; leave it when the brief and the references play on words. | NN/g Microcontent [P, practitioner] |

## Voice: a person on the user's side

Source: Ada SwiftUI design skill, rule 9 [P, practitioner]; commit and licence in `references/sources.md`. Who writes what: for authored copy (headlines, descriptions, a product's own voice) the designer drafts candidates in this voice, labels each as a candidate (W3), and the client decides. Interface strings (buttons, settings, system notices) the designer writes directly in this voice. A draft that can be accepted with small edits is the goal: a better candidate lowers the client's work. Each rule gives a default to start from; leave it when the brief or the references give a reason.

| # | Rule (checkable) | Source |
|---|---|---|
| V1 | Want: the line reads as someone talking. Start with a sentence that folds the data in ("Sunset in 9 hours, 27 minutes") rather than a "Label: value" pair. Keep label and value when the screen is a table the person scans. | Ada rule 9 [P, practitioner]; W1 |
| V2 | Want: the person feels helped, not graded. Start by encouraging and never judging; do not show a shortfall as a count ("3 missed", "12 days behind"). Say what is possible next, or what went well. | Ada rule 9 [P, practitioner] |
| V3 | Want: the words earn their place. Start with no greeting header, no filler and no emoji in UI copy. A greeting stays when the brief makes it part of the product's voice. | Ada rule 9 [P, practitioner]; W2 |
| V4 | Want: one idea is stressed. Start by bolding only the one word that carries the meaning, and only once per sentence (T2). | Ada rule 9 [P, practitioner]; T2 |
| V5 | Japanese: short sentences (W2), few 読点 (K1-K5), plain words over formal or loan words, no typed spaces (J5). The same stance applies: data folded into the sentence, encouraging, never grading. | Ada rule 9 [P, practitioner]; 公用文作成の考え方 2022 [P]; K1-K5, J5 |

## 読点 (Japanese comma)

読点 serves syntax and prevents misreading. Its position can change meaning (公用文作成の考え方, Ⅲ). Place it by these rules, and when a comma alone cannot make the meaning clear, rewrite the sentence.

| # | Place 、 here | Source |
|---|---|---|
| K1 | At a mid-sentence break between clauses (中止): 父も喜び、母も喜んだ。 | くぎり符号の使ひ方 1946 [P] |
| K2 | After conjunctions, interjections and はい／いいえ, and around an adverbial phrase that the sentence could skip: しかし、… | くぎり符号の使ひ方 1946 [P] |
| K3 | At the boundary between two or more long modifiers of the same word. | 本多勝一『日本語の作文技術』原則1 [S]; 1946 rule on stacked adjectival phrases [P] |
| K4 | After a short modifier placed before a long one (inverted order). Better still, reorder: long modifiers first, short ones last, and the comma becomes unnecessary. | 本多 原則2 [S] |
| K5 | Where adjacent words could be misread as one unit. | 1946 [P]; 公用文 2022 [P] |

A comma placed only for breath, rhythm or between every phrase follows none of these rules. Remove it or rewrite.

K1-K5 come from guidance for prose. No source covers display headlines and slogans. There, keep a comma only if removing it causes a misreading (K5) or the line reads wrong aloud, and treat it as a stylistic choice, not a rule.

Source marks ([P], [S], [U], [D], [?]) and full citations: `references/sources.md`.
