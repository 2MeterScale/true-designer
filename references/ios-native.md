# Native iOS / iPadOS (SwiftUI)

Read when the target is a native iOS or iPadOS app. It adds to the elements; it replaces none. Precedence stays: brief, then Apple HIG, then these rules. Each rule states the want it serves and a default to start from; leave the default when the brief or the references give a reason. Only perception and platform facts (Dynamic Type, Reduce Motion, colour-only cues) are hard. Sources and licence: `references/sources.md` ("Native iOS / SwiftUI"). Marks: [P] read directly, [P, practitioner] a design doctrine from one author, not a standard.

## Step 0: four answers before any screen (N1)

Write them at the top of the brief hand-over (`elements/brief.md`). If one cannot be answered, the screen is not ready to design.

1. **Question.** The one question this screen answers for the person. The answer is the hero (H1). Everything else supports it.
2. **Metaphor.** The design language this domain already owns (a field guide has paper and engraving, a camera has dials, an airport has signage). Take a system that has been refined for decades instead of an invented "app look". Look it up in `research.md` terms, then take cues, not copies.
3. **Temperature.** One of clinical, warm, urgent, playful, calm. It sets canvas, type design, motion character and voice. Start with one; a second temperature needs a stated reason, because mixed temperatures are the commonest sign of generated UI.
4. **Stage.** Does the domain have a place the person cares about (a sky, a route, a room, a night, a garden)? If yes, the screen is a world with surfaces floating on it (N2). If it has none (settings, a list, a calculator), a flat page or an instrument is correct.

## Architecture: world and surfaces

| # | Rule (checkable) | Source |
|---|---|---|
| N1 | Step 0's four answers exist in writing before layout starts, and the hero, canvas and voice can each be traced to one of them. | Ada SwiftUI design skill, Step 0 [P, practitioner] |
| N2 | When the stage answer is yes, pick one architecture before composing. A: the scene fills the whole screen edge to edge as the bottom layer and all content floats above on its own surfaces (sheet, corner chips, status strip). B: a full-bleed scene header and content that scrolls up over it on a raised surface (detail pages). C: flat page or instrument, only when the domain has no place. | Ada, rule 10 [P, practitioner] |
| N3 | Want: the person is in the place, not looking at a picture of it. Start with a scene that is not boxed at a fixed height between text blocks (the aquarium); if code shows a scene with `.frame(height:)` inside a stack of text, reopen the architecture choice (A or B). The scene shows real state (what it draws matches the data); otherwise it is decoration (M1). | Ada, rule 10 [P, practitioner]; M1 |
| N4 | Anything readable over a scene sits on a real surface: a raised fill, a hairline edge, rounded corners from the radius scale (N10), a grabber if it behaves as a sheet. Want: legibility and one place to look. Start by grouping dense data on that surface rather than scattering bare text over scenery. Start with material only over imagery; on a flat colour it has nothing to blur. Inverse: on a flat canvas do not wrap everything in cards (G2). | Ada, surface grammar [P, practitioner]; G2; Apple HIG Materials [P] |
| N5 | Want: colour that means something. Start by giving every hue one of three jobs: identity (a category keeps one hue everywhere), state (on time, late, over), environment (time of day, weather, season). A hue with none of the three is a candidate to remove. This narrows C6; the accent stays one. | Ada, rule 2 [P, practitioner]; C6 |
| N6 | Dim what is not now. The current step, row or day has full contrast; past and future stay visible but recede (`.tertiary`, `.quaternary`). Want: orientation without noise. Start by receding context rather than hiding it. | Ada, rule 6 [P, practitioner] |

If the whole object fights the layout, change the viewpoint (crop, zoom, lower the horizon) instead of drawing a complete but false diagram. Points sit on the surface they belong to, there is one light source, horizons are level. A rows list whose rows are processes (deliveries, downloads) shows each row's own real state in a small instrument.

## Controls, motion, sound of touch

| # | Rule (checkable) | Source |
|---|---|---|
| N7 | Want: a control feels trustworthy because it behaves as expected. Start with the stock system control, or a physical custom one with real geometry (dial, scrubber, gauge). A system control repainted halfway (`Toggle`, `Slider`, `ProgressView`, `Picker`, `Stepper`) loses stock behaviour without gaining a physical feel; take it to one side or the other. | Ada, rule 7 [P, practitioner]; Apple HIG Controls [P] |
| N8 | Motion is a spring with a stated meaning (M1, M10). Changing numerals animate with `contentTransition(.numericText())` and use tabular figures (T4). Under Reduce Motion, movement is replaced with opacity or colour (M17, platform fact). | Ada, rule 8 [P, practitioner]; M1, M10, M17, T4 |
| N9 | Want: touch feedback carries meaning. Start with haptics on semantic events (done, warning, error, a threshold crossed) rather than every tap; each names its event. A haptic is never the only signal (M16, platform fact). | Ada, rule 8 [P, practitioner]; Apple HIG Playing haptics [P]; M16 |
| N10 | Corner radii are a short scale (for example 8, 12, 16 and capsule) chosen once, with nested corners concentric (P4). Start with three steps because one radius everywhere reads as a template; leave the scale when the references show another. Radii are part of the token set (U8). | Ada, banned list [P, practitioner]; P4, U8 |
| N11 | Want: the most likely action is obvious. Start with one filled pill and a quiet secondary (plain text style); two loud full-width buttons split attention. Restates U6 for SwiftUI. | Ada, banned list [P, practitioner]; U6 |
| N12 | Want: a clear edge to read along. Start with leading-aligned text on strong baselines, and centre a hero or an empty state; leave it when the content is symmetric by nature. | Ada, banned list [P, practitioner]; G3 |
| N13 | Accessibility is structure, checked in code: semantic text styles so Dynamic Type works (test at XXL and the accessibility sizes); a stat cluster combined into one element; every chart and scene has a label that states the takeaway; decorative layers are hidden from VoiceOver and ignore hits; state is never colour alone (A4); custom gestures have a VoiceOver action. These are platform facts and stay hard. | Ada, rule 11 [P, practitioner]; Apple HIG Accessibility [P]; A4 |

