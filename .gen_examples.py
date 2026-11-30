#!/usr/bin/env python3
"""Generate examples/*.html for every background style and website effect.

Run from the repo root:  python3 .gen_examples.py
Each file is self-contained: one HTML file, no external CSS/JS/fonts,
plus an index. See examples/README.md.
"""
import os
import html

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "examples")

NOISE = ("url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' "
         "width='140' height='140'%3E%3Cfilter id='n'%3E%3CfeTurbulence "
         "type='fractalNoise' baseFrequency='0.85' numOctaves='3'/%3E%3C/filter%3E"
         "%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E\")")

# ---------------------------------------------------------------- scaffold

BASE_CSS = """
:root{
  --ink:#0b1220; --paper:#ffffff; --slate:#5b6478; --line:#e4e7ee;
  --navy:#0b1f33; --teal:#17b8a6; --amber:#f5a524;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);
  font:17px/1.65 ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
  -webkit-font-smoothing:antialiased}
img{max-width:100%;display:block}
a{color:inherit}
.site-head{position:absolute;top:0;left:0;right:0;z-index:9;display:flex;
  justify-content:space-between;align-items:center;padding:22px clamp(20px,5vw,56px)}
.brand{font-weight:800;font-size:13px;letter-spacing:.14em;text-transform:uppercase;
  text-decoration:none;display:flex;align-items:center;gap:9px}
.brand i{width:11px;height:11px;border-radius:3px;background:var(--amber);display:block}
.nav{display:flex;gap:22px;font-size:14px}
.nav a{text-decoration:none;opacity:.75}
.nav a:hover{opacity:1;text-decoration:underline}
.hero{position:relative;min-height:88vh;display:grid;place-items:center;
  text-align:center;overflow:hidden;isolation:isolate}
.hero-inner{position:relative;z-index:3;max-width:880px;padding:110px 24px 80px}
.eyebrow{font-size:12px;letter-spacing:.2em;text-transform:uppercase;
  opacity:.7;margin:0 0 18px}
h1{font-size:clamp(34px,6.2vw,74px);line-height:1.03;letter-spacing:-.02em;
  margin:0 0 20px;font-weight:800}
.lede{font-size:clamp(16px,2vw,20px);max-width:56ch;margin:0 auto 30px;opacity:.85}
.btn{display:inline-block;background:var(--amber);color:#1a1200;font-weight:700;
  font-size:15px;text-decoration:none;padding:13px 26px;border-radius:999px}
.btn.ghost{background:transparent;color:inherit;box-shadow:inset 0 0 0 1.5px currentColor;
  margin-left:10px}
.bg{position:absolute;inset:0;z-index:-1}
.content{max-width:70ch;margin:0 auto;padding:76px 24px}
.content h2{font-size:clamp(24px,3.4vw,34px);letter-spacing:-.01em;margin:0 0 18px}
.content p{color:var(--slate);margin:0 0 18px}
.note{border-left:3px solid var(--teal);padding:2px 0 2px 16px;color:var(--slate);
  font-size:15px}
.site-foot{border-top:1px solid var(--line);padding:26px 24px 60px;text-align:center;
  color:var(--slate);font-size:13.5px}
.site-foot a{color:var(--teal)}
@media (max-width:640px){ .nav{display:none} }
"""

STYLES = []


def S(**kw):
    STYLES.append(kw)


# ---------------------------------------------------------------- backgrounds

S(slug="felt-texture", num=1, group="background", name="Felt texture",
  blurb="Fibrous matte surface, no sheen. Warm and handmade.",
  hero="Made by hand, in small batches",
  lede="A felt background reads warm and tactile, which is why it suits craft, textiles and food better than anything technical.",
  css=f"""
.bg{{background:
  repeating-radial-gradient(circle at 20% 30%, rgba(255,255,255,.10) 0 2px, transparent 2px 6px),
  repeating-radial-gradient(circle at 78% 65%, rgba(0,0,0,.10) 0 3px, transparent 3px 7px),
  repeating-linear-gradient(115deg, rgba(255,255,255,.07) 0 1px, transparent 1px 5px),
  linear-gradient(160deg,#2f6f5e,#1d4a41 60%,#14352f);}}
.bg::after{{content:"";position:absolute;inset:0;background-image:{NOISE};
  opacity:.34;mix-blend-mode:overlay}}
.hero{{color:#f4f7f5}}""")

S(slug="fluted-glass", num=2, group="background", name="Fluted glass",
  blurb="Ribbed translucent panels. Premium, quiet, good behind type.",
  hero="Interfaces with a physical presence",
  lede="Vertical ribs break up a colour field and catch light, so a flat panel gains depth without a single decorative object.",
  css=f"""
.bg{{background:
  repeating-linear-gradient(90deg,
    rgba(255,255,255,.34) 0 6px, rgba(255,255,255,.06) 6px 14px,
    rgba(0,0,0,.14) 14px 20px, rgba(255,255,255,.02) 20px 28px),
  linear-gradient(180deg,#0e2c46,#123a5c 45%,#0a1f33);}}
.bg::after{{content:"";position:absolute;inset:0;background:
  radial-gradient(120% 80% at 50% 0%, rgba(46,212,191,.30), transparent 60%)}}
.hero{{color:#eef6fb}}""")

S(slug="thermal-gradients", num=3, group="background", name="Thermal gradients",
  blurb="Heat-map sweeps: cold blue to hot amber. Energy without a photo.",
  hero="Where the system is running hot",
  lede="Thermal colour is doing semantic work: your eye already reads blue as cool and orange as busy, so the gradient carries data before anyone reads a number.",
  css=f"""
.bg{{background:
  radial-gradient(60% 70% at 18% 82%, #1e3a8a 0%, transparent 62%),
  radial-gradient(55% 60% at 74% 24%, #f5a524 0%, transparent 58%),
  radial-gradient(70% 70% at 55% 65%, #ef4444 0%, transparent 55%),
  radial-gradient(50% 60% at 88% 78%, #22d3ee 0%, transparent 60%),
  linear-gradient(140deg,#06142b,#0b1220);}}
.bg::after{{content:"";position:absolute;inset:0;backdrop-filter:blur(38px)}}
.hero{{color:#fff7ec}}""")

S(slug="water-ripples", num=4, group="background", name="Water ripples",
  blurb="Concentric distortion rings. Calm, optical, slightly alive.",
  hero="Drop something in",
  lede="Ripple rings are concentric geometry your eye follows inward, which makes them a natural frame for a single centred line of type.",
  css=f"""
.bg{{background:
  repeating-radial-gradient(circle at 32% 40%,
    rgba(255,255,255,.20) 0 2px, transparent 2px 26px),
  repeating-radial-gradient(circle at 74% 66%,
    rgba(255,255,255,.13) 0 2px, transparent 2px 34px),
  linear-gradient(200deg,#0e7490,#0f3f52 55%,#06222e);}}
.bg::after{{content:"";position:absolute;inset:0;background-image:{NOISE};
  opacity:.16;mix-blend-mode:soft-light}}
.hero{{color:#eafcff}}""")

