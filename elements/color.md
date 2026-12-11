# Color

| | |
|---|---|
| Decides | The color roles, and the contrast the hierarchy relies on |
| Needs | The chosen structure; the references; brand colors the client supplied |
| Hands over | A role table (surfaces, text, one interactive accent, semantic colors) with values, each judged on its real neighbours |
| Done when | One interactive accent, bright color only in small areas, every text and boundary pair passes `accessibility.md` A1 and A3, and an almost colorless result has a reason in the brief |

## Rules

| # | Rule (checkable) | Source |
|---|---|---|
| C1 | Judge every color on its real neighbours, at its real size. Test an accent on every background it will sit on. Picking from an isolated swatch fails because simultaneous contrast changes how the same colour looks; put the candidate on its real surfaces at real size, then choose. | Albers, Interaction of Color, 1963 [S] |
| C2 | Name the contrast you rely on: hue, light-dark, cold-warm, complementary, simultaneous, saturation or extension. Hierarchy is carried by light-dark contrast. | Itten, The Art of Color, 1961 [S] |
| C3 | Large surfaces that sit next to each other stay close in hue. The element that must stand out gets hue contrast against its ground. Lightness contrast raises preference. | Schloss & Palmer 2011, Atten. Percept. Psychophys. 73:551-571 [P] |
| C4 | Bright, saturated color covers small areas; quiet colors cover large ones. | Itten, contrast of extension [S]; Apple HIG Color [P] |
| C5 | Want: steps that look even. Start by building ramps, tints and dark-mode variants in a perceptually uniform space (OKLCH or CIELAB) rather than HSL; leave it when the brand palette is fixed. | W3C CSS Color 4, sections 9.1-9.2 [P] |
| C6 | Want: colour that means something. Start with one interactive accent hue, semantic colours (error, success, warning) kept separate from decoration, and colour spent on primary actions and status; leave it when the brief's brand or the references use colour as a wider voice. | Apple HIG Color [P]; Material 3 color roles [U] |
| C7 | Check both light and dark appearance when the product supports both. | Apple HIG Dark Mode [P] |

Not supported by any source: the "60-30-10 rule". Do not state it as a rule.

Contrast ratios and color-only cues are judged in `accessibility.md`.

Source marks ([P], [S], [U], [D], [?]) and full citations: `references/sources.md`.
