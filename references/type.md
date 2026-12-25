# Letters

The aim is a line people read without noticing how it is set. Beside a strong picture the writing is small, light and sure of itself. On the twelve best shops of one trade, 0 to 20 % of the words were bold, in three to seven sizes. The page its client called dowdy had everything bold, in eleven sizes; setting the same headline in a lighter weight already made it look like another shop.

## Choosing

Letters belong to the thing. Look at what it already has: the sign, the label, the stamp, the year it comes from. Then set *your* line in three or four families at real size under *your* picture, on one sheet, and choose there. Let one of them be a kind the trade does not use: six front pages made for one bakery all came out in a Mincho. A sample alphabet tells you nothing.

One family is enough for most things, two are plenty, each with one job. Prices, labels, data and small text take the clearest one there is; in Japanese that is usually a gothic. A logotype is a picture: it may be anything, and stays as it was drawn.

Openly licensed Japanese families worth setting beside Noto: Zen Old Mincho, Shippori Mincho, BIZ UDPMincho, Kaisei Opti; Zen Kaku Gothic New, BIZ UDPGothic, IBM Plex Sans JP, M PLUS 1p. Subset the file or outline the headline; a full Japanese font is several megabytes.

## Both languages

- About three sizes in the content of a screen. A heading is only as much larger as it must be to be read first.
- One way to stress, used seldom. When everything is bold nothing is. Japanese has no italic: use weight, brackets 「」, dots or colour.
- A small label above a heading stays only when it says something the heading cannot (a date, a kind people filter by).
- Headings break where the sense breaks: `text-wrap: balance`; body `text-wrap: pretty`. A heading stays with the text it heads.
- Figures of one width in tables, prices in columns, timers: `font-variant-numeric: tabular-nums`. In running text, ordinary figures.
- Boxes grow with their text. It must survive larger type and wider spacing (line 1.5, paragraph 2, letters 0.12 em, words 0.16 em).

## English

- 45 to 75 characters to a line, about 66 is best; 40 to 50 in columns. Line height 1.2 to 1.45 for text, tighter for large headings.
- Body 15 to 25 px on the web, 10 to 12 pt in print, 17 pt on iOS.
- Sentence case. Capitals only for a word or two, with 5 to 12 % letter-space. Lower case gets none; large headings can go slightly tighter.
- Left-aligned text. Real quotation marks and dashes.

## Japanese

- **Body is set solid** (ベタ組み): `letter-spacing: 0`, no `palt`. Closed-up setting (`font-feature-settings: "palt"`, 詰め組み) is for headings and display.
- **Line length** up to 40 characters; 30 to 35 is comfortable on a screen; not under 10.
- **Line height** goes with line length, and needs more than Latin: about 2.0 at 35 or more characters, 1.75 at 30, 1.5 to 1.7 at 20 or fewer, 1.25 to 1.4 for headings.
- **和欧間.** Between Japanese and Latin letters or figures the browser makes the quarter-width gap (`text-autospace: normal`). Nobody types it.
- **No typed spaces** in running text, full or half width: not as a comma, not as an indent, not to push things into place.
- **Breaks.** `line-break: strict` keeps 、。」 and small kana off the start of a line and 「 off the end, and does not split … or a number. Headings break between phrases, never inside a word, and no line holds a single character or a lone particle. `word-break: auto-phrase` does this where it is supported; otherwise put `<wbr>` between the phrases and use `word-break: keep-all`.
- **One pair of marks** throughout, 、。 or ，。. Half-width figures, one way in one piece.
- **Vertical setting** is for a line or a passage that gains by it. Figures of one or two digits stand upright (`text-combine-upright`).

```css
:lang(ja) { line-break: strict; text-autospace: normal; letter-spacing: 0; line-height: 1.8; }
:lang(ja) :is(h1, h2, h3) { font-feature-settings: "palt"; line-height: 1.35; text-wrap: balance;
                            word-break: keep-all; overflow-wrap: anywhere; } /* with <wbr> between phrases */
```

Where the commas go is in `words.md`.