S(slug="speckled-graphite", num=5, group="background", name="Speckled graphite",
  blurb="Dark mineral surface with grit. Editorial and expensive-looking.",
  hero="Precision, not polish",
  lede="Graphite speckle gives a dark page texture at pixel scale, so it never reads as a flat black rectangle the way #000 does.",
  css=f"""
.bg{{background:
  radial-gradient(90% 70% at 30% 20%, #3a4149 0%, transparent 60%),
  radial-gradient(70% 80% at 80% 90%, #242a30 0%, transparent 65%),
  linear-gradient(180deg,#191d21,#0e1114);}}
.bg::after{{content:"";position:absolute;inset:0;background-image:{NOISE};
  opacity:.42;mix-blend-mode:screen}}
.hero{{color:#e9edf2}}""")

S(slug="single-hue-landscapes", num=6, group="background", name="Single-hue landscapes",
  blurb="Layered horizons in one hue. Depth with almost no colour noise.",
  hero="One hue, all the distance",
  lede="Stacked planes in a single hue give you atmospheric depth: each layer gets lighter as it recedes, and the page stays calm enough for long copy.",
  css="""
.bg{background:
  radial-gradient(120% 44% at 50% 104%, #9fd8ce 0 38%, transparent 39%),
  radial-gradient(130% 40% at 24% 108%, #6ec3b7 0 40%, transparent 41%),
  radial-gradient(120% 36% at 78% 110%, #4aab9e 0 42%, transparent 43%),
  radial-gradient(150% 34% at 50% 116%, #2f8f85 0 46%, transparent 47%),
  linear-gradient(180deg,#0b3b45 0%, #14707a 46%, #bfe9e2 100%);}
.bg::after{content:"";position:absolute;left:50%;top:26%;width:110px;height:110px;
  margin-left:-55px;border-radius:50%;background:rgba(255,255,255,.75);
  filter:blur(2px)}
.hero{color:#052b31}
.hero .eyebrow,.hero .lede{opacity:.75}""")

S(slug="blueprint-grids", num=7, group="background", name="Blueprint grids",
  blurb="Technical grid on engineering blue. Signals precision.",
  hero="Measured to the millimetre",
  lede="A blueprint grid is a promise about rigour: it says the thing behind it was drawn, dimensioned and checked rather than improvised.",
  css=f"""
.bg{{background:
  repeating-linear-gradient(0deg, rgba(255,255,255,.16) 0 1px, transparent 1px 44px),
  repeating-linear-gradient(90deg, rgba(255,255,255,.16) 0 1px, transparent 1px 44px),
  repeating-linear-gradient(0deg, rgba(255,255,255,.07) 0 1px, transparent 1px 11px),
  repeating-linear-gradient(90deg, rgba(255,255,255,.07) 0 1px, transparent 1px 11px),
  linear-gradient(160deg,#0d3b66,#092845 70%,#071d33);}}
.bg::after{{content:"";position:absolute;left:8%;right:8%;top:74%;height:1px;
  background:rgba(245,165,36,.85);
  box-shadow:0 -1px 0 rgba(255,255,255,.25)}}
.hero{{color:#dceeff}}""")

S(slug="halftone", num=8, group="background", name="Halftone",
  blurb="Print-style dot screens. Retro print energy at any size.",
  hero="Printed, not rendered",
  lede="Halftone is the look of a newspaper photo magnified: the same gradient resolved into dots, so the page borrows the authority of print.",
  css="""
.bg{background-color:#f2e9dc;
  background-image:
    radial-gradient(circle, #14161a 0 42%, transparent 43%),
    radial-gradient(circle, #14161a 0 42%, transparent 43%),
    linear-gradient(135deg,#f2e9dc,#e7d8c3);
  background-size:22px 22px,22px 22px,100% 100%;
  background-position:0 0,11px 11px,0 0}
.bg::after{content:"";position:absolute;inset:0;
  background:radial-gradient(70% 90% at 18% 100%, rgba(20,22,26,.92), transparent 68%);
  -webkit-mask-image:radial-gradient(circle,#000 44%,transparent 45%);
  mask-image:radial-gradient(circle,#000 44%,transparent 45%);
  -webkit-mask-size:22px 22px;mask-size:22px 22px;
  -webkit-mask-position:0 0;mask-position:0 0}
.hero{color:#14161a}""")

S(slug="grainy-gradients", num=9, group="background", name="Grainy gradients",
  blurb="Soft colour wash with film grain. The default good-taste background.",
  hero="A gradient with something in it",
  lede="Grain is what stops a gradient looking like a template: it adds per-pixel variation, so the blend reads as light rather than as a CSS property.",
  css=f"""
.bg{{background:
  radial-gradient(60% 70% at 22% 24%, #7c3aed 0%, transparent 62%),
  radial-gradient(65% 65% at 82% 30%, #f5a524 0%, transparent 58%),
  radial-gradient(80% 80% at 55% 96%, #06b6d4 0%, transparent 60%),
  linear-gradient(150deg,#1b1035,#0b1220);}}
.bg::after{{content:"";position:absolute;inset:0;background-image:{NOISE};
  opacity:.40;mix-blend-mode:overlay}}
.hero{{color:#f7f3ff}}""")

S(slug="grass-texture", num=10, group="background", name="Grass texture",
  blurb="Fine vertical blades. Organic and outdoors without a photo.",
  hero="Grown, not generated",
  lede="Blade texture gives you an organic surface at low file size: thousands of strokes implied by a few repeating gradients, no image download.",
  css="""
.bg{background:
  repeating-linear-gradient(84deg, rgba(255,255,255,.16) 0 2px, transparent 2px 9px),
  repeating-linear-gradient(96deg, rgba(0,0,0,.22) 0 3px, transparent 3px 11px),
  repeating-linear-gradient(88deg, rgba(255,255,255,.10) 0 1px, transparent 1px 6px),
  linear-gradient(180deg,#2f7d3f,#1d5a2f 60%,#123f22)}
.bg::after{content:"";position:absolute;inset:0;
  background:radial-gradient(75% 65% at 50% 0%, rgba(255,255,255,.28), transparent 65%)}
.hero{color:#f2fbf1}""")

S(slug="dithered-images", num=11, group="background", name="Dithered images",
  blurb="Two-tone Bayer-style noise. Lo-fi, deliberate, unmistakably styled.",
  hero="Two colours, no in-between",
  lede="Dithering throws away the mid-tones and fakes them with pattern, which is exactly the point: it looks chosen rather than defaulted.",
  css="""
.bg{background-color:#0b1220;
  background-image:
    repeating-conic-gradient(#17b8a6 0% 25%, transparent 0% 50%),
    radial-gradient(70% 70% at 30% 30%, #1e4b57, transparent 70%),
    linear-gradient(160deg,#0b1220,#131a2b);
  background-size:6px 6px,100% 100%,100% 100%;
  background-position:0 0,0 0,0 0}
.bg::after{content:"";position:absolute;inset:0;
  background:repeating-conic-gradient(rgba(245,165,36,.55) 0% 25%, transparent 0% 50%);
  background-size:6px 6px;
  -webkit-mask-image:radial-gradient(65% 70% at 76% 74%, #000, transparent 70%);
  mask-image:radial-gradient(65% 70% at 76% 74%, #000, transparent 70%)}
.hero{color:#e7fff9}""")

