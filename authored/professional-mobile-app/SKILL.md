---
name: professional-mobile-app
description: Make a mobile app look professional and different from other apps, distilled from seven design reels (22 backgrounds, 10 hero effects, 19 UX principles, 20 motion effects, 13 microinteractions, 5 motion fixes, 17 launch presets). Use when building or restyling an app screen, onboarding, paywall, empty state or store presentation and it should not look like a template.
license: MIT
---

# Professional mobile app

Use `MOBILE-APP-PROFESSIONAL.md`, the summary of all seven design reels in this hub, to make an app look professional and different. Work layer by layer, in order. The source of truth for each layer is its own doc; this skill only sequences them.

## When to use

- A new app, or a restyle of an existing one, looks like a template or like every competitor.
- A screen needs a background, a hero effect, or motion defaults chosen for it.
- A store listing, launch post or onboarding preview needs to show the product in motion.
- Do not use for document or code quality problems; this skill is only about how the app looks and moves.

## Steps

1. **Surface first.** Pick ONE named background style from `DESIGN-KEYWORDS.md` for the screen family (paper texture, felt, blueprint grids, halftone, blurred photos, grainy gradients and the other sixteen). Keep negative space for the headline and primary action. Never bake text into an image. Reuse the same family across screens so it reads as a brand.
2. **One hero effect, or none.** Pick at most one effect from `DESIGN-EFFECTS.md` per screen. It must pass the reel's three rules: driven by touch or scroll (nothing loops alone), it carries a claim you can state in one sentence, and everything else on the screen stays still. If no claim, skip the effect.
3. **Set the five motion defaults app-wide** from `MOTION-FIXES.md`: ease-out never linear, 200 to 300 ms, lists stagger 40 ms per row, buttons scale to 0.96 on press and spring back, menus grow from the tapped button via transform-origin.
4. **Add microinteractions that match the components** from `UI-ANIMATIONS.md`: sliding tab indicator, counting numbers with tabular numerals, in-place card expansion, icon morphing, slide direction (right forward, left back), gliding sort, live drag shifting, interruptible retargeting, animated undo to the same slot. On touch screens drop the pointer-only two (magnetic buttons, mouse spotlight).
5. **Place the 20 effects in their correct jobs** from `MOTION-EFFECTS.md`: count-up for stats, typewriter for AI chat, line draw for charts, shape transition to hide loads, zoom through for intros, mask transition for opening a detail, burst to reward a tap, light sweep for premium surfaces, impact shake for weight. One effect in its correct place is what "different" usually is.
6. **Check the laws** from `UX-PRINCIPLES.md`: Fitts (primary targets large and thumb-close), Hick (few choices per screen), Doherty (answer under 400 ms), timing under 300 ms, von Restorff (one different item per screen), frequency of use (no animation on actions done dozens of times a day), peak-end (design the success and empty endings). Cut motion before adding more.
7. **Present it in motion** from `LAUNCH-PRESETS.md`: record the real app for store or launch media, one preset per video (push-in, kinetic headline, screen orbit, checklist that types and ticks itself), sized for a steady frame rate on a real device.

## Rules

- Professional is chosen defaults, not more decoration. One named background reused beats a different stock gradient per screen.
- One background family plus one effect per screen. Never two effects, never two loud textures.
- Motion must answer input in the same beat, never make the user re-find something, and direction must mean something.
- Respect reduced motion: keep the state change, drop the travel. Size particle and 3D effects to the weakest target device, not the desktop demo.
- Verify on a real device or a faithful emulator: press a button, reverse an animation mid-flight, undo a deletion, and watch a high-frequency action stay instant.
