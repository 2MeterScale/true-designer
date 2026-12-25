# Things people work with

Forms, dashboards, app screens, kiosks, checkouts. Here a missing fact is as bad as a crammed front page. The person came to get something done; the screen is good when they get it done without leaving it, remembering, or asking.

## Fill it with what the work needs

- Write the decision the person makes on this screen, and list what they need to make it. That list is on the screen. Look at what the best tools of this kind show, and when most of them show something yours does not, find out why they do. Their websites only advertise; the real screens are in the app store (Apple's iTunes Lookup API answers with the addresses of the screenshots), the help pages, a public demo. Save them as pictures: the line-up takes those as well.
- The answer or the next step gets the best place and the strongest contrast. It does not get the whole screen.
- Dense is not loud. Forty numbers are quiet when they share one size, one weight and one edge. Four badges, two coloured buttons and a banner are loud.
- What goes: boxes around things that are already grouped by space, a label that repeats what the value says, icons beside every word, colour without a meaning, charts of numbers nobody acts on, a welcome.
- What people need rarely stands one step away, with a name that says what is there.
- Take away here too, but ask of each thing who will miss it, and when. What a tidied screen loses first: the count of what is left, the way back after a wrong press, the place to put a number right, the search. Three readers of three found the tidier of two order books pleasanter, and between them missed all four in it.

## Order on the screen

- Space inside a group is clearly smaller than space between groups. Squint: the groups should still be there. Add a box or a line only where space cannot do it.
- Every edge lines up with another. Numbers that are compared stand under each other, right-aligned, with figures of one width (`font-variant-numeric: tabular-nums`), the unit in the heading.
- What is happening now has full contrast; past and later step back but stay. Steps of one colour are made in OKLCH, not HSL, so that they look even.
- A rounded box inside a rounded box: the inner radius is the outer one less the gap between them.
- One prominent button, the likely next step. A second one is quiet. A launcher or a toolbar may have many equals.
- Numbers, dividers and steps only where there really is a sequence or a division.

## Controls

- Everything that can be pressed looks it, answers at the touch, and sits near what it changes.
- One action has one name all the way through: the button says Save, the message says Saved. A button says what it will do, never what has been done: 「渡す」, and afterwards 「渡した」.
- A form asks only for what is needed, one column, label above the field, the right keyboard, what is already known filled in. An error stands at the field and says how to put it right, and nothing typed is lost.
- Undo rather than "Are you sure?" wherever it can be undone.
- A way to get help or a person, on every kiosk, form and checkout.

## Every state

Draw them all, not only the full one: empty (what will be here and how to begin), loading, partly loaded, one item, very many, too long a name, wrong, offline, done, not allowed.

| It takes | Show |
|---|---|
| under 1 second | nothing |
| 2 to 10 seconds | a quiet sign of work; for a whole page, its real layout in grey |
| longer | how far it has got, and a way to stop |

## Sizes of the platform

| Platform | Press | Text |
|---|---|---|
| iOS, iPadOS | 44 × 44 pt, never under 28 | body 17 pt, never under 11, grows to 200 % |
| macOS | 28 × 28 pt, never under 20 | 13 pt |
| Android | 48 × 48 dp, 8 dp apart | body 16 sp on 24 |
| Web | 44 × 44 px where you can, never under 24 | body 16 px |

What is pressed most is larger and nearer to the thumb. Use the numbers of one platform in one product.

## Before you call it done

Walk it as the person: does it say what is going on, speak their words, let them go back, keep one thing one way, stop a mistake before it happens, show instead of asking to remember, serve the hundredth time as well as the first, and help when something fails? (Nielsen's ten, in one breath.)

Native iOS: `ios-native.md`. Movement: `motion.md`.