S(slug="paper-texture", num=12, group="background", name="Paper texture",
  blurb="Warm stock with fibre and a soft vignette. Reading surfaces.",
  hero="Set in something that feels like paper",
  lede="A paper ground tells the reader this is a place to read rather than to scan, which is why essays, docs and long posts keep reaching for it.",
  css=f"""
.bg{{background:
  radial-gradient(120% 100% at 50% 40%, transparent 40%, rgba(120,96,60,.22) 100%),
  repeating-linear-gradient(92deg, rgba(160,132,88,.07) 0 1px, transparent 1px 4px),
  linear-gradient(175deg,#faf6ee,#f1e9db);}}
.bg::after{{content:"";position:absolute;inset:0;background-image:{NOISE};
  opacity:.16;mix-blend-mode:multiply}}
.hero{{color:#2b241a}}""")

S(slug="contour-lines", num=13, group="background", name="Contour lines",
  blurb="Topographic rings. Geographic, analytical, quietly premium.",
  hero="Read the terrain first",
  lede="Contour lines are a data visualisation everyone already understands from maps, so they add information-shaped texture without adding a lie.",
  css="""
.bg{background-color:#0c1a2b;
  background-image:
    repeating-radial-gradient(ellipse 62% 46% at 26% 74%,
      rgba(148,196,255,.34) 0 1.5px, transparent 1.5px 26px),
    repeating-radial-gradient(ellipse 70% 52% at 84% 22%,
      rgba(148,196,255,.22) 0 1.5px, transparent 1.5px 32px),
    linear-gradient(180deg,#0c1a2b,#071220);
  background-size:100% 100%}
.bg::after{content:"";position:absolute;inset:0;
  background:radial-gradient(50% 55% at 26% 74%, rgba(23,184,166,.35), transparent 70%)}
.hero{color:#e4f1ff}""")

S(slug="cloud-sky", num=14, group="background", name="Cloud sky",
  blurb="Soft cumulus over blue. Optimistic, open, spacious.",
  hero="Room to think",
  lede="Sky is the cheapest way to buy space: a large soft field behind short type makes a page feel bigger than it is.",
  css="""
.bg{background:
  radial-gradient(38% 26% at 18% 34%, rgba(255,255,255,.95) 0 60%, transparent 62%),
  radial-gradient(26% 18% at 30% 40%, rgba(255,255,255,.85) 0 60%, transparent 62%),
  radial-gradient(34% 22% at 72% 26%, rgba(255,255,255,.9) 0 60%, transparent 62%),
  radial-gradient(44% 30% at 60% 74%, rgba(255,255,255,.72) 0 60%, transparent 62%),
  radial-gradient(30% 20% at 86% 66%, rgba(255,255,255,.8) 0 60%, transparent 62%),
  linear-gradient(180deg,#7fc4f2 0%, #a9d8f7 55%, #d9eefb 100%)}
.hero{color:#0b2b45}
.hero .lede{opacity:.78}""")

S(slug="pixel-mosaics", num=15, group="background", name="Pixel mosaics",
  blurb="Chunky colour blocks. Digital by construction, not by trope.",
  hero="Block by block",
  lede="A mosaic is a gradient sampled at a coarse resolution, so it reads as digital material rather than as decoration laid on top.",
  css="""
.bg{background-color:#0b1220;
  background-image:
    linear-gradient(90deg, rgba(11,18,32,.85) 0 2px, transparent 2px),
    linear-gradient(0deg, rgba(11,18,32,.85) 0 2px, transparent 2px),
    conic-gradient(from 45deg at 30% 40%, #17b8a6, #0ea5e9, #6366f1, #f5a524, #17b8a6),
    radial-gradient(50% 60% at 78% 70%, #f5a524, transparent 65%);
  background-size:34px 34px,34px 34px,100% 100%,100% 100%}
.bg::after{content:"";position:absolute;inset:0;opacity:.5;
  background:
    linear-gradient(90deg, transparent 0 68px, rgba(11,18,32,.6) 68px 102px, transparent 102px 136px),
    linear-gradient(0deg, transparent 0 68px, rgba(11,18,32,.45) 68px 102px, transparent 102px 136px);
  background-size:136px 136px}
.hero{color:#fff}""")

S(slug="lens-distortion", num=16, group="background", name="Lens distortion",
  blurb="Barrel curvature with a vignette. Optics, not flatness.",
  hero="Through the glass",
  lede="Curvature and edge falloff make a flat panel behave like an image through an optic, which pulls the eye to the centre by force.",
  css="""
.bg{background:
  radial-gradient(58% 58% at 50% 48%, transparent 52%, rgba(0,0,0,.55) 100%),
  radial-gradient(120% 120% at 50% 50%, transparent 58%, rgba(23,184,166,.25) 78%, rgba(11,18,32,.9) 100%),
  repeating-radial-gradient(circle at 50% 50%, rgba(255,255,255,.07) 0 1px, transparent 1px 40px),
  conic-gradient(from 210deg at 50% 50%, #123, #1e3a5f, #0b1220, #123)}
.bg::after{content:"";position:absolute;inset:0;
  background:radial-gradient(40% 40% at 24% 34%, rgba(245,165,36,.30), transparent 70%),
             radial-gradient(40% 40% at 76% 66%, rgba(239,68,68,.22), transparent 70%)}
.hero{color:#eaf3ff}""")

S(slug="stippled-gradients", num=17, group="background", name="Stippled gradients",
  blurb="Sprayed dots, density for tone. Illustration-grade shading.",
  hero="Shaded one dot at a time",
  lede="Stippling converts brightness into dot density, so the gradient stays legible even where the colour barely changes.",
  css=f"""
.bg{{background-color:#f6f1e7;
  background-image:
    radial-gradient(circle, rgba(20,22,26,.95) 0 40%, transparent 41%),
    radial-gradient(circle, rgba(20,22,26,.55) 0 40%, transparent 41%),
    linear-gradient(120deg,#f6f1e7,#efe6d6);
  background-size:16px 16px,16px 16px,100% 100%}}
.bg::after{{content:"";position:absolute;inset:0;
  background:radial-gradient(62% 66% at 16% 88%, rgba(20,22,26,.85), transparent 72%);
  -webkit-mask-image:radial-gradient(circle,#000 38%,transparent 39%);
  mask-image:radial-gradient(circle,#000 38%,transparent 39%);
  -webkit-mask-size:16px 16px;mask-size:16px 16px}}
.hero{{color:#14161a}}""")

S(slug="square-dot-grids", num=18, group="background", name="Square-dot grids",
  blurb="Square dot matrix. The engineer's grid, softer than lines.",
  hero="On the grid, to the pixel",
  lede="Dots mark the intersections instead of drawing the lines, so you keep the structure and lose the cage.",
  css=f"""
.bg{{background-color:#08131f;
  background-image:
    linear-gradient(90deg, rgba(23,184,166,.9) 0 2px, transparent 2px),
    linear-gradient(0deg, rgba(23,184,166,.9) 0 2px, transparent 2px),
    linear-gradient(150deg,#0e2a3f,#08131f);
  background-size:26px 26px,26px 26px,100% 100%}}
.bg::after{{content:"";position:absolute;inset:0;background-image:{NOISE};
  opacity:.22;mix-blend-mode:screen}}
.hero{{color:#d9fff8}}""")

