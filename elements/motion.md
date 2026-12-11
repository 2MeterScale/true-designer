# UI motion

Read when the work includes animation, transitions or micro-interactions. Every rule names its source. [P] means the source was read directly. [S] means it was confirmed through two or more secondary sources.

| | |
|---|---|
| Decides | What moves, why, for how long and on which curve |
| Needs | The built screens and their states (`interaction.md`) |
| Hands over | A motion list: each animation's purpose, duration, easing and origin, and what replaces it under reduced motion |
| Done when | Every animation has a purpose (M1), can be interrupted (M9) and has a reduced-motion form (M17), and motion is never the only cue (M16) |

## Rules

| # | Rule (checkable) | Source |
|---|---|---|
| M1 | Want: motion that explains. Start with each animation serving feedback, orientation or continuity, and frequent interactions with minimal or no custom motion; leave decoration in only when the brief asks for delight. | Apple HIG Motion [P] |
| M2 | Most UI animations last 100-500 ms. Simple feedback (toggle, checkbox) about 100 ms. Modal-sized changes 200-300 ms. Start above about 400 ms only for large, full-screen movement; leave it when the brief wants a slow, ceremonial feel. | NN/g, Laubheimer 2020 [P]; Material 1 Duration & easing [P] |
| M3 | Duration grows with the distance or area covered. Desktop about 150-200 ms; tablets about 30% longer than phones; wearables about 30% shorter. | Material 1 [P]; Material 3 Motion tokens [P] |
| M4 | Entering elements decelerate (ease-out). Exiting elements accelerate (ease-in). Elements that start and end on screen use ease-in-out. | Material 3 tokens [P]; Fluent Timing and easing [P]; Chang & Ungar 1993 [P] |
| M5 | Exits are shorter than entrances, by roughly 15-50%. | Material 1: 225 in / 195 out [P]; Material 3 container transform 300 / 250, fade 150 / 75 [P]; NN/g [P] |
| M6 | Something that opens from a control grows out of that control and returns into it when closed. Objects leave the opposite way they came. | Chang & Ungar 1993 [P]; Material 3 container transform [P] |
| M7 | The same object keeps its identity across screens (shared-element or container transform). Start by moving it, rather than removing it in one place and showing it in another; leave it when the screens are separate on purpose. | Material 3 [P]; Chang & Ungar solidity [P]; Heer & Robertson 2007 [P] |
| M8 | During direct manipulation (drag, swipe) content tracks the finger one-to-one. Want: the content feels attached. Start with no easing curve while the finger is down; on release, hand the gesture's velocity to the animation. | Apple WWDC18 "Designing Fluid Interfaces" [P] |
| M9 | Want: the person never waits on the interface. Start with animations that can be interrupted and redirected; leave an uninterruptible one only when it is under about 100 ms. | Apple HIG [P]; WWDC18 [P] |
| M10 | Want: motion that settles calmly. Start at bounce 0 (no overshoot); about 0.15 feels brisk; above about 0.4 reads as playful, so go there when the brief wants play. Use overshoot for gestures that carry momentum. | Apple WWDC23 "Animate with springs" [P]; Material 3 effects springs damping 1.0 [P] |
| M11 | Pressing gives immediate visual feedback on touch-down. | Apple WWDC18 [P]; Material 3 pressed state [P] |
| M12 | Boundaries are signalled softly: content stretches past an edge with resistance and springs back. | Apple WWDC18 [P] |
| M13 | Non-interactive movement follows arcs rather than straight lines when it travels far. | Chang & Ungar 1993 [P]; Thomas & Johnston 1981 [S] |
| M14 | Secondary details may finish slightly after the main element (follow-through), but the main element always leads. | Chang & Ungar 1993 [P]; Thomas & Johnston 1981 [S] |
| M15 | Staggering items reduces occlusion in large rearrangements; keep it short so the group still reads as one change. | Heer & Robertson 2007 [P] |
| M16 | Success is confirmed with a text or icon change; motion is never the only cue (law: Reduce Motion removes it). Want: calm confirmation. Start with at most one short motion added to it. | Apple HIG [P]; SF Symbols Bounce plays once [P] |
| M17 | Under `prefers-reduced-motion: reduce`, replace movement and scaling with opacity or color changes. | WCAG 2.2 SC 2.3.3 and technique C39 [P]; CSS Media Queries 5 [P] |

## Reference values

Material 3 duration tokens [P]: short 50/100/150/200, medium 250/300/350/400, long 450/500/550/600 ms.

Easing curves [P]:

| Use | Material 3 | Fluent |
|---|---|---|
| Enter | emphasized-decelerate `cubic-bezier(0.05,0.7,0.1,1)`; standard-decelerate `(0,0,0,1)` | `(0,0,0,1)` |
| Exit | emphasized-accelerate `(0.3,0,0.8,0.15)`; standard-accelerate `(0.3,0,1,1)` | `(1,0,1,1)` |
| On-screen move | standard `(0.2,0,0,1)` | EasyEase `(0.33,0,0.67,1)` |

Material 3 fade for menus and dialogs [P]: 150 ms in, 75 ms out.

SwiftUI default animation since iOS 17 [P]: spring, response 0.55, damping fraction 1.0.

## Practitioner numbers without a source

These appear in popular advice but no guideline or study gives them. Treat them as starting guesses to adjust by eye, never as rules: press scale 0.97, popover start scale 0.95, 30 ms stagger, 50 ms trailing detail, 12% stretch, blur during icon crossfades.

Full citations: `references/sources.md`.
