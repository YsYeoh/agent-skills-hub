---
name: microinteractions
description: Add the 13 small UI animations from the "13 microinteractions for a better website" reel (button press, tab indicator, number counter, expanding cards, magnetic buttons, mouse spotlight, icon morphing, expanding buttons, slide direction, animated sorting, drag and drop, interruptible animations, animated undo). Use when a site should feel less cheap without changing its design or layout.
license: MIT
---

# Microinteractions

Use the 13 animations in `UI-ANIMATIONS.md` to make an existing design feel better. Same design, same layout, only motion changes.

## When to use

- Buttons, tabs, counters, cards or lists feel flat or cheap.
- A site looks fine but moves cheap.
- Do not use for full-page hero effects (see `DESIGN-EFFECTS.md`) or background styles (see `DESIGN-KEYWORDS.md`).

## Steps

1. Pick the animations that match the components on the page. Do not add all 13 by default.
2. For each pick, paste its reel line as the requirement and its prompt fragment as the build instruction from `UI-ANIMATIONS.md`.
3. Respect the limits: magnetic buttons are desktop only, expanding buttons must also open on focus-visible, counters use tabular numerals.
4. Verify each one in a browser: press, hover, drag, reverse mid-animation, delete and undo. The demo pages in `examples/micro/` are the reference.

## Rules

- Never change design or layout to fix a motion problem first.
- Every animation answers input in the same beat and keeps the user oriented (grow in place, glide rows, return to the same slot).
- Motion direction must mean something (right = forward, left = back).
---
