# 19 Principles of UX & Animation

A working vocabulary for **how an interface moves and how long it takes**: the companion to
[`DESIGN-KEYWORDS.md`](DESIGN-KEYWORDS.md) (backgrounds) and
[`DESIGN-EFFECTS.md`](DESIGN-EFFECTS.md) (motion effects). Recorded from the Instagram reel
["19 Principles of UX & Animation (In under 20 seconds)"](https://www.instagram.com/reel/Df7ehKURrLy/)
by @bendoescareer, co-founder of useamoeba, downloaded, transcribed and frame-checked 2026-11-30.

Like the other two, these are not links to skill repos — they are vocabulary for design and
prompt-writing, kept here so it sits next to the design skills it is used with (see
[`STACKS.md`](STACKS.md) for the design stack).

## The design idea

The reel's through-line is the same one the Charles Liu reels push: motion that argues rather than
decorates, and knowing when to cut it entirely. Nineteen principles, but they fall into three habits:

1. **Everything has a source.** Origin awareness, anticipation, arcs, follow-through. A thing grows
   out of what you tapped, winds up before it leaves, travels a curve, and lets its details arrive a
   beat late. Nothing pops in from nowhere on a straight line at constant speed.
2. **Every movement costs milliseconds, and someone pays them.** Doherty threshold, Fitts's law,
   Hick's law, timing, interruptible motion. The reel's numbers are its argument: answer under
   400 ms, hold a transition under 300 ms, put the target near the cursor, cut the menu down.
3. **Restraint is a principle, not a mood.** Frequency of use says skip the animation for the
   fiftieth press. Von Restorff says only one thing may stand out. Peak-end says spend the budget on
   the moment people will remember, and on the ending.

The names, the caption under each demo and the before/after labels in the table are transcribed
verbatim from the reel's audio and its 42 frames, not paraphrased. Where a figure is quoted —
0.87 s, 0.70 s, 400 ms, 300 ms — it is the reel's own, read off the frame it appears in.

## The 19 at a glance

One live before/after rig per principle — open [`examples/ux/index.html`](examples/ux/index.html).

## Run it in a browser

Each principle links to a working page: one self-contained HTML file where **Before and After share a
single markup block**, so the only difference between them is the rule set. Press the side buttons,
Auto A/B to alternate every couple of seconds, Replay to run it again.

The readout under each stage is measured, not typed in: peak displacement sampled from the live
transform, animation spread read off real `animationstart` timestamps, movement time from your own
press, decision time from your own tap, live animation counts from `getAnimations()`. Where a figure
is a declaration rather than a measurement, its label says so.

No images, no fonts, no library, no network request — everything on the page is CSS or a short
vanilla script, visible in view-source. Regenerate them with `python3 .gen_ux.py`.

## The 19

| # | Principle | Reel caption | Before → After | Group | HTML example |
|---|-----------|--------------|----------------|-------|--------------|
| 1 | Exaggeration | Push it further than real life. A wrong passcode shakes the whole lock | a nudge you barely see → the whole lock takes the hit | Motion craft | [open](examples/ux/exaggeration.html) |
| 2 | Origin awareness | Stuff should grow out of whatever you tapped, not pop in from nowhere | scales from the centre → grows from the button you tapped | Motion craft | [open](examples/ux/origin-awareness.html) |
| 3 | Staggering | Bring things in one after another, not all at once | everything arrives together → one row after another | Motion craft | [open](examples/ux/staggering.html) |
| 4 | Squash and stretch | Let it squish and stretch so it feels soft, not stiff | rigid slide → stretches, then lands | Motion craft | [open](examples/ux/squash-and-stretch.html) |
| 5 | Rubber banding | Pull past the end and it stretches, then springs back | a hard stop at the edge → it stretches, then springs back | Motion craft | [open](examples/ux/rubber-banding.html) |
| 6 | Doherty threshold | Answer in under 400ms or it feels like you're waiting | results lag behind → results as you type | Timing & effort | [open](examples/ux/doherty-threshold.html) |
| 7 | Anticipation | A little wind-up first tells you what's about to happen | moves instantly → winds up first, then moves | Motion craft | [open](examples/ux/anticipation.html) |
| 8 | Fitts's law | Bigger and closer is faster to hit. Put the button near the cursor | small and far, 0.87 s → big and near, 0.70 s | Timing & effort | [open](examples/ux/fitts-law.html) |
| 9 | Slow in, slow out | Nothing real starts or stops instantly. Ease in, ease out | same speed the whole way → eases in and eases out | Motion craft | [open](examples/ux/slow-in-slow-out.html) |
| 10 | Hick's law | Fewer choices, faster picks. A short menu gets tapped quicker | 16 apps, 0.50 s → 6 apps, 0.40 s | Timing & effort | [open](examples/ux/hicks-law.html) |
| 11 | Follow-through | The details keep moving a beat after the main thing stops | everything stops together → the details carry on a beat | Motion craft | [open](examples/ux/follow-through.html) |
| 12 | Arcs | Real things move in curves, not straight lines | slides straight out → swings out on an arc | Motion craft | [open](examples/ux/arcs.html) |
| 13 | Von Restorff effect | The one that looks different gets noticed. Make your pick stand out | all three plans the same → one plan stands out | Attention & restraint | [open](examples/ux/von-restorff-effect.html) |
| 14 | Timing | Too slow feels laggy, too fast feels jumpy. Keep it under 300ms | 206 ms, drifting toward laggy → 160 ms, inside the window | Timing & effort | [open](examples/ux/timing.html) |
| 15 | Interruptible motion | Let people change their mind mid-animation. A tap reverses it | clicks are ignored while it moves → every tap lands, mid-flight | Timing & effort | [open](examples/ux/interruptible-motion.html) |
| 16 | Secondary action | A small extra motion backs up the main one. The heart bursts | the heart only fills → the heart bursts | Motion craft | [open](examples/ux/secondary-action.html) |
| 17 | Solid drawing | Give flat UI some depth. The cover tilts toward your cursor | flat, no response → it tilts toward your cursor | Motion craft | [open](examples/ux/solid-drawing.html) |
| 18 | Frequency of use | If people do it 50 times a day, skip the animation | an animation on every press → instant, no animation | Attention & restraint | [open](examples/ux/frequency-of-use.html) |
| 19 | Peak-end rule | People remember the best part and the ending. End on a win | just ends → ends on a peak | Attention & restraint | [open](examples/ux/peak-end-rule.html) |

## The three groups

### Motion craft (11)

How a thing moves: where it starts from, how it arrives, what keeps moving after the rest has
stopped — 1, 2, 3, 4, 5, 7, 9, 11, 12, 16, 17. This is the group you write as keyframes, and the one
that goes wrong quietly: exaggerate past about 6% of the element and an error shake reads as a joke,
stack two effects on one page and the whole thing reads as noise.

### Timing & effort (5)

How long it takes, and how hard it is to reach — 6, 8, 10, 14, 15. The five that can be argued in
milliseconds, which is why each of its pages measures rather than asserts: debounce under the 400 ms
line, transition under 300 ms, target geometry converted to an index of difficulty, decision time
from `log2(n + 1)`.

### Attention & restraint (3)

What deserves to be noticed, and what should not animate at all — 13, 18, 19. Von Restorff says only
one plan may stand out. Frequency of use says the fiftieth press should cost nothing. Peak-end says
put the animation budget on the peak and the ending, not on the middle nobody remembers.

## Using this with the other two sets

The three docs answer different questions about the same page:

- [`DESIGN-KEYWORDS.md`](DESIGN-KEYWORDS.md) — what a section looks like when nothing is happening.
- [`DESIGN-EFFECTS.md`](DESIGN-EFFECTS.md) — what a hero does when the visitor moves.
- **This file** — the rules that decide whether any of that motion earns its place.

Working order: pick one background, pick at most one effect, build the content, then run these
nineteen against it as a check. The two that most often send you back to the drawing board are 18
(frequency of use: you animated something used fifty times a day) and 15 (interruptible motion: your
animation stops listening to the person).

## Sourcing

The reel is 21 seconds and lists the nineteen names in the audio, with each principle's caption and
its before/after labels rendered on screen. Both were recovered independently — audio transcription
for the names, frame-by-frame OCR of 42 extracted frames for the captions — and the two agree. The
opening title card also prints the full numbered list, which is what the table above follows; the
audio's last item, "peak end rule", is cut off on that card, so it comes from the audio.
