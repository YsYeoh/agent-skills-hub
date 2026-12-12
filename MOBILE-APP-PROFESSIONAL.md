# Make an App Look Professional and Different: Summary of All Design Reels Sent

One summary of every design reel sent for this hub that is about how an app or site looks and moves, distilled into one rulebook for making a mobile app look professional and different from the others. Compiled 2026-12-12 from the reels already recorded in this hub. Where a line is a reel's own wording it is quoted; the mobile-app application, the order and the checklists are ours.

## The reels this summarises

| # | Reel | Recorded in this hub as | Its one-sentence claim |
|---|------|--------------------------|------------------------|
| 1 | 22 Backgrounds to Make Designs Less Flat (Charles Liu) | `DESIGN-KEYWORDS.md`, skill "Website backgrounds" | A flat background is why a design looks cheap; a named texture or pattern fixes it in one prompt. |
| 2 | 10 Website Effects That Don't Feel Like AI Slop (Charles Liu, @charles.unemployed) | `DESIGN-EFFECTS.md` | Decorative motion is the AI-slop tell; an effect must be driven by the user, carry a claim, and leave everything else still. |
| 3 | 19 Principles of UX and Animation (useamoeba co-founder) | `UX-PRINCIPLES.md` | Motion has laws (Fitts, Hick, Doherty, peak-end); knowing when to skip the animation is one of them. |
| 4 | 20 Motion Design Effects You Should Know (Charles Liu) | `MOTION-EFFECTS.md` | Every effect has one correct job (count-up for stats, typewriter for AI chat); use it there, nowhere else. |
| 5 | 13 Microinteractions for a Better Website (Port 4) | `UI-ANIMATIONS.md`, skill `authored/microinteractions` | Your website does not look cheap, it moves cheap; thirteen small answers to input fix it without a redesign. |
| 6 | 5 Motion Fixes (Ale, UX/UI Design and AI) | `MOTION-FIXES.md`, skill `authored/motion-fixes` | The same screen feels cheap or premium from five motion defaults: curve, stagger, press, duration, origin. |
| 7 | 17 Launch Video Presets Your AI Can Make (wevimotion) | `LAUNCH-PRESETS.md` | You can present a product in motion from a real UI and a timing recipe; no timeline, no designer, no Blender. |

Not included: "7 AI-agent 3D tools" (`AGENT-3D-TOOLS.md`). It is about building 3D assets with agents, not about how an app looks, so it is left out of this summary on purpose.

The through-line of all seven is the same sentence, said seven ways: **same design, same layout, one just feels better.** Professional does not come from more decoration. It comes from chosen defaults, and different does not come from copying a popular app. It comes from one or two named choices (a background texture, one hero effect, one signature motion) that no template ships with.

## The rulebook: seven layers, in the order to apply them

Apply them top to bottom. Each layer is cheap to set once and expensive to retrofit.

### 1. Surface: never ship a flat background

From reel 1. Pick ONE named background style per screen family and paste its full prompt; do not describe it vaguely ("nice gradient" gives you default slop).

- Textures that add craft at almost no cost: paper texture, felt texture, speckled graphite, grainy gradients, grass texture, stippled gradients.
- Structure that adds credibility: blueprint grids, contour lines, halftone, square-dot grids, fluted glass.
- Depth that photographs well on a phone: blurred photos, cloud sky, single-hue landscapes, thermal gradients, iridescent shapes.
- Digital-native styles: dithered images, pixel mosaics, ASCII and pixels, lens distortion, water ripples.

Rules from the reel's doc: titles are rendered in layout, never baked into an image; pick the text side and keep negative space where the headline and buttons sit; do not pair two loud textures on one screen. On mobile this is your onboarding, paywall, empty-state and hero surface. One texture, reused, reads as a brand. A different stock gradient on every screen reads as a template.

### 2. Hero effect: one effect per screen, driven by the user, carrying a claim

From reel 2. Three rules before any effect is allowed:

1. **Input is physical.** Cursor, touch, scroll or drag drives it. Nothing loops on its own. On mobile: the swipe, the drag and the scroll position are your inputs.
2. **The effect carries a claim.** 150,000 particles proves rendering power; a 3D flythrough proves the page is real 3D. If you cannot state what the effect proves, cut it.
3. **Everything else stays still.** Near-empty page, one heading, one effect. The stillness around the effect is what makes it look expensive.

