# Design rubric

Judge the rendered image. For contrast numbers, use the color values from the code or sample pixels from the image. Each dimension gets 0, 1 or 2. Rule IDs point to the files in `elements/`: G, H1, H2 and the alignment rules P1-P5 are in layout.md; H3, H4, U2, U5 in content.md; H5, K, W in copy.md; H6, U7 in imagery.md; T, E, J in typography.md; C in color.md; U1, U3, U4, U6, U8, L and the platform table in interaction.md; M in motion.md. A1-A7 are in accessibility.md.

- **2** — every applicable rule is met.
- **1** — the rules are mostly met; write each miss as "rule ID: what is wrong, where".
- **0** — a hard failure (listed per dimension), or most rules missed.
- **N/A** — the dimension cannot apply: motion on a still image, or usability for an artifact with nothing interactive in it (a poster, a flyer, a slide, a feed ad whose button belongs to the platform; a printed URL or QR code is judged as copy). N/A is excluded from the total.

Pixel conventions: for print and kiosks, convert image pixels to CSS px at the output resolution (CSS px = image px x 96 / dpi; an A4 page 1240 px wide is 150 dpi, so 24 CSS px is 37.5 image px).

Counting conventions: type sizes and large elements are counted in the content only; system chrome (status bar, tab labels, badges) is excluded, and monospace at the same pixel size is not a separate size. Large elements are images, hero figures and headlines; the primary button is judged under U6 instead. A row of key figures presented as one group counts as one large element, and a headline set in two sizes counts as one. A placeholder counts as an image.

| # | Dimension | Inspect | Hard failures (score 0) |
|---|---|---|---|
| 1 | Purpose and hierarchy | Glance test: within about three seconds at the real viewing distance, can you say what this is, for whom, and the one action? The most important item is the largest or highest-contrast thing, near the top and leading edge. About 2 large elements and one or two prominent actions are the starting point; more needs a reason from the brief or the references. (H1, H2, U6, W1) | No clear primary element; two or more equal competitors for attention |
| 2 | Signal and noise | Every element serves the task. No decoration unrelated to the content. Labels and redundancy only where they protect meaning. Visual complexity is medium or lower; a sparse result is not a bonus here (Reinecke 2013). (H3, H4, U2, U5) | Elements that serve no task fill a large share of the screen |
| 3 | Grouping and alignment | Space within groups is visibly smaller than between groups. No large gap without a job. Containers where spacing is not enough. Edges align. Spacing comes from one scale. Optical alignment and concentric corners where relevant. (G1-G4, P1-P5) | Groups cannot be told apart by squinting |
| 4 | Typography | Size set (T1: count distinct hierarchy levels, not every caption variant), about two families with fixed roles (T8), emphasis, figures, wrapping (T1-T9). English: measure, leading, caps spacing (E1-E5). Japanese: solid body, line length, line gap, kinsoku, no typed spaces, 和欧間 (J1-J7). | Japanese: typed spaces in running text, or kinsoku violations. Either: body text that clips or overlaps |
| 5 | Color and contrast | Contrast meets WCAG AA (A1, A3). Color is not the only cue (A4). Colors judged on their real neighbours; harmonious surfaces; one interactive accent; bright color in small areas (C1-C6). A design that is almost colorless needs a reason in the brief (Reinecke & Gajos 2014). | Any text the audience must read, including captions, labels, prices and conditions, under 4.5:1 (3:1 for large text); or a required component boundary under 3:1. Logos and pure decoration are exempt |
| 6 | Usability and accessibility | Signifiers, feedback and mapping (U3). Targets meet the platform minimum (platform table, A6). Primary targets reachable (U4). Loading and empty states where relevant (L1-L3). Nielsen heuristics walk-through (U1). | Interactive targets below the platform minimum; an action with no visible signifier |
| 7 | Copy | Headlines specific and front-loaded (W1, H5). One idea per sentence (W2). Japanese 読点 follow K1-K5. Client copy used verbatim (W3). | Copy contradicts the brief, or invented specifics are presented as real and not listed as placeholders in the report |
| 8 | Fit to genre and product | Looks like a good example of its genre (Tuch 2012). List the elements that a majority of the references share (two of three); each one missing without a reason is a miss. Acceptable reasons: the task makes it wrong, or the brief gave no data for it (say so in the report). Shows the real product and the offer where the format is marketing (H6). | The format's core expectation is missing, such as an ad with no product or offer, or a map-based service with no map |
| 9 | Motion | Only when the work includes motion. Purpose, duration, easing, origin, interruption, reduced motion (M1-M17). | Motion is the only cue for an important change, or it cannot be turned off |

## Which element to reopen

| Dimension | Element file |
|---|---|
| 1 Purpose and hierarchy | brief.md, layout.md |
| 2 Signal and noise | content.md |
| 3 Grouping and alignment | layout.md |
| 4 Typography | typography.md |
| 5 Color and contrast | color.md, accessibility.md |
| 6 Usability and accessibility | interaction.md, accessibility.md |
| 7 Copy | copy.md |
| 8 Fit to genre and product | research.md, imagery.md |
| 9 Motion | motion.md |

## Limits of this rubric

It measures compliance with sourced rules. It does not measure appeal. In one blind comparison (4 tasks, 2 human raters), the human picks ran against the rubric totals. Treat the score as a floor, and judge appeal by side-by-side comparison with references and, where possible, by people.

## Report format

```
Total: X / (2 x applicable dimensions)
1 Purpose and hierarchy: 2
2 Signal and noise: 1 - H3: decorative wave behind the price, top right
...
Top three fixes, in order of impact:
1. ...
```
