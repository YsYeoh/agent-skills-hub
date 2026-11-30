# 19 UX + animation principles

One live before/after rig per principle, from the reel
["19 Principles of UX & Animation (In under 20 seconds)"](https://www.instagram.com/reel/Df7ehKURrLy/) recorded in `UX-PRINCIPLES.md`.

## Open one

No server needed. Double-click a file, or:

```sh
open examples/ux/index.html      # macOS
xdg-open examples/ux/index.html  # Linux
```

`index.html` lists all 19, grouped by theme: motion craft, timing & effort, attention & restraint.

## What each page is

- **A rig, not a picture.** Before and after share one markup block; only the rule set differs. Press
  Before / After, Auto A/B to alternate, Replay to run it again.
- **A measured readout.** Peak movement, animation spread, movement time, decision time and live
  animation counts are all read from the browser at run time. Where a figure is a declaration rather
  than a measurement, its label says so.
- **One file, no network.** No build step, no framework, no CDN, no fonts fetched, **and no images**:
  no `<img>`, no `url(...)`, no data URIs. Every pixel is CSS or vanilla JS.
- **Copy buttons** above the CSS and JS panels, so taking a principle into your own project is one
  click.

## The 19

| # | Principle | Reel caption |
|---|---|---|
| 1 | Exaggeration | Push it further than real life. A wrong passcode shakes the whole lock |
| 2 | Origin awareness | Stuff should grow out of whatever you tapped, not pop in from nowhere |
| 3 | Staggering | Bring things in one after another, not all at once |
| 4 | Squash and stretch | Let it squish and stretch so it feels soft, not stiff |
| 5 | Rubber banding | Pull past the end and it stretches, then springs back |
| 6 | Doherty threshold | Answer in under 400ms or it feels like you're waiting |
| 7 | Anticipation | A little wind-up first tells you what's about to happen |
| 8 | Fitts's law | Bigger and closer is faster to hit. Put the button near the cursor |
| 9 | Slow in, slow out | Nothing real starts or stops instantly. Ease in, ease out |
| 10 | Hick's law | Fewer choices, faster picks. A short menu gets tapped quicker |
| 11 | Follow-through | The details keep moving a beat after the main thing stops |
| 12 | Arcs | Real things move in curves, not straight lines |
| 13 | Von Restorff effect | The one that looks different gets noticed. Make your pick stand out |
| 14 | Timing | Too slow feels laggy, too fast feels jumpy. Keep it under 300ms |
| 15 | Interruptible motion | Let people change their mind mid-animation. A tap reverses it |
| 16 | Secondary action | A small extra motion backs up the main one. The heart bursts |
| 17 | Solid drawing | Give flat UI some depth. The cover tilts toward your cursor |
| 18 | Frequency of use | If people do it 50 times a day, skip the animation |
| 19 | Peak-end rule | People remember the best part and the ending. End on a win |

## How they were checked

These 19 pages are part of the same Impeccable pass as the other 34 (`npx impeccable detect
examples/`), which started at 559 findings and now returns 0. What it changed on the rigs:

- the principle label above each `<h1>` is gone; the count and theme now sit in a plain line
  under the `<h2>`.
- the stage stopped being a card. It is a full-width surface with a rule top and bottom, so
  the demo's own card is the only card on the page instead of a card inside a card. That
  cleared ten nested-container findings at once.
- navy elevation on the dark hero became neutral, and the amber glow on the Fitts target and
  the von Restorff badge went the same way.
- readout labels, captions and axis ticks came up to a 12px floor, and the greys moved from
  2.6:1 to 5.4:1 against their own panel.
- the `Interruptible motion` tab now paints its own navy, so white-on-navy is measured
  against navy rather than against the bar behind it.
- readout placeholders use `…`, not an em dash.

Two rules are waived in-file, both on `em-dash-overuse`: the detector counts the CSS
custom-property tokens inside the `<pre>` source panel as em dashes, so those two pages
report 8 to 29 while their prose carries none. The reason is written into each file.

## Regenerating

The pages come from `.gen_ux.py` in the repo root. Edit a demo there, then run
`python3 .gen_ux.py` and commit.
