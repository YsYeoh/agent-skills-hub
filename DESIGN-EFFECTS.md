# 10 Website Effects That Don't Feel Like AI Slop

A working vocabulary for **motion** effects on a website: the companion to
[`DESIGN-KEYWORDS.md`](DESIGN-KEYWORDS.md), which covers backgrounds. Recorded from the
Instagram reel ["10 website effects that don't feel like AI slop"](https://www.instagram.com/reel/DgS-GIaSB0z/)
by @charles.unemployed, downloaded, transcribed and screenshot-verified 2026-11-30.

Like the background keywords, these are not links to skill repos — they're vocabulary for
design and prompt-writing, kept here so it sits next to the design skills it's used with
(see [`STACKS.md`](STACKS.md) for the design stack).

## The design idea

The reel's argument is a negative one first: the tell of AI-generated web design is
*decorative* motion — a gradient blob drifting for no reason, a parallax nobody asked for,
a fade where a fact should have been. The ten below all work the opposite way, and three
rules fall out of watching them:

1. **The input is physical.** Move the cursor, click, scroll. Nothing animates on a loop
   by itself; the visitor is the animation.
2. **The effect carries a claim.** A cloud of 150,000 particles proves the studio can render
   150,000 particles. A swarm of cursors *is* a claim about building interfaces. Delete the
   effect and you lose an argument, not just a decoration.
3. **Everything else stays still.** Every one sits on a near-empty page with a single
   heading. The effect is the only loud thing on screen.

Technically these are WebGL/Three.js scenes, Canvas 2D, CSS `clip-path`, or scroll-driven
timelines. They are *implemented* effects, not looping videos — which is most of what makes
them not feel like slop.

## The 10 at a glance

One render per effect, made with the sample prompt under its name below.

![All 10 website effects at a glance](assets/effects/00-all-10-effects-overview.webp)

## Run it in a browser

Each effect links to a working page: one self-contained HTML file with the effect in a single
labelled rule set. All ten drive themselves with a short vanilla JavaScript block — pointer,
scroll or canvas, no library — and carry no images, no fonts and no network request, so the
whole effect is visible in view-source. Each page has a Copy CSS / Copy JS button above the
code. Open
[`examples/index.html`](examples/index.html) for all 32 examples (backgrounds and effects
together).

## The 10

| #  | Effect                 | Site shown in the reel        | AI-ready prompt fragment | HTML example |
|----|------------------------|-------------------------------|--------------------------|------|
| 1  | Liquid cursor reveal   | Lando Norris (lando)          | portrait under a rippling liquid surface, cursor wake parting the pixels to reveal a second image | [open](examples/liquid-cursor-reveal.html) |
| 2  | 3D page flythrough     | Shopify Editions Fall '24     | a whole web page tilted back into 3D over a blueprint grid, floating cards receding into depth | [open](examples/3d-page-flythrough.html) |
| 3  | Object click momentum  | Lusion                        | colourful 3D jack shapes tumbling with motion trails, knocked apart by a cursor | [open](examples/object-click-momentum.html) |
| 4  | Particle disintegration| Igloo                         | a 3D form built from hundreds of thousands of silver particles dispersing where the cursor passes | [open](examples/particle-disintegration.html) |
| 5  | Genie scroll           | Expedia; Synchronized Studio  | cards pinching inward at the middle like the Mac genie effect, snapping back flat | [open](examples/genie-scroll.html) |
| 6  | 3D product flip        | Mana                          | a beverage can spinning with its label swapping mid-turn, slight motion blur | [open](examples/3d-product-flip.html) |
| 7  | Hyperspace tunnel      | (not named)                   | a tunnel of image tiles rushing at the viewer, radial warp streaks to a black vanishing point | [open](examples/hyperspace-tunnel.html) |
| 8  | Clip-path reveal       | Metalab                       | a dark page emerging from a thin slit mask that opens into a star | [open](examples/clip-path-reveal.html) |
| 9  | Cylinder carousel      | Outpost Studios               | project cards bent around a large tilted 3D cylinder, wrapping away in depth | [open](examples/cylinder-carousel.html) |
| 10 | Agentic build          | Sahir's portfolio             | many cursors drawing wireframe boxes and UI cards onto a dark screen at once | [open](examples/agentic-build.html) |

The on-screen list spells #8 **Clip-path reveal** (the audio transcribes as "click path
reveal", same thing).

---

### 1. Liquid cursor reveal

> "Your cursor stirs a fluid simulation that reveals a second image underneath."

A portrait sits under a rippling liquid layer. Dragging the cursor disturbs the surface, so
the pixels warp and part — and underneath, a second image comes through. The reveal is a
*by-product* of the interaction, not a transition played at you.

![Liquid cursor reveal](assets/effects/01-liquid-cursor-reveal.webp)

- **Prompt fragment:** `portrait under a rippling liquid surface, cursor wake parting the pixels to reveal a second image`
- **Build with:** WebGL fluid solver (or a fragment shader displacing the top texture by a cursor trail)

### 2. 3D page flythrough

> "Using Chrome's HTML and Canvas API, you can get the entire page to tilt back into a 3D world as you scroll."

The page you are already reading is placed on a plane and tipped backwards into depth as you
scroll. Because it stays the real DOM, the content is still content — it is the *perspective*
that moves. Shown as a blueprint-blue technical schematic.

![3D page flythrough](assets/effects/02-3d-page-flythrough.webp)

- **Prompt fragment:** `a whole web page tilted back into 3D over a blueprint grid, floating cards receding into depth`
- **Build with:** CSS 3D transforms + `perspective`, or the HTML-in-Canvas API mentioned above

### 3. Object click momentum

> "Every object has its own physics, and your cursor knocks them around while changing the colour as you click."

A playground, not a page: each object carries its own mass and velocity, the cursor shoves
them, they collide, and each click recolours them. The whole scene answers input.

![Object click momentum](assets/effects/03-object-click-momentum.webp)

- **Prompt fragment:** `colourful 3D jack shapes tumbling with motion trails, knocked apart by a cursor`
- **Build with:** a lightweight physics engine (rapier / matter.js) over Three.js or Canvas

### 4. Particle disintegration

> "Imagine 150,000 particles used to create a 3D model that scatters as your cursor passes through them."

The number is the point. A solid-looking object turns out to be a swarm, and it holds its
shape until you put the cursor through it — then it scatters and re-forms. This is the effect
that proves the rendering claim instead of asserting it.

![Particle disintegration](assets/effects/04-particle-disintegration.webp)

- **Prompt fragment:** `a 3D form built from hundreds of thousands of silver particles dispersing where the cursor passes`
- **Build with:** a single `THREE.Points` buffer with a repulsion field around the cursor

### 5. Genie scroll

> "The cards pinch like the Mac Genie effect as you scroll, and they snap back when you stop."

Scroll and the stack of cards pinches at its waist, the way a window minimises into the Dock;
stop scrolling and they snap flat again. The reel cuts between two sites for this one: an
Expedia "Canary Islands × Expedia" page first, then Synchronized Studio (the card stack under
its "Hero Collective" work). A scroll effect with a *spring*, so it feels elastic
rather than scrubbed.

![Genie scroll](assets/effects/05-genie-scroll.webp)

- **Prompt fragment:** `cards pinching inward at the middle like the Mac genie effect, snapping back flat`
- **Build with:** scroll-linked CSS transforms with a spring/tween back to rest

### 6. 3D product flip

> "Scrolling spins the 3D model around and swaps its label mid-turn."

The product is a real 3D object. Scrolling spins it, and the label texture swaps *mid-rotation*
so the turn does double duty as a variant switch. Cheapest way to show a product range without
a grid of thumbnails.

![3D product flip](assets/effects/06-3d-product-flip.webp)

- **Prompt fragment:** `a beverage can spinning with its label swapping mid-turn, slight motion blur`
- **Build with:** Three.js GLTF model + scroll-driven rotation, swapping materials at a midpoint

### 7. Hyperspace tunnel

> "Scrolling flies you down a tunnel of media assets as the walls stretch to warp speed."

Your own case studies, arranged as the wall of a cylinder, become the flythrough. Scrolling is
forward motion, distance is depth, and the stretching at the edges is the classic warp cue.
The most "portfolio as a place" of the ten.

![Hyperspace tunnel](assets/effects/07-hyperspace-tunnel.webp)

- **Prompt fragment:** `a tunnel of image tiles rushing at the viewer, radial warp streaks to a black vanishing point`
- **Build with:** instanced planes on a cylinder + scroll-driven camera Z

### 8. Clip-path reveal

> "The homepage is hidden under a mask that grows from a thin line to the full screen."

Pure CSS, no WebGL: the page starts hidden behind a mask that opens from a hairline slit to
full-bleed. Because it's a clip, what is revealed is the real page underneath, so nothing
loads late. Metalab runs it over a glossy dark render.

![Clip-path reveal](assets/effects/08-clip-path-reveal.webp)

- **Prompt fragment:** `a dark page emerging from a thin slit mask that opens into a star`
- **Build with:** `clip-path: polygon(...)` animated between two keyframes

### 9. Cylinder carousel

> "Basically, a carousel of cards are just bent around a giant 3D tilted cylinder."

A horizontal carousel, except the rail is a cylinder: the cards at the edges curve away and
shrink, so you can see round the bend. It reads as depth while staying an ordinary
left-right scroller.

![Cylinder carousel](assets/effects/09-cylinder-carousel.webp)

- **Prompt fragment:** `project cards bent around a large tilted 3D cylinder, wrapping away in depth`
- **Build with:** position each card on an arc (`rotateY` + `translateZ`) inside a `preserve-3d` stage

### 10. Agentic build

> "This is where a swarm of cursors build the site from scratch as you scroll."

The site assembles itself as you scroll: a dozen labelled cursors draw wireframes, layout
boxes and cards into place in real time. The newest of the ten, and the one that uses the
AI-agent idea as *subject matter* rather than as a claim about how the site was made.

![Agentic build](assets/effects/10-agentic-build.webp)

- **Prompt fragment:** `many cursors drawing wireframe boxes and UI cards onto a dark screen at once`
- **Build with:** a timeline of path-drawn SVG boxes revealed by scroll position

---

## Using them together

The background keywords set the *surface*; these set the *behaviour*. A page needs one of
each, not three of either:

> "minimal tech blog hero, deep navy base with teal and amber accents, `<BACKGROUND KEYWORD>`,
> showing `<EFFECT>` as the single animated element, generous negative space for the headline,
> no text"

And the restraint rule above applies across both: pick one effect per page. Two effects is
the same failure mode as two retro backgrounds — see the avoid-pairing note at the bottom of
[`DESIGN-KEYWORDS.md`](DESIGN-KEYWORDS.md).

## Credits

Effects, ordering and wording are from @charles.unemployed's reel; each caption credits its
source site. The sites credited in the reel's caption, verbatim:

```
offbrand.studio, lando, shopify, jhey.dev, lusionltd, igloo.inc,
synchronized.studio, manayerbamate, joshpuckett.me, metalab,
outpacestudios.com, sahirveerancheri, joelcalifa.com
```

Sample images in `assets/effects/` were generated for this reference from the prompt
fragments above; they illustrate each effect as a still, since a still cannot show motion.
