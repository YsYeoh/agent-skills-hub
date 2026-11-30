# 17 launch video presets

A working vocabulary for **how a product gets shown in motion**: the companion to
[`DESIGN-KEYWORDS.md`](DESIGN-KEYWORDS.md) (backgrounds), [`DESIGN-EFFECTS.md`](DESIGN-EFFECTS.md)
(motion effects) and [`UX-PRINCIPLES.md`](UX-PRINCIPLES.md) (the rules motion obeys). Recorded from
the Instagram reel ["17 launch video presets your AI can make"](https://www.instagram.com/reel/DgWH0ASBktx/)
by **wevimotion**, downloaded, transcribed and frame-checked 2026-11-30.

The reel's own caption: *"17 launch video presets your AI can make. Number 17 is my favorite.
Every one is a real product UI, turned into motion in minutes. No timeline, no designers."*

## The design idea

The reel is an argument against the static product screenshot. Its claim is that a launch video
should be the product itself moving, generated from a real interface rather than assembled in a
timeline by a motion designer, and it proves it by running seventeen named presets against live UIs
and asking which one's your favourite. The structure is a list with a held-back ending: items 1 to 16
stack up in two columns while `wait for #17` sits under the title, and the payoff is **screen orbit**.

Three habits run through the seventeen:

1. **The camera does the work, not the cut.** Laptop push-in, 3D page fly-through, 3D insights tilt,
   split-screen reveal, screen orbit. Nothing hard-cuts; the frame moves and the product stays
   continuous, which is what makes a demo feel like one take instead of eight.
2. **Elements arrive with weight.** UI fly-in, drop into place, card glide, list cascade, kinetic
   headline. Things enter from a direction, on a stagger, and settle. Nothing fades in place, and
   nothing arrives all at once.
3. **The interface is the narrator.** AI checklist, brand glow window, floating UI, cursor tag,
   button click, status pill, logo cloud. The product's own furniture tells the story: a checklist
   types and ticks itself, cursors prove collaboration, a pill carries the workflow, a click
   converts.

The names in the table below are the reel's own, read off its frames one at a time. The one-line
descriptions, the timings and the code are ours: the reel names each preset and shows it, it does not
publish a spec.

## The 17 at a glance

One live page per preset — open [`examples/launch/index.html`](examples/launch/index.html).

## Run it in a browser

Each preset links to a working page: one self-contained HTML file where the stage plays the preset,
the readout measures it and the code panel hands you the CSS and the script. Press **Replay** to run
it again, **Loop** to keep it running, and `0.5x` to slow it down while you read it. Drag the ring on
screen orbit, move the pointer over the insights card, watch the cursor travel to the button.

The four numbers under each stage are read out of your browser, not typed into the markup: elapsed
time of the run, how many nodes animated, the longest delay in the rule set, and the preset's own
measurement (peak glide speed in px/s, live tilt in degrees, ring angle, typing speed, press length,
frames per second on the cursor field).

No images, no fonts, no library, no network request — everything on the page is CSS or a short
vanilla script, visible in view-source. Regenerate them with `python3 .gen_launch.py`.

## The 17

| # | Preset | What it does | Timing | Group | HTML example |
|---|--------|--------------|--------|-------|--------------|
| 1 | Laptop push-in | The camera pushes into a laptop screen until the product inside it fills the frame | 1.6s, scale 0.62 to 1.0 | Camera moves | [open](examples/launch/laptop-push-in.html) |
| 2 | 3D page fly-through | The page tips back into a 3D world and the camera flies up through it as you scroll | 1.5s, 64deg to 0 | Camera moves | [open](examples/launch/3d-page-flythrough.html) |
| 3 | UI fly-in | Panels of one product screen arrive from four directions and land as a finished interface | 0.75s each, 70ms stagger | Element motion | [open](examples/launch/ui-fly-in.html) |
| 4 | Drop into place | Elements fall in from above, land, squash slightly, and settle in one motion | 0.85s, 70px fall | Element motion | [open](examples/launch/drop-into-place.html) |
| 5 | AI checklist | An assistant writes a checklist in front of you, item by item, then ticks each one | types at 42 cps | Product storytelling | [open](examples/launch/ai-checklist.html) |
| 6 | Brand glow window | A window frames the brand mark while light sweeps out of it and pulses behind | 2.4s sweep, 3s halo | Product storytelling | [open](examples/launch/brand-glow-window.html) |
| 7 | Floating UI | Product panels hang in space and drift on their own separate clocks | 4.2 / 5.4 / 6.6s loops | Product storytelling | [open](examples/launch/floating-ui.html) |
| 8 | Card glide | A row of cards slides sideways and decelerates into place, the way a real flick lands | 1.6s from 38% right | Element motion | [open](examples/launch/card-glide.html) |
| 9 | Cursor tag | Labelled cursors wander over the product, the way a shared session looks with four people in it | new target every 1.4-2.6s | Product storytelling | [open](examples/launch/cursor-tag.html) |
| 10 | List cascade | Rows arrive one after another, each starting before the one above it has landed | 0.55s each, 55ms stagger | Element motion | [open](examples/launch/list-cascade.html) |
| 11 | Kinetic headline | The headline arrives as moving type: each word on its own trajectory, the last to settle | 0.7s each, 60ms stagger | Element motion | [open](examples/launch/kinetic-headline.html) |
| 12 | Button click | A cursor travels to a button, presses it, and the press ripples out into the result | 0.9s travel, 120ms press | Product storytelling | [open](examples/launch/button-click.html) |
| 13 | 3D insights tilt | The stats card tips toward the pointer, so the numbers sit on a plane instead of a picture | max 16deg per axis | Camera moves | [open](examples/launch/3d-insights-tilt.html) |
| 14 | Status pill | One pill carries the whole workflow: text, colour and width change as the work moves on | 900ms per state | Product storytelling | [open](examples/launch/status-pill.html) |
| 15 | Split-screen reveal | The frame splits, copy takes one side and the product the other, and both open at once | 1.1s, seam 40ms ahead | Camera moves | [open](examples/launch/split-screen-reveal.html) |
| 16 | Logo cloud | Logos arrive in a loose grid around a centre line, then keep a slow drift so the block stays alive | 0.6s + 45ms, then 7s drift | Product storytelling | [open](examples/launch/logo-cloud.html) |
| 17 | Screen orbit | The product screens ride a ring in 3D and the camera turns around them | 18s per revolution, drag adds velocity | Camera moves | [open](examples/launch/screen-orbit.html) |

## Using the three sets together

A page usually wants one of each, and rarely more than that:

- a **background** (`DESIGN-KEYWORDS.md`) sets what a section looks like when nothing is moving,
- an **effect** (`DESIGN-EFFECTS.md`) is what a hero does in response to the cursor or the scroll,
- a **launch preset** is what the product itself does when the camera is on it,
- and the **UX principles** are the check you run over all three afterwards: does it have an origin,
  does it cost someone 300 ms, should it move at all.

Pick at most one effect and one preset per page. Two effects on the same screen fight, and a preset
running behind an effect means neither reads.

## Notes on the source

- The reel is 26 seconds at 1080x1920. Captions and list positions were read from 53 frames at 2 fps,
  not from memory; the list order in the table matches the reel's two-column layout exactly.
- The reel's narration is a music track, so there is no spoken spec to transcribe: everything here
  comes from the on-screen text and the demos it shows.
- Item 17 is the one the reel holds back for, and its own caption calls it the favourite.
