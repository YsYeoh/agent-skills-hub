# Website examples

32 self-contained HTML files: one per background style in `DESIGN-KEYWORDS.md` and one per
effect in `DESIGN-EFFECTS.md`.

There is a second set in [`ux/`](ux/README.md): 19 before/after rigs, one per principle in
`UX-PRINCIPLES.md`, each measuring its own difference in the browser.

A third set lives in [`launch/`](launch/README.md): 17 live launch video presets, one per item in
`LAUNCH-PRESETS.md`, each running on a mock product UI with a measured readout.

A fourth set lives in [`motion/`](motion/README.md): 20 motion design effects, one per item in
`MOTION-EFFECTS.md`, each running on a mock product UI with a measured readout.

A fifth set lives in [`motion-fixes/`](motion-fixes/README.md): 5 Cheap vs Premium motion fixes, one per item in
`MOTION-FIXES.md`, each toggling the same component between the cheap and premium motion with a measured readout.

## Open one

No server needed. Double-click a file, or:

```sh
open examples/index.html      # macOS
xdg-open examples/index.html  # Linux
```

`index.html` shows all 32 as cards, each card drawn by the same CSS as the file it links to.

## What is inside each file

- One HTML file, one `<style>` block. No build step, no framework, no CDN, no fonts fetched
  over the network, **and no images**: no `<img>`, no `url(...)` data URIs, no `background-image`
  pointing at a file. Every pixel is CSS, or vanilla JS drawing to a canvas.
- The style itself sits in a single rule set labelled with its name. Above it is scaffold
  boilerplate (header, hero, content, footer) you can ignore, and below it the script that
  drives it where there is one.
- 22 of the 22 background styles are pure CSS. All 10 effects now drive themselves with a short
  vanilla JavaScript block (pointer, scroll or canvas), so all ten are marked `CSS + JS` on the
  index; none is longer than the panel it sits in, and there is no library in any of them.
- Each page has a **Copy CSS** (and **Copy JS**) button above the code panel, so taking a
  style into your own project is one click rather than a drag-select.
- Movement respects `prefers-reduced-motion`, and contrast of the copy over the style is
  set per page rather than assumed.

## The effects are the real thing

No library, no screenshots: liquid reveal runs four spring-damped droplets, particle
disintegration samples its text into a few thousand points on a canvas, the cylinder is
eight panels on a real 3D drum, and the tunnel is a projected star field whose streak
length comes from your scroll speed.

## How they were checked

Every file here, plus the 19 rigs in `ux/`, is run through [Impeccable](https://github.com/pbakaus/impeccable)'s
design detector before it is committed:

```sh
npx impeccable detect examples/
```

The first pass over this set returned **559 findings across 53 files** (475 warnings, 84
advisory). The current build returns **0**. What that pass changed:

- the tracked-caps label sitting above every `<h1>` is gone. The heading carries itself, and
  the index number moved to a plain line under the `<h2>`.
- accent bars down the left edge of a box were replaced with a full border and a tint.
- coloured glows (amber buttons, teal text-shadow, navy elevation on a dark hero) became
  neutral elevation.
- every text colour was lifted clear of 4.5:1. `#17b8a6` on white is 2.49:1, so teal text
  now uses `--teal-ink` at 6.39:1, and amber text uses `--amber-ink` at 5.92:1.
- all UI text came up to a 12px floor. There were 135 labels under 11px.
- violet accents were swapped for blue, the one generated hue the detector calls out by name.
- three decorative two-axis grid overlays, two overshoot easings and one wide-tracked
  sentence were removed.

Some rules are **waived in the file rather than fixed**, each with its reason written beside
it as an `<!-- impeccable-disable ... -->` comment: repeating gradients on the textile and
print styles (the texture is the style), grid-line backgrounds on the grid styles, and the
dot-field word on the particle preview. The detector can report a waiver that has stopped
covering anything, so none of them can quietly go stale:

```sh
npx impeccable detect examples/ --report-unused-ignores
```

## Reusing one

Copy the labelled rule set into your own page, then adjust the two custom properties the
scaffold uses for contrast: `--ink` (text on light) and the hero's `color` (text over the
style). Check both against the background before you ship it. The full checklist is in
`authored/website-starter/checklist.md`.

## Regenerating

The files are produced by `.gen_examples.py` in the repo root. Run `python3 .gen_examples.py`
after editing a style in either design doc, then commit.