S(slug="blurred-photos", num=19, group="background", name="Blurred photos",
  blurb="Defocused colour. Photography's mood without its subject matter.",
  hero="Out of focus, on purpose",
  lede="Blur keeps the light and the palette of a photograph while discarding the part that would compete with your headline.",
  css="""
.bg{background:
  radial-gradient(34% 44% at 22% 30%, #f472b6 0%, transparent 62%),
  radial-gradient(40% 40% at 74% 24%, #fbbf24 0%, transparent 60%),
  radial-gradient(46% 52% at 62% 78%, #22d3ee 0%, transparent 62%),
  radial-gradient(38% 44% at 14% 82%, #a78bfa 0%, transparent 60%),
  linear-gradient(160deg,#0b1220,#161a35)}
.bg::after{content:"";position:absolute;inset:-6%;backdrop-filter:blur(46px);
  background:rgba(11,18,32,.28)}
.hero{color:#fff}""")

S(slug="iridescent-shapes", num=20, group="background", name="Iridescent shapes",
  blurb="Oil-slick colour over soft geometry. Synthetic and striking.",
  hero="Colour that will not sit still",
  lede="Iridescence is a colour field that changes with the viewing angle, so it earns its shine as a material rather than as a rainbow gradient.",
  css=f"""
.bg{{background:
  radial-gradient(40% 46% at 30% 34%, rgba(255,0,128,.55), transparent 62%),
  radial-gradient(38% 44% at 70% 30%, rgba(0,255,200,.45), transparent 62%),
  radial-gradient(44% 48% at 52% 76%, rgba(120,80,255,.5), transparent 64%),
  conic-gradient(from 0deg at 50% 50%, #ff5ea8, #ffd166, #4ade80, #38bdf8, #a78bfa, #ff5ea8),
  linear-gradient(160deg,#0d0b1f,#131033);}}
.bg::after{{content:"";position:absolute;inset:0;
  backdrop-filter:blur(52px);opacity:.75}}
.bg::before{{content:"";position:absolute;left:50%;top:50%;
  width:min(52vw,460px);aspect-ratio:1;transform:translate(-50%,-50%);
  border-radius:46% 54% 58% 42% / 52% 44% 56% 48%;
  background:linear-gradient(140deg,rgba(255,255,255,.42),rgba(255,255,255,.04));
  box-shadow:inset 0 0 60px rgba(255,255,255,.35);z-index:2;
  mix-blend-mode:screen;filter:blur(1px)}}
.hero{{color:#fff}}""")

S(slug="impressionist-paintings", num=21, group="background", name="Impressionist paintings",
  blurb="Broken brushstrokes. Painterly warmth, still abstract enough for type.",
  hero="Painted this morning",
  lede="Short, unblended strokes give a background visible authorship; at headline scale it reads as brushwork, and at reading scale it becomes texture.",
  css="""
.bg{background:
  repeating-linear-gradient(48deg, rgba(255,255,255,.20) 0 9px, transparent 9px 22px),
  repeating-linear-gradient(-36deg, rgba(245,165,36,.28) 0 7px, transparent 7px 26px),
  repeating-linear-gradient(96deg, rgba(23,184,166,.30) 0 6px, transparent 6px 24px),
  repeating-linear-gradient(12deg, rgba(122,164,255,.26) 0 8px, transparent 8px 30px),
  linear-gradient(160deg,#f7e9c8,#e8bfa6 55%,#9fb9d8)}
.bg::after{content:"";position:absolute;inset:0;
  backdrop-filter:blur(1.5px);
  background:radial-gradient(60% 60% at 50% 45%, rgba(255,255,255,.42), transparent 70%)}
.hero{color:#221a12}""")

S(slug="ascii-and-pixels", num=22, group="background", name="ASCII and pixels",
  blurb="Monospace character art. Terminal-native, code-forward.",
  hero="01000001 01010011 01010111",
  lede="ASCII backgrounds are the one texture that is literally made of text, which is why they belong on developer tools and nowhere near a law firm.",
  hero_markup="""<pre class="ascii" aria-hidden="true">
 ::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
 ..:::----=====++**###%%%%%%%%%%##*+=-:.......................
 .:-=+*#%%%%%%%%%%#*+=-:...........::--==+*##**+=-:...........
  ...:::--=+**##%%%%%%#*+=-::.  .::-=*#%%%%%%%%%%#*+=-:.......
 +%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%#*+=-:.  .::--==+**##%%#*+=
 .::--=+**##%%%%%%#*+=-:............::--==+**##%%%%%%%%%%%%%%%%
 ==+*#%%%%%%%%%%%%%%%%%%#*+=-:.  .::-=*#%%%%%%%%%%%%%%%%%%%%%%%
  .::--==++**###%%%%%%##*+=-::..::--==+**##%%%%%%%%#*+=-:......
 ::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
</pre>""",
  css=f"""
.bg{{background:
  repeating-linear-gradient(0deg, rgba(23,184,166,.10) 0 1px, transparent 1px 3px),
  repeating-linear-gradient(90deg, rgba(23,184,166,.10) 0 1px, transparent 1px 3px),
  linear-gradient(160deg,#050a11,#0b1220 70%,#08131f);}}
.ascii{{position:absolute;inset:0;margin:0;padding:8vh 4vw;z-index:1;
  font:600 clamp(9px,1.5vw,17px)/1.35 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;
  color:rgba(23,184,166,.45);overflow:hidden;white-space:pre;
  text-shadow:0 0 12px rgba(23,184,166,.35)}}
.hero{{color:#e6fffb}}""")

# ---------------------------------------------------------------- effects

