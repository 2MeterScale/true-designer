# Review: look, panel, score

| | |
|---|---|
| Decides | Whether the rendered design does its task for its audience, and what to fix first |
| Needs | The render at real size; the brief; the references; the placeholder lists |
| Hands over | Findings that each name the element they belong to; the panel's choices and reasons; the rubric score, the remaining misses and the top fixes not made |
| Done when | A look round finds nothing tied to the task or three rounds are done, and every rubric hard failure is fixed |

Every finding names its element (`layout.md`, `copy.md`, ...). Reopen that file, redo that hand-over, render again.

## 1. Look

Render at real size and view the image. Then:
- Squint or blur at 5-20 px, scaled to the image (about 4-6 px for a phone screen, 12-20 px for a slide or desktop page): the primary element still wins (NN/g squint test).
- Grayscale: nothing important depends on color alone (WCAG 1.4.1).
- Compute contrast for text and component boundaries (WCAG 1.4.3, 1.4.11).
- Compare side by side with the reference closest to your chosen structure; name the difference that most weakens the task and fix it. If yours is visibly sparser or plainer than every reference, that is the difference.
- Empty space: every large gap separates groups or frames the primary element (G1). A gap with no job gets closed or filled with an expected part.
- Glance test: look for about three seconds at the size and distance the audience meets it (a phone at arm's length, a poster from two metres, a kiosk from where people queue). Without reading closely, can you say what this is, for whom, and the one action? If not, make the name of the thing and the key facts (what, when, where, price, the next step) bigger and plainer before anything else. First impressions form within about 50 ms (Lindgaard et al. 2006).
- Attack pass: read every line the worst way. Missing year, conditions (tax, cancellation, refunds, limits), superlatives with no basis, numbers that do not add up, times or stock that contradict the screen's own state, real-world facts that are false (routes, area codes), meaning carried by color alone. Fix each, or list it as a placeholder the client must confirm.
Fix, re-render, look again. Stop after three rounds or when a round finds nothing tied to the task, and list what remains.

## 2. Panel

Run the panel when you can start independent reviewers (sub-agents, or fresh sessions with no knowledge of your work) and the work matters. If you cannot, do the look and the score yourself and say the panel was skipped. Show each reviewer the render blind, with one persona line as its only instruction, and read why each chose what it chose. If you have agents named `design-reviewer-<persona>`, use them; otherwise give a plain reviewer the persona in one sentence (the persona is the description in brackets after each label below, for example: senior = a person in their seventies with age-related vision changes).
- Audience proxies: senior (a person in their seventies with age-related vision changes), color-vision (a person with red-green color vision deficiency), parent-forties (a working parent in their forties who judges by practicality), young-scroller (a teenager or person around 20 who meets it while scrolling a phone). In calibration against human raters these agreed with the humans most often.
- Risk: malicious-tester (an adversary who tries to break it: misreadings, misleading claims, deceptive patterns, legal exposure, abuse and edge cases), always.
- Diagnostics only: pro-designer (an experienced graphic and UI designer), client (the business owner who commissioned it), busy-professional (a university-educated office worker in their thirties short on time). Their preferences ran against the human raters' in calibration; use them to find craft and brief problems, not to predict appeal.
Calibration is small (two human raters, 24 judgments). Treat it as a lead, not a law.

## 3. Score

Score with `references/rubric.md`. Fix every hard failure. Report the score, the remaining misses and the top fixes you did not make.
The rubric checks rule compliance, not appeal. A high score never overrides the comparison with the references in the look pass.
Do not trust an AI's overall sense of which design people will prefer. In blind rounds, AI judges that weighed clever copy, storytelling and craft disagreed with human raters, who chose what was easiest to see and understand at a glance: an explicit name of the thing, large clear type, imagery the genre expects, color, and legibility. Decide by the references, the glance test and the rubric, and by people when you can ask them.

## Rendering

Use any headless browser to screenshot HTML at the exact size. If Chrome is missing, Playwright's bundled Chromium works. Check the page's viewport (`window.innerHeight` and `innerWidth`), not only the image size: a headless window can lose height while the screenshot still has the requested dimensions.

## Visual checks and their standing

| Check | Standing |
|---|---|
| Squint / blur at 5-20 px | Practitioner method (NN/g Squint Test video) [P]. No peer-reviewed validation. |
| Grayscale view | Tests that color is not the only cue (WCAG SC 1.4.1) [P]. It does not measure contrast; use SC 1.4.3 for that. |
| View at real size on the target device | No canonical source found [?]. Kept because type sizes and targets are defined in device units. |
