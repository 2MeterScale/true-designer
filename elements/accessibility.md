# Accessibility (WCAG 2.2 AA)

| | |
|---|---|
| Decides | Whether the design passes WCAG 2.2 AA, pair by pair and target by target |
| Needs | The built design with its real color values and sizes |
| Hands over | A table of every text and background pair and every component boundary with its contrast ratio and pass or fail; findings for A4-A7; the fixes made |
| Done when | No text the audience must read is under 4.5:1 (3:1 for large text), no required boundary is under 3:1, and nothing depends on color alone |

## How

1. List every pair actually used: each text role on each surface it sits on, then borders, focus rings and icons that carry meaning. Compute each ratio from the color values in the code, or sample pixels from the render.
2. View the render in grayscale. Nothing important depends on color alone (A4).
3. Check targets (A6 and the platform table in `interaction.md`), text spacing (A5) and reduced motion (A7).

## Rules

| # | Rule (checkable) | Source |
|---|---|---|
| A1 | Body text contrast at least 4.5:1. Large text (at least 18 pt, or 14 pt bold) at least 3:1. Logos and pure decoration are exempt. WCAG allows an unspecified CJK equivalent; this skill applies the Latin thresholds to Japanese too (24 CSS px regular, 18.66 CSS px bold), a conservative choice with no further source. Status labels and tab labels count as text. | SC 1.4.3 [P] |
| A2 | Aim for 7:1 for small text where possible (4.5:1 for large). | SC 1.4.6 [P]; Apple HIG Dark Mode [P] |
| A3 | Component boundaries, states (focus, selected, input borders) and meaningful graphics at least 3:1 against adjacent colors. | SC 1.4.11 [P] |
| A4 | Color is never the only cue. Errors, links and selection also change text, icon, underline or shape. | SC 1.4.1 [P] |
| A5 | Layout survives line height 1.5x, paragraph spacing 2x, letter spacing 0.12x and word spacing 0.16x the font size. | SC 1.4.12 [P] |
| A6 | Pointer targets at least 24x24 CSS px, or spaced so a 24 px circle around each does not overlap another. | SC 2.5.8 [P] |
| A7 | Motion triggered by interaction can be turned off. | SC 2.3.3 [P]; see motion.md M17 |

APCA is not part of any adopted standard. WCAG 3 is a Working Draft whose contrast method is undecided [P]. Use WCAG 2.2 ratios for pass/fail.

The alignment rules in `layout.md` are numbered P1-P5, so A1-A7 here are always the accessibility rules.

Source marks ([P], [S], [U], [D], [?]) and full citations: `references/sources.md`.