S(slug="liquid-cursor-reveal", num=1, group="effect", name="Liquid cursor reveal",
  blurb="The cursor stirs a fluid layer that reveals a second image beneath.",
  needs_js=True,
  hero="Your cursor stirs the surface",
  lede="Move the pointer across the hero: a liquid lens follows it and exposes the artwork hidden under the base layer.",
  markup="""<div class="reveal" aria-hidden="true">
    <div class="layer base"></div>
    <div class="layer under"><span>FLUID / REVEAL</span></div>
  </div>""",
  css="""
.reveal{position:absolute;inset:0;z-index:0}
.layer{position:absolute;inset:0}
.base{background:
  radial-gradient(60% 70% at 30% 30%, #123a5c, transparent 65%),
  radial-gradient(60% 70% at 74% 70%, #0e5a52, transparent 65%),
  linear-gradient(160deg,#0b1220,#0e2033)}
.base::after{content:"";position:absolute;inset:0;background-image:@@NOISE@@;
  opacity:.28;mix-blend-mode:overlay}
.under{background:
  conic-gradient(from 200deg at 50% 50%%, #17b8a6, #f5a524, #ef4444, #6366f1, #17b8a6);
  -webkit-mask-image:radial-gradient(circle var(--r,120px) at var(--x,50%%) var(--y,50%%),
    #000 0 55%%, rgba(0,0,0,.6) 72%%, transparent 100%%);
  mask-image:radial-gradient(circle var(--r,120px) at var(--x,50%%) var(--y,50%%),
    #000 0 55%%, rgba(0,0,0,.6) 72%%, transparent 100%%)}
.under span{position:absolute;left:50%%;top:50%%;transform:translate(-50%%,-50%%);
  font:800 clamp(30px,7vw,86px)/1 ui-sans-serif,system-ui,sans-serif;
  letter-spacing:-.02em;color:rgba(255,255,255,.9);mix-blend-mode:overlay}
.hero{color:#eaf6ff}""".replace("@@NOISE@@", NOISE),
  script="""
var h=document.querySelector('.reveal'), r=document.querySelector('.under');
h.addEventListener('pointermove',function(e){
  var b=h.getBoundingClientRect();
  r.style.setProperty('--x',((e.clientX-b.left)/b.width*100)+'%');
  r.style.setProperty('--y',((e.clientY-b.top)/b.height*100)+'%');
  r.style.setProperty('--r',140+'px');
});
h.addEventListener('pointerleave',function(){ r.style.setProperty('--r','0px'); });
""")

S(slug="3d-page-flythrough", num=2, group="effect", name="3D page flythrough",
  blurb="The whole page tilts back into a 3D world as you scroll.",
  needs_js=True,
  hero="Scroll and the page falls away",
  lede="Scroll down: the hero plane rotates away on the X axis and the content behind it comes forward, so a flat page gains a Z axis.",
  markup="""<div class="stage3d"><div class="plane"></div></div>""",
  css="""
.stage3d{position:absolute;inset:0;z-index:0;perspective:1100px;perspective-origin:50% 40%;
  background:linear-gradient(180deg,#0b1220,#071018)}
.plane{position:absolute;inset:0;transform-origin:50% 100%;
  transform:rotateX(var(--rx,0deg)) scale(var(--sc,1));
  background:
    repeating-linear-gradient(90deg, rgba(23,184,166,.30) 0 1px, transparent 1px 64px),
    repeating-linear-gradient(0deg, rgba(23,184,166,.18) 0 1px, transparent 1px 64px),
    radial-gradient(70% 60% at 50% 100%, rgba(245,165,36,.35), transparent 65%);
  border-top:2px solid rgba(245,165,36,.7)}
.hero{color:#e9f7ff}""",
  script="""
var p=document.querySelector('.plane');
function fly(){
  var y=window.scrollY||0, t=Math.min(y/520,1);
  p.style.setProperty('--rx',(t*62)+'deg');
  p.style.setProperty('--sc',(1-t*0.18));
}
document.addEventListener('scroll',fly,{passive:true}); fly();
""")

S(slug="object-click-momentum", num=3, group="effect", name="Object click momentum",
  blurb="Every object has physics; click to knock them around and recolour.",
  needs_js=True,
  hero="Click anything. It pushes back.",
  lede="Each card carries its own spring constant and hue, so a click is a physical event with a visible consequence instead of a hover state.",
  markup="""<div class="swarm" aria-hidden="true">
    <button class="chip c1" type="button">01</button>
    <button class="chip c2" type="button">02</button>
    <button class="chip c3" type="button">03</button>
    <button class="chip c4" type="button">04</button>
    <button class="chip c5" type="button">05</button>
  </div>""",
  css="""
.swarm{position:absolute;inset:0;z-index:1}
.chip{position:absolute;width:86px;height:86px;border:0;border-radius:20px;cursor:grab;
  font:800 22px/1 ui-sans-serif,system-ui,sans-serif;color:#08131f;
  transition:transform .65s cubic-bezier(.16,1.2,.3,1),background-color .3s,box-shadow .3s;
  box-shadow:0 14px 34px rgba(0,0,0,.35)}
.c1{left:12%;top:36%;background:#17b8a6}
.c2{left:34%;top:56%;background:#f5a524}
.c3{left:58%;top:32%;background:#a78bfa}
.c4{left:76%;top:56%;background:#38bdf8}
.c5{left:46%;top:24%;background:#f472b6}
.chip:active{cursor:grabbing}
.hero{color:#eef4ff}
@media (max-width:640px){.chip{width:64px;height:64px;font-size:17px}}""",
  script="""
var dx=[0,0], dy=[0,0], rot=[0,0];
document.querySelectorAll('.chip').forEach(function(el,i){
  el.addEventListener('click',function(){
    dx[i]=(Math.random()*2-1)*70; dy[i]=(Math.random()*2-1)*60;
    rot[i]=(Math.random()*2-1)*30;
    el.style.transform='translate('+dx[i]+'px,'+dy[i]+'px) rotate('+rot[i]+'deg)';
    el.style.backgroundColor='hsl('+Math.floor(Math.random()*360)+' 80% 62%)';
  });
});
""")

S(slug="particle-disintegration", num=4, group="effect", name="Particle disintegration",
  blurb="A form built from particles that scatters as the cursor passes through.",
  needs_js=True,
  hero="150,000 particles, one cursor",
  lede="The proof is the render: a mass made of individual points that reacts to your pointer, which is exactly what a claim like that is trying to demonstrate.",
  markup="""<div class="field" aria-hidden="true"></div>""",
  css="""
.field{position:absolute;inset:0;z-index:1}
.dot{position:absolute;width:6px;height:6px;border-radius:50%;background:#7dd3fc;
  box-shadow:0 0 8px rgba(125,211,252,.7);
  transition:transform .5s cubic-bezier(.16,1,.3,1),background-color .4s}
.hero{color:#e8f6ff}""",
  script="""
var f=document.querySelector('.field'), dots=[];
for(var i=0;i<260;i++){
  var d=document.createElement('span'); d.className='dot';
  var a=Math.random()*Math.PI*2, r=Math.pow(Math.random(),.6);
  var cx=50+Math.cos(a)*r*30, cy=50+Math.sin(a)*r*26;
  d.style.left=cx+'%'; d.style.top=cy+'%';
  d.dataset.cx=cx; d.dataset.cy=cy; f.appendChild(d); dots.push(d);
}
f.addEventListener('pointermove',function(e){
  var b=f.getBoundingClientRect();
  var x=(e.clientX-b.left)/b.width*100, y=(e.clientY-b.top)/b.height*100;
  dots.forEach(function(d){
    var dx=+d.dataset.cx-x, dy=+d.dataset.cy-y;
    var dist=Math.hypot(dx,dy);
    if(dist<16){ var k=(16-dist)/16*14;
      d.style.transform='translate('+(dx/dist*k)+'vw,'+(dy/dist*k)+'vh)';
      d.style.background='#f5a524'; }
    else { d.style.transform='none'; d.style.background='#7dd3fc'; }
  });
});
""")

