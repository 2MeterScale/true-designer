# Movement

Movement explains: this came from there, this is the same thing as before, your touch arrived. Where it explains nothing, keep still. What people do a hundred times a day hardly moves at all; what they see once may take its time.

Judge it moving. Record it, look at it frame by frame, then at real speed, then after the twentieth time.

## How it behaves

- What opens from a button grows out of that button and goes back into it. Things leave the way they came.
- One thing stays one thing: it travels and changes, instead of vanishing here and appearing there.
- Under the finger, content follows the finger exactly. On release it takes over the finger's speed.
- It can be caught and turned round at any moment. Nobody waits for an animation.
- It answers on touch, not on release.
- At an edge it stretches a little and comes back.
- The main thing leads, details follow closely. Many things moving together start a hair apart and still read as one change.
- A photograph that takes the place of another dissolves slowly, however fast the flick was. One screen, one movement.
- Movement is never the only sign: words, a mark or a colour say the same.

## How long

| | |
|---|---|
| A switch, a tick, a press | about 100 ms |
| Menu, card, sheet | 200 to 300 ms |
| Whole screen | 300 to 500 ms, longer the further it travels |
| Going away | 15 to 50 % shorter than coming |
| One picture into another, on a screen that is only looked at | as slow as is pleasant, a second or more |

Coming in slows down at the end, `cubic-bezier(0.05, 0.7, 0.1, 1)`. Going out speeds up, `(0.3, 0, 0.8, 0.15)`. From one place on the screen to another, `(0.2, 0, 0, 1)`. As a spring: no bounce to begin with; 0.15 is brisk; above 0.4 is a toy. Overshoot belongs to things that were thrown.

Popular numbers nobody has shown to be right, good only to start adjusting from: press to 0.97, popover from 0.95, 30 ms between items.

## For people who want none

Under `prefers-reduced-motion: reduce`, travelling and growing become a fade or a change of colour. Whatever moves by itself for more than five seconds can be stopped.
