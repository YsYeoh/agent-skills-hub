# Website examples

32 self-contained HTML files: one per background style in `DESIGN-KEYWORDS.md` and one per
effect in `DESIGN-EFFECTS.md`.

There is a second set in [`ux/`](ux/README.md): 19 before/after rigs, one per principle in
`UX-PRINCIPLES.md`, each measuring its own difference in the browser.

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

## Reusing one

Copy the labelled rule set into your own page, then adjust the two custom properties the
scaffold uses for contrast: `--ink` (text on light) and the hero's `color` (text over the
style). Check both against the background before you ship it — the full checklist is in
`authored/website-starter/checklist.md`.

## Regenerating

The files are produced by `.gen_examples.py` in the repo root. Run `python3 .gen_examples.py`
after editing a style in either design doc, then commit.
