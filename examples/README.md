# Website examples

32 self-contained HTML files: one per background style in `DESIGN-KEYWORDS.md` and one per
effect in `DESIGN-EFFECTS.md`.

## Open one

No server needed. Double-click a file, or:

```sh
open examples/index.html      # macOS
xdg-open examples/index.html  # Linux
```

`index.html` shows every example with its rendered thumbnail and links to each file.

## What is inside each file

- One HTML file, one `<style>` block, no build step, no framework, no CDN, no fonts fetched
  over the network. Works offline from a USB stick.
- The style itself sits in a single rule set near the bottom, labelled with its name. The
  scaffold above it (header, hero, content, footer) is copy-paste boilerplate you can ignore.
- 22 of the 22 background styles are pure CSS. Six of the 10 effects are pure CSS too; the
  other four need a short vanilla JavaScript block because they follow the pointer or the
  scroll position. Those are marked `CSS + JS` on the index and carry a comment.

## Reusing one

Copy the labelled rule set into your own page, then adjust the two custom properties the
scaffold uses for contrast: `--ink` (text on light) and the hero's `color` (text over the
style). Check both against the background before you ship it — the full checklist is in
`authored/website-starter/checklist.md`.

## Regenerating

The files are produced by `.gen_examples.py` in the repo root. Run `python3 .gen_examples.py`
after editing a style in either design doc, then commit.
