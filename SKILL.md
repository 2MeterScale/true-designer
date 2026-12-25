---
name: true-designer
description: 'Use when designing, restyling or reviewing anything people look at or tap (web pages, app screens, mockups, ads, posters, slides, thumbnails, dashboards, forms, UI animation), in English or Japanese, when no visual references were given, when asked for something "premium", "clean", "smart" or "not AI-made", or when a result looks dull, dowdy, generic, crowded or templated although every check passes. デザインする、画面、ホームページ、LP、ポスター、スライド、広告、アイキャッチ、UI を作る、見直す時。「おしゃれに」「高級感」「AI っぽくない」、ダサい、野暮ったい、ありきたり、ごちゃごちゃ、読みにくい、テンプレっぽい時。'
license: MIT
compatibility: Needs a way to turn the design into an image at real size (any headless browser) and to look at that image. scripts/look.py uses Python 3 and an installed Chromium-family browser, nothing else. Fresh sessions or sub-agents as readers are optional; see references/harnesses.md.
metadata:
  language: en (body), en+ja (triggers)
---

# True designer

A page is good when a stranger wants to go on, and finds what they came for. No list of rules can tell you whether it is. Looking can.

A client once called a page dowdy on which every number was right: sizes, contrast, spacing, edges. What mended it, within the hour, was looking. Twelve of the best pages of that kind went on one sheet with ours between them; one photograph got the whole screen; things were taken away three times. So look first, make, look again. Measuring comes last, and proves only that nothing is broken.

The brief and the client's own material come first, then the platform's rules, then this skill. Where your eyes disagree with this text, follow your eyes and say so.

## Two questions before you draw

**One screen, or a whole house?** When people will walk from page to page (a site, an app, an order), settle what is in it and how one gets about before anything has a look: `references/house.md`.

**What is this screen for?** Ask it for each screen; one site has several kinds, and they want opposite things.

| The screen | For example | Give it to | Always in view | Goes first |
|---|---|---|---|---|
| **makes you want** | a shop's front page, a landing page, an ad | one picture, or one sentence | whose it is, and the ways on, beginning with the one most people use | facts that can wait one screen |
| **lets you do** | a form, a dashboard, an app, a kiosk | the answer or the next step | all that is needed to decide, so nobody has to leave the screen or remember | boxes, ornament, labels that repeat |
| **is read** | an article, a guide, a contract | the text | where I am, the way back | whatever stands beside the column |
| **is passed by** | a poster, a slide, a thumbnail | the name of the thing and one image | what, when, where, how much, readable from where they stand | to the foot, small, in one block: all that a passer-by cannot take in |

## The work

### 1. Stand beside the best

Find the best of this kind: the three to twelve that others in the trade envy. Typical ones teach you to be typical. If the whole trade is poor, go next door: a bakery can learn from a perfume house, a form from a good bank. For a tool, take the ones professionals refuse to give up.

Open them at the size people will meet yours (a phone is about 390 × 844), get their cookie and newsletter windows out of the way, and put their first screens on one sheet. The script does that; there is no need to read it:

```
python3 scripts/look.py lineup best.png https://one.example https://two.example      # their first screens on one sheet
python3 scripts/look.py lineup now.png best-screens/*.png mine.html                   # yours among them: pages or pictures; --size 1024x768, --screens 5, --blind
python3 scripts/look.py sheet photos.png photos/*                                     # everything you hold, with its sizes
python3 scripts/look.py floor mine.html                                               # the measuring, last
```

Look at the sheet, then write down:
- what each shows first, and how many things are on the screen;
- what they leave out that you were about to put in;
- the uniform of the trade: what most of them share. (Small bakeries: cream paper, a brush letter, brown.)

Start from what you find good there. A maker who starts from a list of things to avoid runs to the opposite fault: one fled the cream paper and got a white as cold as an office.

From now on your screen stands in the middle of that sheet whenever you look at it. Alone, everything looks fine. Each time ask: **what is on ours that is on none of theirs?** That is usually what is wrong.

### 2. One thing

Lay out what you really hold: every photograph, every number, every sentence. Pick the strongest and give it the screen. For most things people should want, it is a photograph; choosing, cutting and lighting it is most of the job: `references/pictures.md`.

The rest helps that one thing or goes to the next screen. Having a job is a reason to be on the page. It is not a reason to be on this screen. A front page is a row of such screens, each answering what a stranger asks next: what is this, is it for me, what does it cost, where and when, how do I get it.

