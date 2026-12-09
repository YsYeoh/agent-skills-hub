# 13 Microinteractions for a Better Website

A working list of **small motion changes that fix a site that "looks fine but moves cheap"**: the companion to [`MOTION-EFFECTS.md`](MOTION-EFFECTS.md) (20 motion effects), [`UX-PRINCIPLES.md`](UX-PRINCIPLES.md) (19 principles) and [`DESIGN-EFFECTS.md`](DESIGN-EFFECTS.md) (10 hero effects). Recorded from the Instagram reel ["13 Microinteractions for a better website"](https://www.instagram.com/reel/DgsEoveSQFd/) (Port 4), downloaded, transcribed and frame-checked 2026-12-09.

83 seconds. The reel opens on the same dashboard twice, "Looks fine. Moves cheap." It then lists thirteen animations in order, each with a before/after demo and a one-line caption, and closes: "Same design, same features. One just feels better. Save these thirteen for your next website."

## The design idea

The reel's claim is that cheapness is a motion problem, not a design problem. Changing the layout would be a bigger change than needed. Three habits fall out of the thirteen:

1. **Answer the input in the same beat.** Button press, magnetic lean, mouse spotlight, interruptible retargeting: every one reacts within the frame of the action, never after a queue.
2. **Never make the user re-find something.** Expanding cards grow in place, animated sorting lets rows glide, animated undo returns to the same slot. Continuity is the point.
3. **Motion direction means something.** Slide direction uses left/right to mean back/forward. The tab indicator slides to the new tab. The number counts to its new value. Nothing moves for decoration alone.

## The 13 at a glance

One live page per animation in [`examples/micro/index.html`](examples/micro/index.html), no images.

## Run it in a browser

Each entry links to a self-contained HTML file that runs on load. Press, hover, drag and toggle the demos to feel each one.

## The 13

| # | Animation | The reel's line | Group | HTML example |
|---|-----------|-----------------|-------|--------------|
| 1 | Button press | When someone clicks a button, it should shrink a little, then spring back. | Press | [open](examples/micro/button-press.html) |
| 2 | Tab indicator | When you switch tabs, slide the highlight over to the new one. | Press | [open](examples/micro/tab-indicator.html) |
| 3 | Number counter | When a number changes, count up to it. | Data | [open](examples/micro/number-counter.html) |
| 4 | Expanding cards | Grow the card from where it already is so people don't lose their place. | Press | [open](examples/micro/expanding-cards.html) |
| 5 | Magnetic buttons | Let the button lean slightly toward the mouse. | Pointer | [open](examples/micro/magnetic-buttons.html) |
| 6 | Mouse spotlight | Light up the exact spot under the mouse. | Pointer | [open](examples/micro/mouse-spotlight.html) |
| 7 | Icon morphing | Let one icon change shape into the next. | Press | [open](examples/micro/icon-morphing.html) |
| 8 | Expanding buttons | Show the label only when someone needs it. | Press | [open](examples/micro/expanding-buttons.html) |
| 9 | Slide direction | Going forward? Slide in from the right. Going back? Slide in from the left. | Press | [open](examples/micro/slide-direction.html) |
| 10 | Animated sorting | When rows change order, let people watch each row move. | Data | [open](examples/micro/animated-sorting.html) |
| 11 | Drag and drop | Move the other items out of the way while the user is still dragging. | Pointer | [open](examples/micro/drag-and-drop.html) |
| 12 | Interruptible animations | If someone changes their mind halfway, react right away. Don't make them wait. | Press | [open](examples/micro/interruptible-animations.html) |
| 13 | Animated undo | When something is deleted, show it leave and show it come back to the same spot. | Data | [open](examples/micro/animated-undo.html) |

### Press

**Button press.** When someone clicks a button, it should shrink a little, then spring back. A button that compresses 4 percent on press and springs back with a short overshoot, so the click lands physically. Prompt fragment: A button that compresses 4 percent on press and springs back with a short overshoot, so the click lands physically.

**Tab indicator.** When you switch tabs, slide the highlight over to the new one. A pill highlight that slides and resizes to the newly selected tab instead of jumping, so the eye follows the change. Prompt fragment: A pill highlight that slides and resizes to the newly selected tab instead of jumping, so the eye follows the change.

**Expanding cards.** Grow the card from where it already is so people don't lose their place. A task card that grows in place from its own size, keeping the surrounding layout anchored so the user keeps their place. Prompt fragment: A task card that grows in place from its own size, keeping the surrounding layout anchored so the user keeps their place.

**Icon morphing.** Let one icon change shape into the next. One icon that rotates 45 degrees and morphs shape into the next over 300 milliseconds instead of swapping instantly. Prompt fragment: One icon that rotates 45 degrees and morphs shape into the next over 300 milliseconds instead of swapping instantly.

**Expanding buttons.** Show the label only when someone needs it. A button that shows only its icon at rest and expands to reveal its label on hover or focus, keeping the bar clean without hiding the action. Prompt fragment: A button that shows only its icon at rest and expands to reveal its label on hover or focus, keeping the bar clean without hiding the action.

**Slide direction.** Going forward? Slide in from the right. Going back? Slide in from the left. A panel that slides in from the right when going forward and from the left when going back, so navigation direction matches movement. Prompt fragment: A panel that slides in from the right when going forward and from the left when going back, so navigation direction matches movement.

**Interruptible animations.** If someone changes their mind halfway, react right away. Don't make them wait. An animation that retargets from its current state when the user reverses mid-move, instead of waiting, then jumping. Prompt fragment: An animation that retargets from its current state when the user reverses mid-move, instead of waiting, then jumping.

### Data

**Number counter.** When a number changes, count up to it. A revenue figure that counts up to its new value with tabular numerals, so digits do not jitter while the value changes. Prompt fragment: A revenue figure that counts up to its new value with tabular numerals, so digits do not jitter while the value changes.

**Animated sorting.** When rows change order, let people watch each row move. Table rows that glide to their new sorted positions instead of disappearing and reappearing, so the reordering is readable. Prompt fragment: Table rows that glide to their new sorted positions instead of disappearing and reappearing, so the reordering is readable.

**Animated undo.** When something is deleted, show it leave and show it come back to the same spot. A deleted row that animates out, then on undo animates back into the exact same spot, so the restored item is findable. Prompt fragment: A deleted row that animates out, then on undo animates back into the exact same spot, so the restored item is findable.

### Pointer

**Magnetic buttons.** Let the button lean slightly toward the mouse. A button that leans up to 10 pixels toward the pointer on desktop, making the target feel responsive without moving it. Prompt fragment: A button that leans up to 10 pixels toward the pointer on desktop, making the target feel responsive without moving it.

**Mouse spotlight.** Light up the exact spot under the mouse. A card surface that lights up around the exact pointer position, so hover feedback is local instead of a flat fill. Prompt fragment: A card surface that lights up around the exact pointer position, so hover feedback is local instead of a flat fill.

**Drag and drop.** Move the other items out of the way while the user is still dragging. A list where sibling items shift out of the way live while an item is dragged, so the drop position is visible before release. Prompt fragment: A list where sibling items shift out of the way live while an item is dragged, so the drop position is visible before release.

## How to use this with an agent

Paste the prompt fragment for the animation you want into your build prompt, with the reel line as the requirement. Example: "Button press: When someone clicks a button, it should shrink to 0.96 then spring back."

## Credits

Names and lines are the reel's own, verified against transcription and frame OCR. Timings taken from frames (scale 0.96, max offset 10px, rotate 45 degrees, 300ms) are the reel's; the HTML implementations are ours.