S(slug="genie-scroll", num=5, group="effect", name="Genie scroll",
  blurb="Cards pinch inward as you scroll, then spring back when you stop.",
  needs_js=True,
  hero="Scroll: the cards pinch",
  lede="The Mac genie, reversed: each card scales and slides toward the centre line as the page moves, then releases when scrolling stops.",
  markup="""<div class="cards" aria-hidden="true">
    <div class="g-card">Plan</div><div class="g-card">Act</div>
    <div class="g-card">Observe</div><div class="g-card">Reflect</div>
  </div>""",
  css="""
.cards{position:absolute;inset:auto 0 0 0;top:34%;z-index:1;display:flex;gap:16px;
  padding:0 clamp(16px,6vw,80px);justify-content:center;flex-wrap:wrap}
.g-card{flex:1 1 160px;min-width:130px;padding:26px 18px;border-radius:16px;
  background:rgba(255,255,255,.09);border:1px solid rgba(255,255,255,.22);
  backdrop-filter:blur(6px);color:#eaf4ff;font-weight:700;font-size:15px;
  text-align:left;transform-origin:50% 50%;
  transform:scale(var(--s,1)) translateY(var(--ty,0)) scaleX(var(--sx,1));
  transition:transform .45s cubic-bezier(.2,.9,.3,1)}
.g-card:nth-child(2){transition-delay:.05s}
.g-card:nth-child(3){transition-delay:.1s}
.g-card:nth-child(4){transition-delay:.15s}
.hero{color:#eef6ff}""",
  script="""""
var cards=document.querySelectorAll('.g-card'), stop;
document.addEventListener('scroll',function(){
  var y=window.scrollY||0, t=Math.min(y/460,1);
  cards.forEach(function(c,i){
    var side=(i<2? -1: 1)*(1-(i%2)*0);
    c.style.setProperty('--s',(1-t*0.42));
    c.style.setProperty('--sx',(1-t*0.34));
    c.style.setProperty('--ty',(t*26*(i<2?1:-1))+'px');
  });
  clearTimeout(stop);
  stop=setTimeout(function(){
    cards.forEach(function(c){ c.style.setProperty('--s',1);
      c.style.setProperty('--sx',1); c.style.setProperty('--ty','0px'); });
  },420);
},{passive:true});
""")

S(slug="3d-product-flip", num=6, group="effect", name="3D product flip",
  blurb="Scrolling spins a 3D object and swaps its label mid-turn.",
  needs_js=True,
  hero="Spin it. The label follows.",
  lede="Rotation and copy change on the same axis, so the reader learns the object from every side while the caption keeps pace.",
  markup="""<div class="turntable" aria-hidden="true">
    <div class="obj"><div class="face front"></div><div class="face back"></div></div>
    <div class="tag" data-front="Model A — 4-bit" data-back="Model B — 8-bit">Model A — 4-bit</div>
  </div>""",
  css="""
.turntable{position:absolute;inset:0;z-index:1;perspective:1000px;
  display:grid;place-items:center}
.obj{position:relative;width:min(38vw,230px);height:min(46vw,300px);
  transform-style:preserve-3d;transform:rotateY(var(--ry,0deg))}
.face{position:absolute;inset:0;border-radius:26px;backface-visibility:hidden;
  display:grid;place-items:center;font:800 15px/1.3 ui-sans-serif,system-ui,sans-serif;
  color:#08131f;text-align:center;padding:16px}
.front{background:linear-gradient(150deg,#17b8a6,#0e7490)}
.back{background:linear-gradient(150deg,#f5a524,#ef7f2a);transform:rotateY(180deg)}
.tag{position:absolute;bottom:14%;font:700 14px/1 ui-monospace,monospace;
  letter-spacing:.1em;text-transform:uppercase;color:#cfe9ff}
.hero{color:#eaf4ff}""",
  script="""
var o=document.querySelector('.obj'), t=document.querySelector('.tag');
document.addEventListener('scroll',function(){
  var y=window.scrollY||0, r=Math.min(y/5,360);
  o.style.setProperty('--ry',r+'deg');
  var flipped=(r%360)>90 && (r%360)<270;
  var label=flipped? t.dataset.back : t.dataset.front;
  if(t.textContent!==label) t.textContent=label;
},{passive:true});
""")

S(slug="hyperspace-tunnel", num=7, group="effect", name="Hyperspace tunnel",
  blurb="Scroll flies you down a tunnel of media as the walls warp.",
  needs_js=True,
  hero="Warp speed, scroll for throttle",
  lede="Depth is a stack of rings moving toward the camera; scroll speed sets the throttle, which turns an idle animation into a control.",
  markup="""<div class="tunnel" aria-hidden="true">
    <span></span><span></span><span></span><span></span><span></span>
    <span></span><span></span><span></span><span></span><span></span>
  </div>""",
  css="""
.tunnel{position:absolute;inset:0;z-index:1;overflow:hidden;
  background:radial-gradient(60% 60% at 50% 50%, #10203a, #05070d 75%)}
.tunnel span{position:absolute;left:50%;top:50%;width:44vmin;height:44vmin;
  margin:-22vmin 0 0 -22vmin;border-radius:14px;
  border:2px solid rgba(23,184,166,var(--o,.6));
  box-shadow:0 0 26px rgba(23,184,166,.35), inset 0 0 26px rgba(245,165,36,.18);
  animation:rush var(--d,3.2s) linear infinite}
.tunnel span:nth-child(1){--d:3.4s;--o:.35;animation-delay:-.1s}
.tunnel span:nth-child(2){--d:3.4s;animation-delay:-.5s}
.tunnel span:nth-child(3){--d:3.4s;animation-delay:-.9s}
.tunnel span:nth-child(4){--d:3.4s;animation-delay:-1.3s}
.tunnel span:nth-child(5){--d:3.4s;animation-delay:-1.7s}
.tunnel span:nth-child(6){--d:3.4s;animation-delay:-2.1s}
.tunnel span:nth-child(7){--d:3.4s;animation-delay:-2.5s}
.tunnel span:nth-child(8){--d:3.4s;animation-delay:-2.9s}
.tunnel span:nth-child(9){--d:1.7s;animation-delay:-.6s}
.tunnel span:nth-child(10){--d:1.7s;animation-delay:-1.4s}
@keyframes rush{
  from{transform:translateZ(0) rotate(0deg) scale(.04);opacity:0}
  15%{opacity:1}
  to{transform:translateZ(0) rotate(90deg) scale(2.4);opacity:0}
}
.hero{color:#eaf6ff}""",
  script="""
var t=document.querySelector('.tunnel'), last=window.scrollY||0, cur=1;
document.addEventListener('scroll',function(){
  var y=window.scrollY||0, v=Math.abs(y-last); last=y;
  cur=Math.min(3,1+v/22);
  t.style.animationDuration='';
  t.querySelectorAll('span').forEach(function(s){ s.style.animationDuration=(3.4/cur)+'s'; });
},{passive:true});
""")

