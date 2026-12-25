# Pictures

On a screen that should make someone want something, the picture is most of the impression. Give this the most time: which one, how it is cut, in what light, how strong its colours are, what stands next to it.

## See all of them first

File names lie, and a folder view is too small to judge. Put every picture you hold on one sheet, each with its size in pixels (`scripts/look.py sheet`). Then see the three or four that stopped you at the size they would have: the full width of the phone.

Name the weak ones and leave them out: blurred, too dark, crowded, from another world. A weak picture does not turn harmless by being small. It pulls down the good one beside it.

The one that shouts is a weak one too. A strong filter gives itself away: violet in the whites, a light rim along the edges, every crumb equally sharp. Toning it down does not mend it. Three makers of nine gave such a loaf the screen, and all six readers who met it said its colours were too much.

## Which one

The one you would stop at. Such pictures tend to have
- the thing itself, being made, worn, held or eaten, near enough to feel the cloth, the crust, the steam;
- one subject, with calm around it (a full shelf says storeroom);
- light from one side, so that one part is bright and another dark;
- a person one would like to be, or a hand that knows what it is doing;
- something only this place has.

Cover the words with your hand. If the picture alone makes you want to know more, that is the one. A strong photograph can carry several screens: the hand, the edge, the surface, each cut from it further down, as long as the pixels last.

## When none is strong enough

Say so and ask for exactly the one you need. An owner with a phone can take it if the order is precise: *the loaf just broken, both hands in the picture, an arm's length away, beside a window in the morning, lamps off, a plain light wall behind, phone upright, a hand's width of air on every side.*

Ask first for what only this place has. Shown real shops and invented ones, every reader told them apart, and by the same three things: the place seen from outside or inside, its people, and a name drawn as a mark. A page with only the goods, however well cut, looks as if there were no shop.

Until it comes, use the best real one, or give the screen to a sentence. A borrowed photograph may hold the place in a draft. On the live page people take it for the shop's own, and the honest note beside it ("photographs are for illustration only") put off three readers of three. Keep every picture one rectangle out of one real photograph. Things put together from cut-out parts, or mirrored and stretched to fill, are the first thing a client calls "AI", whoever made them. A made-up photograph of a real shop, its people or its goods shows something that is not there.

## The cut

The cut is half of the photograph and costs nothing.
- **Cut for the shape it will have.** The first screen of a phone wants an upright picture, about 390 wide and 480 to 700 high. A wide photograph laid across a phone is a strip; go in until an upright piece of it holds.
- **Near enough to feel it, whole enough to know it.** Make three: as it came; the subject filling the frame with its outline still there; only the part that tells it. Look at them side by side at real size. On a first screen the middle one usually wins. A loaf cut off on both sides made hungry people hungrier, and two designers could no longer see that it was a loaf.
- **Walk round the edges.** Half a sign, an elbow, a price tag, a bright spot in a corner: move the cut until the edges are quiet. Writing in the picture is read: a foreign word on a sieve told three readers that this was not the shop's own kitchen.
- **People** are cut through the thigh, the waist or the chest, not at a joint. A missing head looks meant when the picture is close and wide; on a small whole figure it looks like a mistake. Leave air on the side they look or move towards.
- Horizons and shelves are level.
- **Another width wants another cut.** Give the phone and the wide screen a file each (`<picture>`), or set `object-position`, and look at 360, 390, 430, 820 and 1440.
- Two image pixels for every point of screen, or it looks soft: about 800 across for a phone's full width, 1500 to 2000 for half of a wide screen.

## Give it the width, with nothing beside it

On a phone the photograph runs from edge to edge and the words stand under it, or above it. Whatever shares its width halves it and turns it into an illustration of the words. Of the twelve best shops in one trade, not one set words or a smaller photograph beside a photograph, on 24 phone screens. The page its client called dowdy did so on 8 screens of 12, and three readers who did not know of one another each named that as the cause.

- One picture to a screen. If something shows at the bottom edge to say there is more, let it be a line of words, or enough of the next picture to be recognised. A thin dark slice was taken for a mistake by four readers of five.
- Where many must be seen (a catalogue, a gallery), the many are the one thing: same cut, same distance, same ground, same light, same size.
- On a wide screen the picture takes all of it, or one half beside plain ground that holds a line or two and a lot of air.

## Words on a picture

Under it is the safe place, and usually the finer one. On it, when it has a calm part large enough for the words at every width; then measure the contrast against the real pixels behind the letters (`scripts/look.py floor` does). When the words need a dark veil over the whole photograph, you have paid for them with the photograph: move the words. Faces, hands and the thing itself stay free.

