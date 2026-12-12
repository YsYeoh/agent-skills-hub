# 5 Motion Fixes: Cheap vs Premium

A working list of **five motion changes that make the same app feel cheap or premium**: the companion to [`UI-ANIMATIONS.md`](UI-ANIMATIONS.md) (13 microinteractions), [`MOTION-EFFECTS.md`](MOTION-EFFECTS.md) (20 motion effects) and [`UX-PRINCIPLES.md`](UX-PRINCIPLES.md) (19 principles). Recorded from the Instagram reel "5 motion fixes" by Ale (UX/UI Design, AI), downloaded, transcribed and frame-checked 2026-12-12. Reel: https://www.instagram.com/reel/Dgw94UMBJPl/

37 seconds. Each fix shows the same phone screen side by side, Cheap vs Premium. Only the motion changes. The reel closes on the same argument as the other motion reels in this hub: the design does not change, the movement does.

## The design idea

Cheap movement is movement nobody chose. Linear timing, everything at once, buttons with no press, a full second of animation, and a menu that appears from nowhere all read as default settings, not as design. The five fixes are all defaults you can set once and forget:

1. **Curve, do not ramp.** Ease-out gives a fast start and a soft stop. Linear gives the same speed throughout, which reads mechanical.
2. **Arrive in order.** A 40 ms stagger per row is enough for the eye to read a list as a sequence instead of a drop.
3. **Answer the tap.** A button that scales to 0.96 and springs back proves the tap registered. No feedback feels dead.
4. **Respect the wait.** 200 to 300 ms is feedback. 1000 ms is waiting.
5. **Grow from the tap.** A menu whose transform-origin is the tapped button keeps cause and effect in one place.

## The 5 at a glance

One live page per fix in [`examples/motion-fixes/index.html`](examples/motion-fixes/index.html), no images. Each page toggles Cheap and Premium on the same markup, with a readout measured in your browser.

## Run it in a browser

Each entry links to a self-contained HTML file that runs on load. Toggle Cheap and Premium on the same component and watch only the motion change.

## The 5

| # | Fix | The reel's line | Cheap | Premium | HTML example |
|---|-----|-----------------|-------|---------|--------------|
| 1 | Never linear | Never linear. Use ease-out instead, a fast start and a soft stop. | Linear 700 ms | Ease-out 700 ms | [open](examples/motion-fixes/never-linear.html) |
| 2 | Stagger lists | Stagger lists. Do not drop everything at once. A few milliseconds apart is enough. | All at once | Stagger 40 ms | [open](examples/motion-fixes/stagger-lists.html) |
| 3 | Buttons need a press | Buttons need a press. Scale down on tap, then spring back. | No feedback | Scale 0.96 + spring | [open](examples/motion-fixes/press-feedback.html) |
| 4 | Keep it short | Keep it short. 200 to 300 milliseconds. Not a full second. | 1000 ms | 250 ms | [open](examples/motion-fixes/keep-it-short.html) |
| 5 | Open menus from the button | Open menus from the button you tapped. The menu grows out of its button. | From the centre | From the button | [open](examples/motion-fixes/menu-from-button.html) |

### Curve

**Never linear.** Never linear. Use ease-out instead, a fast start and a soft stop. The frame shows Linear 700 ms vs ease-out 700 ms for the same travel. Prompt fragment: Use ease-out (cubic-bezier(0, 0, 0.2, 1)) instead of linear for entrances and exits, so motion starts fast and settles soft.

**Keep it short.** Keep it short. 200 to 300 milliseconds. Not a full second. The frame shows 1000 ms vs 250 ms for the same panel. Prompt fragment: Keep interface motion between 200 and 300 ms. A 1000 ms panel animation feels like waiting, not like feedback.

### Sequence

**Stagger lists.** Stagger lists. Do not drop everything at once. A few milliseconds apart is enough. The frame shows "all at once" vs "stagger - 40 ms". Prompt fragment: Stagger list entrances by 40 ms per row, so items arrive in reading order instead of dropping all at once.

### Cause and effect

**Buttons need a press.** Buttons need a press. Scale down on tap, then spring back. No feedback feels dead. The frame shows "no feedback" vs "scale 0.96 + spring". Prompt fragment: Give buttons press feedback: scale to 0.96 on pointer down, then spring back with a slight overshoot on release.

**Open menus from the button.** Open menus from the button you tapped. The menu grows out of its button, not from the centre of the screen. The frame shows "from the centre" vs "from the button". Prompt fragment: Open menus from the tapped button: set transform-origin to the button's position so the menu grows out of where the tap happened.

## How to use this with an agent

Paste the prompt fragment for the fix you want into your build prompt, with the reel line as the requirement, and set it as a default for the whole app, not a per-page choice. Example: "Never linear: every entrance uses ease-out, 200 to 300 ms, lists stagger 40 ms per row, buttons scale to 0.96 on press, menus grow from the tapped button."

## Credits

Names, lines and numbers are the reel's own, verified against transcription and frame checks (ease-out 700 ms, stagger 40 ms, scale 0.96, 200 to 300 ms, 1000 ms vs 250 ms). The HTML implementations are ours. Companion skill: [`authored/motion-fixes/SKILL.md`](authored/motion-fixes/SKILL.md).