Look at the row as a row, five of your screens above five of the best (`--screens 5`). Pages fall asleep in the second half, where the tables stand one after another; readers call that "office paperwork". There, too, every screen has its one thing, and a picture between two answers wakes it up. What people come to check (days, hours, place, the way) stands together, once, in one small table. What only a few need (a class, a parcel service) gets a line and a link. The way on that most people use is on the first screen and comes back once, where the wish is strongest, usually after the prices; a telephone number on five screens of six was called pushy by three readers of three.

**Whose is it?** Put a rival's name on the screen. If it still fits, you have made the uniform, however tidy. Wear as much of it as tells people what kind of place this is, then let one thing that only they have lead: the sentence no rival could say, the hand, the door, the one odd fact. It is often lying in the brief as a detail or an apology: "I work alone, so a chair takes me three weeks" says more than "made with care". Let people know first what it is about: an apology that opened a screen made two readers of three stop short.

### 3. Take away until it breaks, then put the last thing back

Take one thing out, take a picture, lay it beside the picture before. Do it again. It has broken when a stranger could no longer say what this is or where to go; on a tool, when they would have to leave the screen to decide. Put back the last thing you took. First drafts usually have three rounds in them.

A screen is loud by the number of things that call at once, not by the amount of colour in it.

With five things left, every one of them is seen. Go over them one at a time, enlarged: the cut of the picture, the letters and where the line breaks (`references/type.md`), the words (`references/words.md`), one margin, one thickness of line.

### 4. How much? Make doses

How much colour, pattern, ornament or movement is not worth arguing about. Make the same screen five times, from none to clearly too much, changing that one thing only, and lay them in a row. Ten different designs only start the discussion again; five doses of one can be pointed at.

Dose the area first, then the strength. For a colour or a pattern: none; one word or line; one band; half the screen; all of it. The last is there to be too much. If you like the last one, the row ended too early.

Then put the two middle ones into the line-up and choose there. One maker took the second quietest from the row alone and got the uniform again; another took the last and got a black slab. The right one still leaves the one thing first, and you would notice if it were gone. Hand over the row with your choice marked: how much is the client's to say as well.

### 5. Still dull? Split the cause

Swap the halves: their picture in your frame, your picture in their frame, on one sheet with both originals. The half that stays dull wherever it goes is the one at fault. (Their pictures stay on your machine.) Then ask strangers what spoils it.

### 6. The floor

Now measure: contrast, sizes, targets, line breaks, Japanese setting, widths. `references/floor.md`, most of it done by `scripts/look.py floor`. It says what is broken. It never says that anything is good, so it gives no score.

## Strangers

A stranger has not read the brief, your notes or this skill, and is not told which screen is yours. In an agent tool that is a fresh session with nothing but the picture. One that shares your project's notes already knows the answer you hope for: ask it what it knew, and trust only what it says against you.

Give them the picture at real size, someone to be, and an errand: "You are 34. It is Saturday. You need a cake for Monday." Or your screen mixed among good ones, unmarked. Ask what this is, what they would do next, which one they would go into, and what spoils it. Do not ask for marks out of ten. Write down their words as they come.

Ask the kind of person it is for, and also someone who makes such things: on that dowdy page the first kind named the old brown photographs, the second kind named the arrangement, and both were right. An AI reader finds what spoils a page. It is poor at foretelling which of two pages people will like, so let a real person look whenever one can.

## What you hand over

The page, and what lets somebody else judge it:
1. the line-up: your screen among the best at the same size, one picture;
2. the row of doses, your choice marked;
3. what the strangers said, in their words, the worst first;
4. what you moved to another screen or left out, and everything you made up (prices, names, dates) for the client to confirm.

"I looked and it is good" does not count. Everybody writes that.

**In a hurry:** three of the best, one picture, one line, the ways on; take away twice; three doses; floor; line-up. The acts shrink, the line-up stays.

**Reviewing someone else's:** say which kind of screen it is, put it in a line-up, name what is on it and on none of the best. Then make the one change that would help most and show before and after. One picture says more than twenty findings.

## Open when you need it

| File | For |
|---|---|
| `references/pictures.md` | any screen with a photograph, and any that should have one; colour |
| `references/house.md` | more than one screen |
| `references/type.md` | setting English and Japanese |
| `references/words.md` | headlines, labels, voice, 読点 |
| `references/use.md` | forms, dashboards, apps, kiosks: controls, states, density, platform sizes |
| `references/motion.md` | anything that moves |
| `references/ios-native.md` | native iOS and iPadOS |
| `references/floor.md` | the measuring at the end |
| `references/harnesses.md` | only when you do not know how your agent tool starts a fresh reader or makes a picture of a page |
| `references/sources.md` | where a number or claim comes from |
