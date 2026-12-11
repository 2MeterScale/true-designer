# Layout: structure, grouping and hierarchy

| | |
|---|---|
| Decides | What sits where, what groups with what, what wins, and the spacing between |
| Needs | The brief; the kept elements by level; the copy at its real length; the references |
| Hands over | At least three structures that differ in layout or hierarchy; the chosen one with its reason in terms of the task; the spacing scale and the radii |
| Done when | Squinting shows the groups and one clear primary element, every large gap has a job, and every edge lines up with another |

## How

**Design alternatives in parallel.** Produce at least three structures that differ in layout or hierarchy, not just color (Dow et al. 2010; Tohidi et al. 2006). Under time pressure `SKILL.md` allows two. Pick one, and write why in terms of the task in `brief.md`.

- Set one spacing scale (P2) and the radii (P4). They join the type scale and the color roles as the one token set (U8).
- Empty space: every large gap separates groups or frames the primary element (G1). A gap with no job gets closed or filled with an expected part.

## Rules

### Grouping (Gestalt)

| # | Rule (checkable) | Source |
|---|---|---|
| G1 | Space inside a group is visibly smaller than space between groups. Grouping depends on the ratio of distances, so check the ratio, not the absolute value. No source fixes the ratio; judge it by squinting. | Kubovy & Wagemans 1995, Psychological Science 6(4) [S]; Wagemans et al. 2012, Psychological Bulletin 138(6) [S] |
| G2 | A shared region (card, panel, background tint) groups its contents and overrides proximity. Want: fewer boxes. Start with spacing alone and add a container when spacing does not group; leave it when the references show a container doing a job spacing cannot. | Palmer 1992, Cognitive Psychology 24 [S] |
| G3 | Aligned items read as related. Indented items read as subordinate. Spacing is consistent across the layout. | Apple HIG Layout [P] |
| G4 | Want: structure that tells the truth. Start with numbers, divider lines and section plates only where the content is a real sequence or a real division; a numbered list of unordered items, or a divider between things that belong together, tells a false story. Leave it when the references show a real reason. | frontend-design 1.1.1, structure is information [P, practitioner]; G1, G2 |

### Alignment and grid

| # | Rule (checkable) | Source |
|---|---|---|
| P1 | Every element's edge or centre lines up with at least one other element. | Lidwell, Holden & Butler, Universal Principles of Design, "Alignment" [P excerpt] |
| P2 | All gutters, margins and gaps come from one module or spacing scale. | Muller-Brockmann, Grid Systems in Graphic Design, 1981 [S]; Material 4/8 dp grid [S] |
| P3 | Where geometric centring looks wrong (asymmetric icons, play triangles, round shapes against square ones), align optically. | Apple HIG Icons [P]; Apple WWDC25 session 356 [P]; Lidwell "Area Alignment" [P excerpt] |
| P4 | Nested rounded corners are concentric: inner radius = outer radius minus the gap between the edges, squared off when the result is zero or less. | SwiftUI `concentric` documentation and WWDC25 session 356 [P] |
| P5 | Asymmetric layouts are legitimate when the asymmetry follows the content. Judge balance by squinting, not by formula; formal balance theories lack empirical support. | Tschichold, Die neue Typographie, 1928 [S]; Arnheim 1954 [S]; McManus et al. 2011, i-Perception [S] |

### Hierarchy

| # | Rule (checkable) | Source |
|---|---|---|
| H1 | The most important item is the largest or highest-contrast element and sits near the top and leading edge. | Apple HIG Layout [P]; NN/g Visual Hierarchy [P] |
| H2 | Want: one clear winner on the screen. Start with about 3 type sizes, about 2 large elements and about 3 contrast levels per screen; leave the counts when the brief or the references show a reason (a dashboard, a catalogue). | NN/g Visual Hierarchy [P, practitioner] |

Source marks ([P], [S], [U], [D], [?]) and full citations: `references/sources.md`.
