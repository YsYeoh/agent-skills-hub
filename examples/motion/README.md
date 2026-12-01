# Motion design effect examples

20 self-contained HTML files: one per effect in
[`MOTION-EFFECTS.md`](../../MOTION-EFFECTS.md), each running the effect on a mock product UI.

```sh
open examples/motion/index.html      # macOS
xdg-open examples/motion/index.html  # Linux
```

No server needed. Double-click any file, or start at [`index.html`](index.html), which lists all
twenty in their reel order with their one-line descriptions.

## What a page gives you

- **The stage.** The effect plays on load, and `Replay`, `Loop` and `0.5x / 1x / 2x` control it.
  The interactive ones answer you: tap to fire the burst, push the pointer through the particle
  field, sweep the parallax layers, hover the liquid tile.
- **A measured readout.** Four numbers under the stage, read from the browser: elapsed run time,
  animated node count, the longest delay in the rule set, and the effect's own figure (peak scale,
  peak speed in px/s, typing speed in characters a second, overshoot in pixels, frame rate).
- **The recipe.** Timing, easing, what animates, and the one line that tells you how to rebuild it.
- **Copy panels.** The CSS and, where the effect needs it, the vanilla script.

Zero image tags, zero `url(http...)`, zero data URIs, zero external requests. Everything the page
draws is CSS or a short script you can read in view-source. Canvas is used twice (particles and
line draw), and both draw from numbers in the script rather than from a picture.

## Regenerating

The pages come from `.gen_motion.py` in the repo root. Edit an effect there, then run:

```sh
python3 .gen_motion.py
```

This README is written by that script too, so regenerating cannot wipe it.

## Checking them

These pages are part of the same Impeccable pass as the rest of `examples/`:

```sh
npx impeccable detect examples/ --report-unused-ignores
```

## The four groups

**Transitions** (teal) get you from one screen to the next: zoom through, liquid transition,
mask transition, shape transition, glitch. **Arrival** (amber) is things coming in: pop-in,
shape morph, burst, motion trail, overshoot. **Surface & feel** (blue) is the texture of
movement: particles, parallax, liquid motion, light sweep, impact shake. **Data & type** (rose)
is numbers and words arriving: count-up, kinetic typography, typewriter, flip, line draw.