## Light and colour between pictures

Pictures from different days quarrel: one yellow from the lamps, one blue from the window, one hard with flash. On one page they should look as if one person had taken them in one morning.
- Bring them together in this order: the whites (something white in each becomes the same white), the darks, then the strength of the colours. Small steps, before and after on one sheet.
- Too much colour looks cheap sooner than anything else. One photograph with four times the saturation of the best on the sheet made its whole page look old. Take a fifth away and look again between the good ones.
- Brown clutter behind a thing ages it: shelves, boxes, lamps. In front of a plain light wall, or one deep colour, the same thing looks new. Cut closer until the clutter is gone.
- What is sold keeps its true colour: cloth, food, paint, skin.
- Black and white rescues a picture whose colours are ruined, and makes strangers into a family. Not where the colour is what people buy.

Try it with `filter: saturate(.8) contrast(1.05) brightness(1.03)`. When it is right, bake it into the file.

## Colour outside the pictures

The pictures bring the colour; the page is the paper. On 31 good shops of one trade, colour outside the photographs covered 0.8 % of the page (the middle value), and photographs covered about half.
- White is a good beginning, and it has a temperature. Lay the ground beside the light in the photograph. Under a warm loaf plain #fff turned cold for three readers of three, "as if another sheet had been glued on"; #f7f4ee under the same loaf pleased all three. All white with weak pictures is only empty; then the picture is what to change.
- A colour comes from somewhere: the cloth, the wall, the sign, the tin. Take it from there, and darken it until letters can be read on it.
- Where colour or pattern is to play, give it one whole band from edge to edge, plain paper before and after, and a few white letters on it at most. The boldest good pages were each held together by one thing: white between the bands, one family of green, or the same darkness throughout.
- How much is a question for doses (`SKILL.md`, 4). Keep everything else the same and go from none to too much.
- Colours that carry a meaning (error, done, selected) are kept apart from colours that please, and never carry the meaning alone.
- Judge a colour where it will stand, at its real size, beside its real neighbours. On its own in a square it lies.

## No photograph

- A tool's picture is its own data: the one number, the chart, the map, drawn from real values.
- A product's picture is its own screen in use, near enough to read one part of it. (App stores ask for the app in use as well.)
- One sentence can hold a screen, set large and well, with nothing else on it.
- Drawings come from one hand throughout, made for this subject, from the client or openly licensed.
- A grey box may hold a place further down while you wait for the picture. As the one thing on a screen it leaves the screen empty.

## Seen small, far away or in passing

Posters, slides, thumbnails, feed ads: one subject, a clear outline, strong light against dark. If you cannot tell what it is when it is small, go nearer or change the picture before you make the words bigger.

- **See it from where they stand.** A sheet looks as many pixels wide as 2700 × its width ÷ the distance: an A2 poster (420 mm) from 3 m is a picture 380 pixels wide on your screen, a thumbnail about 120. Put it on the line-up at that size, among good ones (`--size 380x537`; open museum collections and Wikimedia Commons have posters), and give it three seconds. What you could not read, no passer-by will.
- **Two distances.** For those who pass: the name, the picture, and the four or five facts that decide (which day, where, how much, how to get there). For someone who has stopped and come up to it: all the rest, together at the foot, small, in one size.
- **Each of those facts has a place of its own,** with air around it. People find a fact by where it stands and how it looks. Stacked in one block, in one weight, they melt: one reader of three found neither "free" nor the bus in such a block, and the other two had to search for "free".
- **The day is the largest of the facts,** about twice the height of the others, in a colour that appears nowhere else. On the sheet that was quickest to read, that was one of the reasons for every reader. One more colour holds the rest together.
- **Badges are quick and look cheap.** Six readers of six caught a tilted disc saying "free" at once, and all six gave it as a reason why the sheet looked like a supermarket leaflet. On a sheet without badges three of three caught the day, the place and the bus, and only just the word "free", small at the right-hand edge. So put the fact that decides beside the day and at least half as high. (That last step is our guess; it has not been tried.)

## Icons and marks

One family, one thickness of line, close to the thickness of the letters beside them. Round and pointed shapes are centred by eye, not by the numbers. Other companies' marks stay as they drew them. An icon stands without a word only where everybody knows it (search, close, menu).

## Where each one came from

Write down source, author and licence as you pick a picture up; one you cannot name cannot ship. CC0 and public domain ask for nothing. CC BY asks for the author's name where people can find it; a line at the foot of the page will do. Pictures of the pages you compare with never leave your machine.