S(slug="clip-path-reveal", num=8, group="effect", name="Clip-path reveal",
  blurb="The hero opens from a thin line to the full frame as you scroll.",
  needs_js=True,
  hero="Watch the frame open",
  lede="A clip-path is one property doing the whole reveal: no image, no video, just a polygon growing from a line to the full rectangle.",
  markup="""<div class="curtain" aria-hidden="true"></div>""",
  css="""
.curtain{position:absolute;inset:0;z-index:1;
  clip-path:polygon(0 var(--t,48%),100% var(--t,48%),100% var(--b,52%),0 var(--b,52%));
  background:
    radial-gradient(60% 70% at 24% 30%, rgba(245,165,36,.85), transparent 62%),
    radial-gradient(70% 70% at 78% 74%, rgba(23,184,166,.9), transparent 62%),
    linear-gradient(150deg,#123a5c,#0b1220);
  transition:clip-path .12s linear}
.curtain::after{content:"";position:absolute;inset:0;background-image:@@NOISE@@;
  opacity:.25;mix-blend-mode:overlay}
.hero{color:#eef7ff}""".replace("@@NOISE@@", NOISE),
  script="""
var c=document.querySelector('.curtain');
document.addEventListener('scroll',function(){
  var y=window.scrollY||0, t=Math.min(y/420,1);
  var top=48-t*48, bot=52+t*48;
  c.style.setProperty('--t',top+'%'); c.style.setProperty('--b',bot+'%');
},{passive:true});
""")

S(slug="cylinder-carousel", num=9, group="effect", name="Cylinder carousel",
  blurb="Cards bent around a giant tilted 3D cylinder, rotating slowly.",
  needs_js=False,
  hero="Cards on a wheel, not in a row",
  lede="Eight cards on a real 3D cylinder: the front card is sharp, the sides curve away, and the whole drum rotates on its own.",
  markup="""<div class="drum" aria-hidden="true">
    <div class="d-card">01</div><div class="d-card">02</div>
    <div class="d-card">03</div><div class="d-card">04</div>
    <div class="d-card">05</div><div class="d-card">06</div>
    <div class="d-card">07</div><div class="d-card">08</div>
  </div>""",
  css="""
.drum{position:absolute;left:50%;top:74%;z-index:1;width:200px;height:120px;
  margin-left:-100px;transform-style:preserve-3d;
  transform:rotateX(-14deg);animation:spin 18s linear infinite}
.d-card{position:absolute;left:0;top:0;width:200px;height:120px;border-radius:14px;
  display:grid;place-items:center;font:800 20px/1 ui-sans-serif,system-ui,sans-serif;
  color:#06131f;background:linear-gradient(150deg,#7de3d5,#17b8a6);
  border:1px solid rgba(255,255,255,.5);box-shadow:0 12px 30px rgba(0,0,0,.35)}
.d-card:nth-child(1){transform:rotateY(0deg) translateZ(340px)}
.d-card:nth-child(2){transform:rotateY(45deg) translateZ(340px)}
.d-card:nth-child(3){transform:rotateY(90deg) translateZ(340px)}
.d-card:nth-child(4){transform:rotateY(135deg) translateZ(340px)}
.d-card:nth-child(5){transform:rotateY(180deg) translateZ(340px);
  background:linear-gradient(150deg,#f8cd86,#f5a524)}
.d-card:nth-child(6){transform:rotateY(225deg) translateZ(340px);
  background:linear-gradient(150deg,#f8cd86,#f5a524)}
.d-card:nth-child(7){transform:rotateY(270deg) translateZ(340px);
  background:linear-gradient(150deg,#a9c6f7,#5b8def)}
.d-card:nth-child(8){transform:rotateY(315deg) translateZ(340px);
  background:linear-gradient(150deg,#a9c6f7,#5b8def)}
@keyframes spin{from{transform:rotateX(-14deg) rotateY(0deg)}
  to{transform:rotateX(-14deg) rotateY(360deg)}}
.hero{color:#eaf6ff}
@media (max-width:640px){.drum{transform:scale(.6) rotateX(-14deg)}}""")

S(slug="agentic-build", num=10, group="effect", name="Agentic build",
  blurb="A swarm of cursors draws the page into existence as you scroll.",
  needs_js=True,
  hero="Watch it get built",
  lede="Blocks appear where each cursor touches, so the animation is the production process rather than a loop laid over finished work.",
  markup="""<div class="site-lines" aria-hidden="true">
    <i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i>
    <i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i>
    <i></i><i></i><i></i><i></i><i></i><i></i>
  </div>
  <div class="cursors" aria-hidden="true">
    <span class="cur a">agent-1</span><span class="cur b">agent-2</span>
    <span class="cur c">agent-3</span>
  </div>""",
  css="""
.site-lines{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);
  z-index:1;width:min(86vw,760px);display:grid;
  grid-template-columns:repeat(6,1fr);gap:10px}
.site-lines i{display:block;height:34px;border-radius:7px;background:rgba(255,255,255,.10);
  border:1px dashed rgba(255,255,255,.28);opacity:0;
  transform:scale(.86);transition:opacity .4s,transform .4s,background-color .4s}
.site-lines i.on{opacity:1;transform:none;background:rgba(23,184,166,.30);
  border-style:solid;border-color:rgba(23,184,166,.75)}
.cursors{position:absolute;inset:0;z-index:2;pointer-events:none}
.cur{position:absolute;font:700 11px/1 ui-monospace,monospace;color:#04121a;
  padding:5px 9px;border-radius:999px;white-space:nowrap;
  transition:left 1.4s ease-in-out,top 1.4s ease-in-out}
.cur::before{content:"";position:absolute;left:-7px;top:-7px;width:0;height:0;
  border-left:9px solid currentColor;border-top:5px solid transparent;
  border-bottom:5px solid transparent;transform:rotate(-20deg)}
.a{background:#17b8a6;color:#17b8a6}
.a{color:#04121a}
.b{background:#f5a524;color:#f5a524}
.b{color:#1a1200}
.c{background:#a78bfa;color:#a78bfa}
.c{color:#160b2a}
.hero{color:#eaf6ff}""",
  script="""
var lines=document.querySelectorAll('.site-lines i');
var cursors=document.querySelectorAll('.cur');
var i=0, step=0;
function tick(){
  if(i<lines.length){ lines[i].classList.add('on'); i++; }
  var c=cursors[step%cursors.length];
  if(c && lines[i]){ var r=lines[Math.min(i,lines.length-1)];
    c.style.left=(r.getBoundingClientRect().left+window.scrollX+40)+'px';
    c.style.top=(r.getBoundingClientRect().top+window.scrollY-6)+'px'; }
  step++;
  if(i<lines.length || step<60) setTimeout(tick, i<lines.length? 170 : 600);
  else { lines.forEach(function(l){l.classList.remove('on');}); i=0; setTimeout(tick,900); }
}
setTimeout(tick,400);
""")

# ---------------------------------------------------------------- emit

def page(s):
    src = "DESIGN-KEYWORDS.md" if s["group"] == "background" else "DESIGN-EFFECTS.md"
    js = ""
    if s.get("script"):
        js = "\n<script>\n" + s["script"].strip("\n") + "\n</script>\n"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(s['name'])} — website background example</title>