The ten effects (liquid cursor reveal, 3D page flythrough, object click momentum, particle disintegration, genie scroll, 3D product flip, hyperspace tunnel, clip-path reveal, cylinder carousel, agentic build) translate to mobile as: touch-reveal masks, scroll-tilt cards, draggable elements with momentum, a word that disintegrates into particles under the finger, cards that pinch and snap on scroll, a product you spin with a swipe, a media tunnel on scroll, a mask that grows from a line to full screen, a 3D drum carousel, and blocks that assemble themselves as you scroll an onboarding story. One background (layer 1) plus one effect (this layer) per screen. Never two effects.

### 3. Motion defaults: the five Cheap vs Premium fixes

From reel 6, set these as app-wide defaults, not per page:

1. **Never linear.** Ease-out (`cubic-bezier(0, 0, 0.2, 1)`): fast start, soft stop. The reel proves it at equal duration, 700 ms linear vs 700 ms ease-out.
2. **Stagger lists 40 ms.** Rows arrive in reading order, a few milliseconds apart, never all at once.
3. **Buttons need a press.** Scale to 0.96 on touch-down, spring back on release. No feedback feels dead, and on a phone the press is the only proof the tap registered.
4. **Keep it 200 to 300 ms.** 250 ms is feedback; 1000 ms is waiting.
5. **Open menus from the tapped button.** Set the origin to the button so the menu grows out of the tap, not from the screen centre.

### 4. Microinteractions: answer every input in the same beat

From reel 5, the thirteen small animations. Pick the ones that match your components; do not add all thirteen by default.

- Button press (scale 0.96, spring back), tab indicator that slides instead of jumping, number counter with tabular numerals so digits do not jitter, expanding cards that grow in place, magnetic lean (desktop pointer only; on mobile, skip it), mouse spotlight (pointer only), icon morphing (rotate 45 degrees over 300 ms instead of swapping), expanding buttons that reveal their label on focus, slide direction (right means forward, left means back), animated sorting (rows glide to their new order), drag and drop (siblings shift live), interruptible animations (reverse mid-move, never queue), animated undo (a deleted item returns to the same slot).

Mobile translation: on touch screens keep press, tab slide, counter, in-place expand, icon morph, slide direction, sorting glide, drag shift, interruptible retargeting and animated undo. Drop the two pointer-only ones. The three habits underneath all thirteen still hold on mobile: answer input in the same beat, never make the user re-find something, and let direction mean something.

### 5. The 20 effects have 20 jobs: use each in its place only

From reel 4. This is your catalogue for "different", because each effect is tied to one moment in an app:

| Moment in an app | Effect | Reel's line |
|------------------|--------|-------------|
| Opening / intro | Zoom through | Great for intros |
| New message arrives | Pop-in | For new messages |
| Switching a product or plan | Liquid transition | For switching products |
| Showing a stat | Count-up | Great for stats |
| Background ambience | Particles | For backgrounds |
| Opening a project or detail | Mask transition | For opening a project |
| Big headline | Kinetic typography | Great for big headlines |
| Swapping an icon | Shape morph | For icon swaps |
| Faking depth | Parallax | Fakes 3D depth |
| Edgy brand moment | Glitch | For edgy brands |
| Rewarding a tap | Burst | Rewards a tap |
| Hiding a load | Shape transition | Hides the page load |
| AI or chat reply | Typewriter | For AI chat replies |
| Making a move feel fast | Motion trail | Makes it feel fast |
| Saving space | Flip | Saves space |
| Hover / press surface | Liquid motion | For hover effects |
| Chart drawing itself | Line draw | Great for charts |
| De-robotising a move | Overshoot | Feels less robotic |
| Premium surface | Light sweep | Feels premium |
| Giving a drop weight | Impact shake | Gives it weight |

Different from other apps usually means one of these, done in its correct place, where competitors use the generic fade. It does not mean using five of them on one screen.

### 6. Principles: the laws, and when to break the animation entirely

From reel 3, the nineteen principles grouped as the doc groups them:

