# 20 Motion Design Effects You Should Know

A working vocabulary for **what an interface does when it moves**: the companion to
[`DESIGN-KEYWORDS.md`](DESIGN-KEYWORDS.md) (backgrounds), [`DESIGN-EFFECTS.md`](DESIGN-EFFECTS.md)
(hero effects) and [`UX-PRINCIPLES.md`](UX-PRINCIPLES.md) (the rules motion obeys). Recorded from
the Instagram reel ["20 Motion Design Effects You Should Know (In under 20 seconds)"](https://www.instagram.com/reel/DgYO7KYRrdQ/)
by **@charles.unemployed**, downloaded, transcribed and frame-checked 2026-12-01.

Nineteen seconds, 720×1280, a two-column numbered list filling in 1 to 20 while a demo runs in the
middle of the frame. The audio only reads the names, so everything below came off 75 frames: each
item's number, its demo, and the one-line caption underneath saying where it belongs. The reel ends
on *"Follow for part two"*.

## The design idea

The reel's argument is in its captions. Every one of the twenty is filed under a *place* rather
than a look: great for intros, for new messages, for switching products, for stats, for backgrounds,
for opening a project, for big headlines, for icon swaps. That is the through-line, and three
habits fall out of it:

1. **A named state on both sides.** Zoom through gets you from a library to a project. Mask
   transition grows one specific card into one specific page. Flip shows the other face of the same
   object. Nothing here is motion between two unspecified points, which is what separates an effect
   from a wiggle.
2. **The movement carries weight, and the captions say so.** *Makes it feel fast*, *feels less
   robotic*, *gives it weight*, *rewards a tap*. Overshoot, motion trail and impact shake are not
   decoration: they are the difference between an interface that reacts and one that merely changes.
3. **Half the list is a restriction.** Particles are for backgrounds, light sweep is one pass, kinetic
   typography is for a big headline, typewriter is for a reply someone is waiting on. The caption
   under each demo is as much a limit as a suggestion, and the failures come from ignoring it.

It is the same position Charles Liu's other two reels take, one level down: his
[22 backgrounds](DESIGN-KEYWORDS.md) are about surfaces, his
[10 website effects](DESIGN-EFFECTS.md) are about hero moments, and these twenty are about the
element-level moves a page makes while you are using it.

## The 20 at a glance

One live page per effect, each running on a mock product UI with a measured readout — open
[`examples/motion/index.html`](examples/motion/index.html).

## Run it in a browser

Each effect links to a working page: one self-contained HTML file, no build step, no framework, no
network request, no images. The stage plays the effect on load, and **Replay**, **Loop** and
`0.5x / 1x / 2x` control it. The ones that take input really take it: tap to fire the burst, push
the pointer through the particle field, sweep the parallax layers, hover the liquid tile.

The four numbers under each stage are read out of your browser rather than typed into the markup:
elapsed run time, animated node count, the longest delay in the rule set, and the effect's own
measurement — peak scale, peak speed in px/s, typing speed in characters a second, overshoot in
pixels, frame rate, percent of the path drawn.

Regenerate the whole set with `python3 .gen_motion.py`.

## The 20

| #  | Effect              | The reel's line        | Group          | HTML example |
|----|---------------------|------------------------|----------------|--------------|
| 1  | Zoom through        | Great for intros       | Transitions    | [open](examples/motion/zoom-through.html) |
| 2  | Pop-in              | For new messages       | Arrival        | [open](examples/motion/pop-in.html) |
| 3  | Liquid transition   | For switching products | Transitions    | [open](examples/motion/liquid-transition.html) |
| 4  | Count-up            | Great for stats        | Data & type    | [open](examples/motion/count-up.html) |
| 5  | Particles           | For backgrounds        | Surface & feel | [open](examples/motion/particles.html) |
| 6  | Mask transition     | For opening a project  | Transitions    | [open](examples/motion/mask-transition.html) |
| 7  | Kinetic typography  | Great for big headlines| Data & type    | [open](examples/motion/kinetic-type.html) |
| 8  | Shape morph         | For icon swaps         | Arrival        | [open](examples/motion/shape-morph.html) |
| 9  | Parallax            | Fakes 3D depth         | Surface & feel | [open](examples/motion/parallax.html) |
| 10 | Glitch              | For edgy brands        | Transitions    | [open](examples/motion/glitch.html) |
| 11 | Burst               | Rewards a tap          | Arrival        | [open](examples/motion/burst.html) |
| 12 | Shape transition    | Hides the page load    | Transitions    | [open](examples/motion/shape-transition.html) |
| 13 | Typewriter          | For AI chat replies    | Data & type    | [open](examples/motion/typewriter.html) |
| 14 | Motion trail        | Makes it feel fast     | Arrival        | [open](examples/motion/motion-trail.html) |
| 15 | Flip                | Saves space            | Data & type    | [open](examples/motion/flip.html) |
| 16 | Liquid motion       | For hover effects      | Surface & feel | [open](examples/motion/liquid-motion.html) |
| 17 | Line draw           | Great for charts       | Data & type    | [open](examples/motion/line-draw.html) |
| 18 | Overshoot           | Feels less robotic     | Arrival        | [open](examples/motion/overshoot.html) |
| 19 | Light sweep         | Feels premium          | Surface & feel | [open](examples/motion/light-sweep.html) |
| 20 | Impact shake        | Gives it weight        | Surface & feel | [open](examples/motion/impact-shake.html) |

The order in the table is the reel's; the four groups it names are unpacked below.

---

## The four groups

The reel runs 1 to 20 with no grouping; these four are ours, and they are how the twenty are
organised on the index page. **Transitions** get you from one screen to the next, **Arrival** is
things coming in, **Surface & feel** is the texture of movement, **Data & type** is numbers and
words arriving. Five in each, and each item below keeps its reel caption.

### Transitions (five)

Getting from one screen to the next without a cut. All five are teal on the index.

**1. Zoom through** — *"Great for intros"*. The front screen rips past the camera and the page
behind it is already the page you land on: two layers, one accelerating scale, and the layer
beneath settling from slightly too large down to normal so the landing feels caught rather than
stopped.
`camera ripping through a full-bleed screen into the page behind it, one continuous push, no cut,
intro only` · built with CSS `transform: scale()` on an accelerating curve, the layer beneath
counter-scaling.

**3. Liquid transition** — *"For switching products"*. The next screen pours in behind a rounded lip
that bulges ahead of the wipe. Four stops on a `clip-path: circle()` instead of two is what makes
the edge travel at a changing speed, and the coloured lip running the same journey with a
`border-radius` that never repeats is what stops it looking like a ruler was drawn across the page.
`two product screens joined by a rounded liquid lip that bulges ahead of the wipe` · built with
`clip-path: circle()` keyframes plus a morphing `border-radius` disc.

**6. Mask transition** — *"For opening a project"*. The card you clicked grows out of its own frame
until it is the page. Both states are the same element: the project is already there, clipped to the
size of the card it sits in, so opening it is one `inset()` tween and there is no moment where the
list is replaced by its detail.
`a project card growing out of its own thumbnail until it is the full page` · built with
`clip-path: inset(... round ...)` tweened from card-sized to full bleed.

**10. Glitch** — *"For edgy brands"*. The channels tear apart for a beat, so the headline arrives
like a signal breaking up. Two pseudo-elements repeat the word in cyan and red with
`mix-blend-mode: multiply`, so the overlap is black again and only the offset shows as fringe, and
`steps()` easing is what makes it digital, because the channels jump rather than glide.
`headline with cyan and red channels tearing apart for a beat, steps easing, used once` · built with
pseudo-elements, `mix-blend-mode`, `steps()` easing.

**12. Shape transition** — *"Hides the page load"*. The spinner does not disappear: it turns into
the first block of the content it was hiding. The morph runs on matched point counts, then the
loader scales to nothing on the exact frame the first content block starts arriving, so there is
never a screen holding both a loader and its result.
`the loading spinner morphing into the first block of the content it was hiding` · built with a
polygon morph into a staggered reveal on the same timeline.

### Arrival (five)

Things coming in. Amber on the index.

**2. Pop-in** — *"For new messages"*. Bubbles arrive one at a time, each growing out of the corner it
was sent from. The overshoot lives in the easing curve rather than in a second animation, so nothing
can settle before it has finished bouncing, and the list keeps reading as a list that is still being
written.
`chat bubbles popping in one at a time from the corner they were sent from, slight overshoot on
landing` · built with keyframes plus one delay custom property per item.

**8. Shape morph** — *"For icon swaps"*. One shape flows into the next without a cut, so a swap reads
as a change rather than a reload. Three polygons with identical point counts, interpolated by the
browser: match the counts and it flows, mismatch them and it snaps halfway through.
`one solid shape flowing into the next through matched polygons, for an icon swap` · built with
`clip-path: polygon()` between matched-point shapes.

**11. Burst** — *"Rewards a tap"*. The tap pays you back: sparks fire from the exact point you
pressed. Every spark is one element rotated to its own angle, so the fan needs no script at all,
the angle lives in a custom property and the keyframe just runs along it. It is a confirmation with
a flourish, so the button still has to say what happened afterwards.
`a fan of sparks firing from the exact point of the press, then gone` · built with rotated spans
with a per-spark angle custom property.

**14. Motion trail** — *"Makes it feel fast"*. A fast thing drags its own history behind it, which is
what makes it read as speed. The trail is six copies running the same keyframes 60ms apart, so it
can never disagree with the lead: they are the same animation in the past. Cheap, phone-friendly,
and legible in a way a blur is not.
`a fast dot dragging six ghosts of itself, delay-per-copy trail` · built with one keyframe, N
copies, `animation-delay` per copy.

**18. Overshoot** — *"Feels less robotic"*. It goes a little past where it belongs, then settles, and
the tiny mistake is what makes it feel human. The overrun is one extra stop in the keyframe rather
than a second animation, so the settle cannot start before the overrun ends, and the readout samples
the live transform to report how far past the resting point it actually got.
`a card landing slightly past its slot and settling back` · built with one keyframe stop beyond the
target, then back.

### Surface & feel (five)

The texture of movement: what a section feels like while something is happening in it. Blue on the
index.

**5. Particles** — *"For backgrounds"*. A drifting field of points gives a section a surface without
a single image file. Every point carries its own velocity, wraps at the edge rather than bouncing,
and is pushed away from the pointer inside a small radius. The reel files it under backgrounds, and
it is the one item on this list that responds to nothing you do to it.
`a field of drifting dark points behind the headline, no image, constant slow drift` · built with
canvas 2D, one loop, drawn at device pixel ratio.

**9. Parallax** — *"Fakes 3D depth"*. Three layers, three speeds: depth is just disagreement between
them. Nothing here is 3D, each layer is a flat div whose translate is the pointer offset times a
depth factor, and the illusion is entirely in the ratios being different. The reel's caption is the
honest description.
`three flat layers moving at three speeds under the pointer, faking depth without 3D` · built with
pointer offset multiplied by a per-layer depth factor, clamped.

**16. Liquid motion** — *"For hover effects"*. The fill does not fade in, it pours: the hover state
arrives like liquid finding the corners. The merge is the goo trick, blur the group, push the
contrast, and overlapping circles fuse instead of overlapping. The label stays outside the goo layer,
because text put through that filter stops being text.
`hover fill rising as three gooey blobs that merge, label held outside the filter` · built with
`filter: blur() contrast()` on a group of solid circles.

**19. Light sweep** — *"Feels premium"*. One highlight crosses the surface: cheap, and it reads as
polished. The sheen is a gradient transparent at both edges so it has no start you can catch, skewed
rather than rotated so the angle holds as it crosses, and run twice rather than looped. The reason
this effect gets ruined is scarcity, and scarcity is the whole effect.
`one warm highlight crossing a dark price card twice, then stopping` · built with a pseudo-element
sheen with a finite iteration count.

**20. Impact shake** — *"Gives it weight"*. The hit lands, then the shock runs down through everything
below it. The decay is baked into the keyframe stops, so the amplitude falls off exactly once and
stops; the rows underneath get the same animation later and smaller, which is the follow-through. It
is the last item on the list and its reason is the shortest of the twenty.
`a confirmation card shaking with a decaying swing, rows below shaking later and smaller` · built
with decaying keyframe stops plus delayed, reduced copies below.

### Data & type (five)

Numbers and words arriving. Rose on the index.

**4. Count-up** — *"Great for stats"*. The figure runs up to its value, so you watch the number
arrive instead of reading it. The ease-out is applied to the value rather than to the element, which
is why the last digits land slowly exactly where the eye has already committed.
`dashboard figures running up from zero to their values, ease-out landing on the last digits` ·
built with one `requestAnimationFrame` loop writing `textContent`, ease-out on the number.

**7. Kinetic typography** — *"Great for big headlines"*. The headline arrives word by word, each one
lifted out of the line it belongs to. Every word sits in a box with `overflow: hidden`, so it is a
reveal rather than a move: the word is never anywhere it should not be seen. Odd words rise, even
words drop, which is the difference between a headline assembling itself and a headline fading in.
`headline words revealed from clipped boxes, alternating rise and drop, one line only` · built with
clipped word wrappers and a staggered `translateY`.

**13. Typewriter** — *"For AI chat replies"*. Text writes itself at the speed a person could have
typed it, so the answer looks live. The thinking phase is three CSS dots rather than a stall, which
makes the pause part of the design, and the readout reports the rate the loop actually achieved
between the first and last character.
`assistant reply typing itself at 42 characters a second after a thinking pause` · built with
`setInterval` appending characters and CSS dots for the wait.

**15. Flip** — *"Saves space"*. Two faces of one card: it turns instead of loading, so the content
set feels twice as big. One `preserve-3d` container, two faces, the back one pre-rotated 180 degrees,
and a hold in the middle of the keyframe so you get time to read the face you turned to.
`a card turning to show its back face instead of loading a second panel` · built with
`transform-style: preserve-3d` and `backface-visibility: hidden`.

**17. Line draw** — *"Great for charts"*. The chart draws itself, so the trend is narrated rather
than presented. The line is walked point by point rather than a stroke being stretched, which keeps
the head dot exactly on the front of what has been drawn so far and lets the filled area follow the
same progress. The numbers around it stay DOM text, because a number drawn into a canvas is an image
of a number.
`the chart drawing itself point by point with the head dot riding the line` · built with a canvas
path walked by arc length, area fill following the same progress.

---

## Using them together

These are element-level moves, so they sit *under* the other three references rather than beside
them:

- [`DESIGN-KEYWORDS.md`](DESIGN-KEYWORDS.md) sets the **surface** of a section (22 backgrounds).
- [`DESIGN-EFFECTS.md`](DESIGN-EFFECTS.md) sets the **hero moment** (10 website effects).
- This list sets what **individual components** do when something happens to them.
- [`UX-PRINCIPLES.md`](UX-PRINCIPLES.md) is the check you run last: does the motion earn its
  milliseconds, is it interruptible, would you skip it on the fiftieth use.

The restraint rules carry across all four: one background per page, one hero effect per page, and one
of *these* per moment. Six animated elements on one screen is not a busier page, it is an unreadable
one — see the avoid-pairing note at the bottom of
[`DESIGN-KEYWORDS.md`](DESIGN-KEYWORDS.md).

## Credits

Effect names, their order and their captions are @charles.unemployed's reel, read off its frames;
the groupings, the descriptions, the timings and the code are ours. The names were confirmed against
the audio, which reads all twenty in sequence and closes with "Follow for part two".

The demo insets in the reel run on recognisable product UI (a crypto wallet, a chat builder, a
ticket card, a cart total), which is the reel's own point: every effect is shown doing a job inside
a real interface rather than floating in a demo reel of its own.