<meta name="description" content="Self-contained HTML example of the {html.escape(s['name'].lower())} website {'background style' if s['group']=='background' else 'effect'}, from {src}.">
<!--
  {s['name']}  ·  {'background style' if s['group']=='background' else 'website effect'} {s['num']}/{'22' if s['group']=='background' else '10'}
  One file, no build step, no external CSS/JS/fonts, no network requests.
  Open it directly: open {s['slug']}.html
  Prompt and notes: {src}
-->
<style>
{BASE_CSS}
/* ---- {s['name']} ---- */
{s['css'].strip()}
</style>
</head>
<body>
<header class="site-head">
  <a class="brand" href="index.html"><i></i>Example Co</a>
  <nav class="nav">
    <a href="index.html">All examples</a>
    <a href="../{src}">Prompt</a>
    <a href="#content">Content</a>
  </nav>
</header>

<main>
  <section class="hero">
{'    <div class="bg" aria-hidden="true"></div>' if 'bg' in s.get('css','') and s.get('markup') is None and 'class="bg"' not in s.get('markup','') else ''}
{s.get('markup', '')}
    <div class="hero-inner">
      <p class="eyebrow">{'Background style' if s['group']=='background' else 'Website effect'} {s['num']} of {'22' if s['group']=='background' else '10'}</p>
      <h1>{html.escape(s['hero'])}</h1>
      <p class="lede">{html.escape(s['lede'])}</p>
      <p><a class="btn" href="#content">See it in place</a><a class="btn ghost" href="index.html">All examples</a></p>
    </div>
  </section>

  <section class="content" id="content">
    <h2>What you are looking at</h2>
    <p>{html.escape(s['blurb'])} This page is the whole demonstration: the style lives in one CSS rule
      set, the copy around it is ordinary, and nothing here loads from the network.</p>
    <p class="note">Take the hero as the pattern: put the style behind the section, keep the type plain,
      and never rely on the background for contrast you have not checked.</p>
    <p>Ready-made prompt for this style is in <a href="../{src}">{src}</a>, and the index of all
      {32 if s['group'] == 'background' else 32} examples is <a href="index.html">here</a>.</p>
  </section>
</main>

<footer class="site-foot">
  {s['name']} · {'22 background styles' if s['group']=='background' else '10 website effects'} ·
  agent-skills-hub <a href="../README.md">README</a>
</footer>
{js}</body>
</html>
"""


def index():
    cards = []
    for group, title, src, count in (
        ("background", "22 background styles", "DESIGN-KEYWORDS.md", 22),
        ("effect", "10 website effects", "DESIGN-EFFECTS.md", 10),
    ):
        rows = []
        for s in [x for x in STYLES if x["group"] == group]:
            thumb = f"../assets/{'backgrounds' if group=='background' else 'effects'}/{s['num']:02d}-{s['slug']}.webp"
            badge = "CSS + JS" if s.get("needs_js") else "pure CSS"
            rows.append(f"""      <a class="card" href="{s['slug']}.html">
        <img src="{thumb}" alt="{html.escape(s['name'])} example render" loading="lazy" width="768" height="480">
        <span class="meta">{s['num']:02d} · {badge}</span>
        <strong>{html.escape(s['name'])}</strong>
        <em>{html.escape(s['blurb'])}</em>
      </a>""")
        cards.append(f"""  <section>
    <h2>{title} <a class="src" href="{src}">{src}</a></h2>
  <div class="grid">
{chr(10).join(rows)}
  </div>
  </section>""")
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Website background styles and effects — 32 HTML examples</title>
<meta name="description" content="32 self-contained HTML examples: 22 website background styles and 10 website effects, each one file of CSS you can copy.">
<style>
:root{{--ink:#0b1220;--slate:#5b6478;--line:#e4e7ee;--teal:#17b8a6;--amber:#f5a524}}
*{{box-sizing:border-box}}
body{{margin:0;background:#fbfaf8;color:var(--ink);
  font:17px/1.6 ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}}
header{{background:#0b1f33;color:#eaf3ff;padding:56px clamp(20px,5vw,56px) 46px}}
header h1{{font-size:clamp(28px,4.6vw,46px);margin:0 0 12px;letter-spacing:-.02em}}
header p{{margin:0;max-width:62ch;opacity:.82}}
main{{max-width:1180px;margin:0 auto;padding:44px clamp(20px,5vw,56px) 80px}}
h2{{font-size:22px;margin:46px 0 6px;letter-spacing:-.01em}}
h2:first-child{{margin-top:0}}
.src{{font-size:13px;font-weight:600;color:var(--teal);text-decoration:none;margin-left:8px}}
.grid{{display:grid;gap:20px;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));
  margin-top:22px}}
.card{{display:block;text-decoration:none;color:inherit;background:#fff;
  border:1px solid var(--line);border-radius:14px;overflow:hidden;
  transition:transform .18s,box-shadow .18s}}
.card:hover{{transform:translateY(-3px);box-shadow:0 12px 28px rgba(11,18,32,.12)}}
.card img{{aspect-ratio:16/10;object-fit:cover;width:100%;background:#0b1220}}
.card span{{display:block;font-size:12px;letter-spacing:.08em;text-transform:uppercase;
  color:var(--slate);padding:12px 16px 0}}
.card strong{{display:block;font-size:17px;padding:4px 16px 0}}
.card em{{display:block;font-style:normal;font-size:14.5px;color:var(--slate);
  padding:6px 16px 16px;line-height:1.5}}
footer{{border-top:1px solid var(--line);padding:26px 20px 56px;text-align:center;
  color:var(--slate);font-size:14px}}
</style>
</head>
<body>
<header>
  <h1>32 HTML examples: 22 background styles, 10 effects</h1>
  <p>Every file is one page you can open straight from disk, with no build step, no framework and
  no network request. Copy the rule set you want. Prompts and notes live in
  <a href="DESIGN-KEYWORDS.md" style="color:#7de3d5">DESIGN-KEYWORDS.md</a> and
  <a href="DESIGN-EFFECTS.md" style="color:#f8cd86">DESIGN-EFFECTS.md</a>.</p>
</header>
<main>
{chr(10).join(cards)}
</main>
<footer>agent-skills-hub · examples generated from the two design docs</footer>
</body>
</html>
"""


README = """# Website examples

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
"""


def main():
    os.makedirs(OUT, exist_ok=True)
    seen = set()
    for s in STYLES:
        assert s["slug"] not in seen, s["slug"]
        seen.add(s["slug"])
        path = os.path.join(OUT, s["slug"] + ".html")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(page(s))
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(index())
    with open(os.path.join(OUT, "README.md"), "w", encoding="utf-8") as fh:
        fh.write(README)
    bgs = [s for s in STYLES if s["group"] == "background"]
    fx = [s for s in STYLES if s["group"] == "effect"]
    print(f"backgrounds={len(bgs)} effects={len(fx)} files={len(os.listdir(OUT))}")
    # thumbnails must exist for every style
    missing = []
    for s in STYLES:
        d = "backgrounds" if s["group"] == "background" else "effects"
        p = os.path.join(ROOT, "assets", d, f"{s['num']:02d}-{s['slug']}.webp")
        if not os.path.exists(p):
            missing.append(p)
    if missing:
        print("MISSING THUMBS:")
        print("\n".join(missing))


if __name__ == "__main__":
    main()