- **Motion craft:** exaggeration (push further than real life), anticipation, squash and stretch, rubber banding, follow-through, arcs, solid drawing, slow in / slow out, interruptible motion.
- **Timing and effort:** timing under 300 ms, Doherty threshold (answer under 400 ms), staggering, Fitts' law (bigger, closer targets are tapped faster; the reel shows 0.87 s to 0.70 s), origin awareness (motion starts where the tap happened, same law as fix 5 above).
- **Attention and restraint:** Hick's law (fewer choices, faster decisions), von Restorff effect (one different item is the one remembered), frequency of use (if someone does it 50 times a day, skip the animation), peak-end rule (people remember the peak and the ending, so end on a win).

The last two are the ones that separate professional from decorated: cut motion from high-frequency actions (tab bar, back, send) so the motion you keep is noticed, and design the ending (success screen, empty state after a win) as carefully as the opening.

### 7. Presentation: show the difference in motion

From reel 7. Store listings, launch posts and onboarding previews can be made from the real UI with a timing recipe: laptop or phone push-in, kinetic headline, cursor or finger tag, split-screen reveal, screen orbit (the reel's favourite, "wait for #17"), feature checklist that types and ticks itself, insights card that tips toward the pointer. One preset per video, the product UI stays real, and the preset names the claim it proves. On mobile, record the actual app at 60 fps; a screen recording of the real press, stagger and menu origin is stronger evidence than any mockup.

## The professional test: a one-pass checklist

Run this on any screen before calling it done. Every line is taken from the reels above.

- [ ] Background is a named style (layer 1), not a default flat fill, and the same family is reused across screens.
- [ ] At most one hero effect on the screen, it is driven by touch or scroll, and you can say what it proves in one sentence.
- [ ] Nothing loops on its own; everything still except the one moving thing.
- [ ] Easing is ease-out everywhere; no linear entrances or exits.
- [ ] Every duration is 200 to 300 ms unless it is a deliberate, labelled exception.
- [ ] Lists stagger 40 ms per row; buttons scale to 0.96 on press and spring back.
- [ ] Menus and popovers grow from the tapped button (transform-origin at the tap).
- [ ] Tabs slide, numbers count with tabular numerals, deletions undo back to the same slot, and any mid-animation reversal retargets instantly.
- [ ] Effects are in their correct place from the table in layer 5 (stats count up, chat types, charts draw their line, loads hide behind a shape transition).
- [ ] One item per screen is allowed to be different (von Restorff); the rest are deliberately uniform.
- [ ] High-frequency actions have no animation or the shortest one; motion budget is spent on first-run, success and detail-open moments.
- [ ] The ending is designed: success, empty and error states were given the same care as the home screen (peak-end rule).
- [ ] Targets follow Fitts' law: primary actions are large and near the thumb; choices per screen are few (Hick's law).
- [ ] `prefers-reduced-motion` (and the OS equivalent) keeps the state change and drops the travel.
- [ ] It runs at a steady frame rate on a real device; particle and 3D effects are sized to the device, not the desktop demo.

## How to use this with an agent

Paste the layer you are working on, with its reel line as the requirement. Example build prompt:

> Build this app screen to look professional and different. Layer 1: paper-texture background, headline over negative space, no text baked into any image. Layer 2: one effect only, cards pinch and snap on scroll (genie scroll), everything else still. Layer 3 defaults app-wide: ease-out everywhere, 200-300 ms, lists stagger 40 ms, buttons scale 0.96 on press, menus grow from the tapped button. Layer 4: tab indicator slides, numbers count with tabular numerals, animated undo returns items to the same slot. Do not add pointer-only effects (magnetic, spotlight) on touch. Verify on a real device that nothing loops unattended and high-frequency actions have no animation.

## Credits and limits

Every named effect, principle and number above (22 backgrounds; 40 ms stagger; scale 0.96; 200-300 ms; Doherty 400 ms; Fitts 0.87 s to 0.70 s; rotate 45 degrees over 300 ms; max magnetic offset 10 px desktop only) is from the reels as recorded in the docs listed in the first table, verified against transcription and frames at the time each doc was written. Timings and code in the linked demos are ours. The mobile translations (touch instead of cursor, dropping pointer-only effects, thumb targets) are ours, marked as translation where they appear. This file is a summary; the seven docs remain the source for prompt fragments and live demos.
