# Launch preset examples

17 self-contained HTML files: one per launch video preset in
[`LAUNCH-PRESETS.md`](../../LAUNCH-PRESETS.md), each running the preset on a mock product UI.

```sh
open examples/launch/index.html      # macOS
xdg-open examples/launch/index.html  # Linux
```

No server needed. Double-click any file, or start at [`index.html`](index.html), which lists all
seventeen in their reel order with their one-line descriptions.

## What a page gives you

- **The stage.** The preset plays it on load, and `Replay`, `Loop` and `0.5x / 1x / 2x` control it.
  The interactive ones respond to you: drag the ring on screen orbit, move the pointer over the
  insights card, hover the cursor field.
- **A measured readout.** Four numbers under the stage, read from the browser: elapsed run time,
  animated node count, the longest delay in the rule set, and the preset's own figure (peak glide
  speed, live tilt, ring angle, typing speed, press length, field frame rate).
- **The recipe.** Timing, easing, what animates, and the one line that tells you how to rebuild it.
- **Copy panels.** The CSS and, where the preset needs it, the vanilla script.

Zero image tags, zero `url(http...)`, zero data URIs, zero external requests. Everything the page
draws is CSS or a short script you can read in view-source.

## Regenerating

The pages come from `.gen_launch.py` in the repo root. Edit a preset there, then run:

```sh
python3 .gen_launch.py
```

## Checking them

These pages are part of the same Impeccable pass as the rest of `examples/`:

```sh
npx impeccable detect examples/ --report-unused-ignores
```

What that pass changed here before the set was committed: the tracked-caps eyebrow above each `<h1>`
is gone (the position now sits in a plain line under the buttons), the index cards lost their accent
bar for a full border plus a numbered chip, the readout placeholders are middle dots rather than em
dashes, grey text under the mock window chrome came up to 5.4:1, the floating panels exchanged their
wide diffuse shadow for a defined edge, the card-glide row became one finite decelerating glide
instead of an infinite marquee, and the drop-into-place export button stopped losing its white label
to the card's own text rule.

Two rules are waived in-file, each with its reason written beside it: `dark-glow` on brand glow
window (the glow is the subject of that preset), and `em-dash-overuse` on the pages whose `<pre>`
source panel carries CSS custom-property tokens. `--report-unused-ignores` reports a waiver that has
stopped covering anything, so neither can quietly go stale.
