# Interaction: controls, states and loading

Skip the hand-over when nothing in the artifact is interactive (a poster, a flyer, a slide, a feed ad whose button belongs to the platform). The platform table below still gives the sizes that `typography.md` and `layout.md` use.

| | |
|---|---|
| Decides | How each control shows it can be used, what it does when used, how big it is, and what loading and empty states look like |
| Needs | The chosen structure; the target platform |
| Hands over | For each control: its signifier, target size, states and feedback. Then the loading and empty states, and the platform numbers used |
| Done when | Targets meet the platform minimum, one or two actions are prominent, every action has a visible signifier and immediate feedback, and the ten heuristics have been walked (U1) |

## Rules

### Usability

| # | Rule (checkable) | Source |
|---|---|---|
| U1 | Walk the screen through Nielsen's 10 heuristics: system status, match with the real world, user control, consistency, error prevention, recognition over recall, efficiency, aesthetic and minimalist design, error recovery, help. | Nielsen 1994, NN/g [P] |
| U3 | Every interactive element has a visible signifier. Controls map spatially to their effects. Each action gets immediate feedback. | Norman, The Design of Everyday Things, 2013 [S] |
| U4 | Frequent and primary targets are larger and closer to where the thumb or pointer already is. | Fitts 1954 [U]; MacKenzie 1992 [U] |
| U6 | Want: the likely action is obvious. Start with one or two prominent buttons per view, the most likely action in the prominent style; leave it when the references show a view with more equal choices (a launcher, a toolbar). | Apple HIG Buttons [P]; Material button hierarchy [S] |
| U8 | Consistency comes from tokens: one spacing scale, one type scale, one set of color roles, used everywhere. | Nielsen heuristic 4 [P]; Material 3 tokens [S]; W3C Design Tokens CG format 2025.10 [P] |

U2 and U5 (what to remove, how many choices) are in `content.md`. U7 (icons) is in `imagery.md`.

### Loading and feedback

| # | Rule (checkable) | Source |
|---|---|---|
| L1 | Under 0.1 s needs no feedback. Under 1 s shows no loading indicator. 2-10 s shows a light indicator. Over 10 s shows determinate progress. | Nielsen 1993, NN/g response-time limits [P] |
| L2 | Full-page loads show a skeleton of the real layout, not empty frames. A single module uses a spinner. | NN/g, Skeleton Screens 101, 2023 [P] |
| L3 | Show real content as early as possible; prefer determinate progress whenever duration is known. | Apple HIG Loading, Progress indicators [P] |

### Platform numbers

| Platform | Value | Source |
|---|---|---|
| iOS / iPadOS | Hit target default 44x44 pt, minimum 28x28. Body text default 17 pt, minimum 11. Text scales to 200%. | Apple HIG Accessibility, Typography [P] |
| macOS | Control 28x28 pt default, 20x20 minimum. Text 13 pt default. | Apple HIG [P] |
| Android (Material) | Touch target at least 48x48 dp with 8 dp between targets. Spacing on a 4 dp grid, mostly 8 dp steps. Body Large 16/24 sp. | Android accessibility help [S]; Android Compose Material 3 docs [S] |
| Web | Targets at least 24x24 CSS px (AA), 44x44 (AAA). | WCAG 2.2 SC 2.5.8, 2.5.5 [P] |

Use the platform's own number when the target platform is known. Apple and Material differ. Start by using one platform's numbers per product, since mixed numbers read as inconsistency; leave it when a cross-platform product has its own token set.

Source marks ([P], [S], [U], [D], [?]) and full citations: `references/sources.md`.
