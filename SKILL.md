---
name: true-designer
description: Use when designing, restyling or reviewing anything people look at or tap - app screens, web pages, mockups, ads, posters, slides, thumbnails, dashboards, UI animation - in English or Japanese, when no visual references were given, when asked for something "premium", "clean" or "not AI-made", or when a result looks generic, cluttered, hard to read or templated.
---

# True designer

Design quality is checkable. This skill gives a process grounded in design research and a rubric grounded in standards, guidelines and canonical texts. Every rule in `elements/` names its source.

Why a process at all: without external input, generated ideas converge on each other (Doshi & Hauser 2024, Science Advances; Anderson et al. 2024, C&C). Early, diverse examples improve creative work (Kulkarni, Dow & Klemmer 2014), while a single example causes fixation on it (Jansson & Smith 1991). Designing several alternatives in parallel beats refining one (Dow et al. 2010, ACM TOCHI).

**Precedence:** the brief and any material the client or user supplied come first. Platform guidelines for the target platform come next. This skill's defaults come last. For websites, `design-taste-frontend` adds web-specific structure.

## The elements

Design is twelve decisions, not one. Each decision is an element with its own file in `elements/`: what it decides, what it needs, what it hands over, how to tell it is done, and its rules. Open the file when you reach the element. Write its hand-over (in your reply or a scratch file) before starting the next one.

| # | Element | Decides | File |
|---|---|---|---|
| 1 | Brief | Who sees it, at what moment, and the one task | `elements/brief.md` |
| 2 | Research | What the genre looks like and which parts its audience expects | `elements/research.md` |
| 3 | Content | What is shown, at which level, and what is cut | `elements/content.md` |
| 4 | Copy | Every word: headline, labels, conditions, 読点 | `elements/copy.md` |
| 5 | Layout | Structure, grouping, hierarchy and spacing, chosen from three alternatives | `elements/layout.md` |
| 6 | Typography | Families, the size set, English and Japanese setting | `elements/typography.md` |
| 7 | Color | Color roles and the one accent | `elements/color.md` |
| 8 | Imagery | Photos, illustration, icons, and what stands in when none exists | `elements/imagery.md` |
| 9 | Interaction | Controls, states, feedback, loading, platform sizes | `elements/interaction.md` |
| 10 | Accessibility | Contrast of every pair, color-only cues, targets | `elements/accessibility.md` |
| 11 | Motion | What moves, why, how long, and its reduced-motion form | `elements/motion.md` |
| 12 | Review | Whether the render does its task: look, panel, rubric score | `elements/review.md` |

## Order

1. Elements 1 to 5 run in that order. Each one needs the hand-over before it.
2. Elements 6 to 9 start once a structure is chosen, in any order. Together with the spacing scale from layout they make one token set (rule U8 in `elements/interaction.md`): one spacing scale (alignment rule P2 in `elements/layout.md`), one type scale, color roles, radii. Use the target platform's numbers (`elements/interaction.md`, platform table).
3. Build on those tokens and render at real size (how to render: `elements/review.md`).
4. Element 10 runs on the built design, element 11 when anything moves, element 12 always and last.
5. Every review finding names its element. Reopen that file, redo that hand-over, render again.

| Job | Elements |
|---|---|
| Something people only look at (poster, flyer, slide, thumbnail, feed ad) | 1-8, 10, 12. From element 9 only the platform table |
| Something people operate (app screen, web page, kiosk, form, dashboard) | 1-10, 12, and 11 when anything animates |
| Animation for an existing design | 1, 11, 12 |
| Review of someone else's design | 1 (write the brief the artifact implies), then 12, then each element a finding names |

**Under time pressure** (the client's deadline is shorter than the full process needs) the brief, the content inventory, the look pass and the score stay whole; the panel may be skipped. Research may shrink to the client's material plus one outside example, and layout to two alternatives. Say so in your report.

## Reference files

| File | Read when |
|---|---|
| `references/rubric.md` | Scoring in the review, and any review of someone else's design |
| `references/ios-native.md` | The target is a native iOS or iPadOS app (Step 0, world and surfaces, SwiftUI tells, API crib) |
| `references/sources.md` | You need the full citation behind a rule, or the meaning of a source mark |

## Red flags

| Seeing this | Return to |
|---|---|
| A scene boxed at a fixed height between text blocks, on a native app whose domain has a place | Layout (`ios-native.md` N2, N3) |
| Default `List`, cards with one shadow, or `.borderedProminent` carrying an app's main content | Brief, Layout (`ios-native.md` N14, N15) |
| Choosing a palette or font before any reference is open | Research |
| Showing data because it exists, not because the task needs it | Content |
| Cutting an element that most genre references show | Content |
| A large empty area whose only job is to look minimal | Layout |
| One structure, refined, instead of three compared | Layout |
| A grey placeholder box as the main visual | Imagery |
| A clever headline that does not say what the thing is | Copy |
| Rewriting copy the client supplied | Copy |
| Typed spaces in Japanese text, in place of 、 or as spacing | Copy, Typography |
| More than two typefaces, or two typefaces inside one line or paragraph | Typography |
| No way to ask for help on a kiosk, form or checkout | Interaction |
| "It rendered without errors" treated as a review | Review |