## SwiftUI tells: what they signal

A tell is a symptom, not a ban. It says a decision was filled by a default. Find the missing want, then reopen the element. Settings screens may use stock `List` and `Form`; the tells matter on an app's core content.

| Seeing this | What it signals, what is missing | Return to |
|---|---|---|
| N14 Identical rounded cards, same shadow, stacked | No hierarchy: every kind of content got the same container; no grouping decision (G1, G2) | Layout |
| N15 Default `List`, `Form` or `.borderedProminent` carrying the main content | The system's voice stands in for the product's; no metaphor chosen (N1) | Brief (Step 0), Interaction |
| N16 All-caps or kerned small-caps labels as the default label style | A template habit; the label's role was not decided (E4, E5) | Typography |
| N17 Middle-dot strings ("5 min · 2 steps · easy") for metadata | Several facts squeezed into one line; no decision on which fact matters | Content, Layout |
| N18 "→" inside button labels | The action's name is not clear enough to stand alone | Copy |
| N19 A gradient wash or two-hue diagonal behind content | Colour with no job; no identity, state or environment behind it (N5) | Color |
| N20 Material on a flat colour | Nothing behind it to blur; the depth want has no layer to serve (N4) | Layout, Color |
| N21 Shadow garnish on flat cards; three or four equal saturated stat cards; emoji as icons; a greeting header; a bare `ProgressView` where the domain wants an instrument | Decoration standing in for hierarchy, state or voice (H1, N5, N7) | Layout, Imagery, Copy |

Sources for N14 to N21: frontend-design 1.1.1 AI tells [P, practitioner]; Ada banned list [P, practitioner]; the linked rule ids.

## SwiftUI crib: which API serves which rule

| API | Serves |
|---|---|
| `.ignoresSafeArea()` on the scene, content in a `ZStack(alignment: .bottom)` | N2 A, N3 |
| `UnevenRoundedRectangle(topLeadingRadius:topTrailingRadius:)` with a hairline `.stroke` | N4 |
| `ConcentricRectangle`, `.containerShape` | P4, N10 |
| `.foregroundStyle(.tertiary)` / `.quaternary` | N6 |
| `.spring(duration:bounce:)` with `bounce: 0` as default | N8, M10 |
| `.contentTransition(.numericText())` with `.monospacedDigit()` | N8, T4 |
| `.sensoryFeedback(.success, trigger:)` | N9 |
| `@Environment(\.accessibilityReduceMotion)` | N8, M17 |
| `@Environment(\.dynamicTypeSize)`, `ViewThatFits`, semantic `.font(.body)` | N13, T6 |
| `.accessibilityElement(children: .combine)`, `.accessibilityLabel`, `.accessibilityHidden(true)`, `.allowsHitTesting(false)` | N13 |
| `Canvas` with a seeded generator | A scene with zero assets that renders the same every time (state as data, N3) |
| `.buttonStyle(.plain)` on the quiet secondary | N11 |

## Not taken, and why

| Idea in the sources | Why not |
|---|---|
| Atmosphere backgrounds (gradients, mesh, noise, overlapping translucency) and grid-breaking | Competes with legibility: readable type wants a calm, plain surface behind it, and a busy backdrop pulls attention away from the one decision a screen should ask for |
| "Be bold with fonts", avoid default type | Readability comes first (T9); chrome type should recede and read plainly |
| Hero numerals everywhere (large value plus demoted unit as a pattern) | Some products want several numbers and some want one; decide per product from the brief, not as a rule |
| Uppercase small-caps micro-labels as the default (Ada rule 4) | See N16 |
| Ada's rule 9, voice | Taken after all: see `elements/copy.md` V1-V5 |
| "Three zones per screen" as a rule (Ada rule 10) | Competes with a single clear decision per screen. Kept only as a check: the screen is rich enough that it is not empty, and not so busy that it has no hero (H2) |
| Ada's numbers (hero scale 3 to 6 times, type sizes, radii 24 to 28) | One author's taste with no source; the scale should come from the brief and P2 |
| Ada's pre-flight 18-point score | The scoring is `references/rubric.md` |
