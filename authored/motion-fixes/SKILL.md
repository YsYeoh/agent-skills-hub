---
name: motion-fixes
description: Apply the 5 Cheap vs Premium motion fixes from the "5 motion fixes" reel (never linear / ease-out, stagger lists 40ms, button press scale 0.96 + spring, keep it 200-300ms, open menus from the tapped button). Use when an app or site feels cheap and the fix should be motion defaults, not a redesign.
license: MIT
---

# Motion fixes

Use the 5 fixes in `MOTION-FIXES.md` to make the same design feel premium. Same layout, same components, only motion defaults change.

## When to use

- An app looks fine but moves cheap, mechanical or slow.
- Menus appear from nowhere, lists drop all at once, buttons feel dead.
- Do not use for hero background styles (see `DESIGN-KEYWORDS.md`), full-page effects (see `DESIGN-EFFECTS.md`), a component catalogue (see `MOTION-EFFECTS.md`, `UI-ANIMATIONS.md`) or new timings to invent (see `UX-PRINCIPLES.md`).

## Steps

1. Set the five defaults once, app-wide, not per page:
   - Easing: ease-out, `cubic-bezier(0, 0, 0.2, 1)`. Never linear for entrances or exits.
   - Duration: 200 to 300 ms for interface motion. Flag anything at 1000 ms as a wait, not feedback.
   - Lists: stagger 40 ms per row on entrance.
   - Buttons: scale to 0.96 on pointer down, spring back with a slight overshoot on release.
   - Menus and popovers: `transform-origin` at the tapped button, so the surface grows out of the tap.
2. Paste the fix's reel line as the requirement and its prompt fragment from `MOTION-FIXES.md` as the build instruction.
3. Verify in a browser (or on device) by toggling Cheap vs Premium on the same component. The demo pages in `examples/motion-fixes/` are the reference; their readouts measure travel, early/late speed, stagger offset, press scale, settle time and menu origin.

## Rules

- Never fix a motion problem with a redesign first. Change the defaults, then look again.
- Same duration can still feel cheap: 700 ms linear vs 700 ms ease-out is the proof. Curve matters as much as length.
- Respect `prefers-reduced-motion`: keep the state change, drop the travel.
- Frequent actions (used many times a day) get the shortest version, or none. See `UX-PRINCIPLES.md`, frequency of use.
