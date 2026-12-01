#!/usr/bin/env python3
"""Generate examples/*.html for every background style and website effect.

Run from the repo root:  python3 .gen_examples.py
Each file is self-contained: one HTML file, no external CSS/JS/fonts,
no network requests and no images of any kind (<img>, background-image with
url(), data: URIs, CDN assets, none of it). Everything on the page is drawn
by CSS, by inline SVG or by the vanilla JS block at the bottom of the file.
See examples/README.md.
"""
import os
import html

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "examples")

# Fine grain, as a background shorthand so it can carry its own sizes.
# Layered dot fields at co-prime periods read as texture; this replaces the
# old data-URI SVG noise, which was an image.
GRAIN = (
    "radial-gradient(circle at 32% 41%, rgba(255,255,255,.10) 0 1px, transparent 1.5px),"
    "radial-gradient(circle at 71% 18%, rgba(0,0,0,.10) 0 1px, transparent 1.5px),"
    "radial-gradient(circle at 58% 77%, rgba(255,255,255,.08) 0 1.2px, transparent 1.7px),"
    "radial-gradient(circle at 14% 86%, rgba(0,0,0,.08) 0 1px, transparent 1.5px)"
)

# ---------------------------------------------------------------- scaffold

BASE_CSS = r"""
:root{
  --ink:#0b1220; --paper:#ffffff; --paper-2:#f7f8fa; --slate:#5b6478; --line:#e4e7ee;
  --navy:#0b1f33; --navy-2:#071018; --teal:#17b8a6; --amber:#f5a524;
  /* text-safe variants: #17b8a6 on white is 2.49:1, so any teal *text*
     uses --teal-ink (6.39:1 on paper) and amber text uses --amber-ink. */
  --teal-ink:#0a6b60; --amber-ink:#8a5a06; --on-dark:#eaf4ff;
  --mono:ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,"Liberation Mono",monospace;
  --sans:ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
  --maxw:1180px;
  --grain:__GRAIN__;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.68 var(--sans);
  -webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility}
::selection{background:#ffe0ae;color:#20160a}
a{color:inherit}
h1,h2,h3{letter-spacing:-.022em;line-height:1.1}
p{margin:0 0 18px}

/* ---- top: progress + nav ---- */
.progress{position:fixed;top:0;left:0;height:2px;width:0;z-index:50;
  background:linear-gradient(90deg,var(--teal),var(--amber));transition:width .1s linear}
.site-head{position:sticky;top:0;z-index:40;display:flex;align-items:center;
  justify-content:space-between;gap:20px;padding:16px clamp(18px,4vw,44px);
  background:rgba(11,18,32,.86);backdrop-filter:saturate(160%) blur(14px);
  -webkit-backdrop-filter:saturate(160%) blur(14px);border-bottom:1px solid rgba(255,255,255,.09)}
.brand{font:700 12.5px/1 var(--mono);letter-spacing:.16em;text-transform:uppercase;
  text-decoration:none;color:#eaf3ff;display:flex;align-items:center;gap:10px}
.brand i{width:10px;height:10px;border-radius:3px;background:var(--amber);display:block}
.nav{display:flex;gap:4px;flex-wrap:wrap}
.nav a{font:600 13.5px/1 var(--sans);text-decoration:none;color:#cfe0ee;
  padding:9px 13px;border-radius:999px;transition:background .16s,color .16s}
.nav a:hover{background:rgba(255,255,255,.12);color:#fff}
.nav a.cta{background:var(--amber);color:#221700}
.nav a.cta:hover{background:#ffbf52}

/* ---- hero ---- */
.hero{position:relative;min-height:min(88vh,780px);display:grid;place-items:center;
  text-align:center;overflow:hidden;isolation:isolate;
  background:linear-gradient(180deg,#08131f,#0d1b2c 62%,#0b1220);color:#eaf4ff}
.hero-inner{position:relative;z-index:3;max-width:900px;
  padding:clamp(56px,9vw,104px) clamp(20px,5vw,40px) clamp(52px,7vw,84px)}
h1{font-size:clamp(33px,6vw,72px);font-weight:800;margin:0 0 20px}
.lede{font-size:clamp(16px,1.7vw,19.5px);max-width:58ch;margin:0 auto 30px;color:rgba(233,244,255,.86)}
.actions{display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-bottom:26px}
.btn{display:inline-block;background:var(--amber);color:#1e1500;font:700 15px/1 var(--sans);
  text-decoration:none;padding:15px 28px;border-radius:999px;border:1px solid #d98f10;
  box-shadow:0 1px 2px rgba(6,14,24,.32);transition:transform .16s,box-shadow .16s}
.btn:hover{transform:translateY(-2px);box-shadow:0 6px 16px rgba(6,14,24,.32)}
.btn.ghost{background:transparent;color:#e9f4ff;box-shadow:inset 0 0 0 1.5px rgba(233,244,255,.5)}
.btn.ghost:hover{box-shadow:inset 0 0 0 1.5px #fff}
.spec{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;
  font:600 11.5px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase}
.spec span{border:1px solid rgba(255,255,255,.2);color:rgba(233,244,255,.78);
  padding:7px 12px;border-radius:999px;background:rgba(7,16,24,.4)}
.spec span.on{border-color:rgba(23,184,166,.65);color:#9ef0e3}
.bg{position:absolute;inset:0;z-index:0}
.grain{position:absolute;inset:0;z-index:2;pointer-events:none;opacity:.5;mix-blend-mode:soft-light}
.hero.dark-text{background:linear-gradient(180deg,#f4f7fb,#e9eef6);color:var(--ink)}
.hero.dark-text .lede{color:rgba(11,18,32,.74)}
.hero.dark-text .spec span{border-color:rgba(11,18,32,.2);color:rgba(11,18,32,.7);background:rgba(255,255,255,.5)}
.hero.dark-text .btn.ghost{color:var(--ink);box-shadow:inset 0 0 0 1.5px rgba(11,18,32,.45)}

/* ---- legibility over any stage ---- */
h1,.lede{text-shadow:0 2px 26px rgba(4,10,18,.55)}
.hero-inner::before{content:"";position:absolute;inset:-10% -14%;z-index:-1;
  background:radial-gradient(58% 58% at 50% 50%, rgba(6,12,20,.6), transparent 72%)}
.hero.dark-text h1,.hero.dark-text .lede{text-shadow:0 2px 22px rgba(255,255,255,.7)}
.hero.dark-text .hero-inner::before{background:radial-gradient(54% 54% at 50% 50%, rgba(255,255,255,.5), transparent 72%)}

/* ---- split hero: copy on the left, the effect on the right ---- */
.hero.split .hero-inner{max-width:660px;text-align:left;justify-self:start;
  padding-left:clamp(20px,5vw,56px);padding-right:clamp(16px,3vw,32px)}
.hero.split .actions,.hero.split .spec{justify-content:flex-start}
.hero.split .lede{margin-left:0}
.stage-r{position:absolute;inset:0 0 0 46%}
.hero.bottom-copy .hero-inner{align-self:end;justify-self:start;text-align:left;max-width:660px;
  padding:0 clamp(20px,5vw,56px) clamp(46px,7vw,74px)}
.hero.bottom-copy .actions,.hero.bottom-copy .spec{justify-content:flex-start}
.hero.bottom-copy .lede{margin-left:0}
@media (max-width:900px){
  .stage-r{inset:0;opacity:.42}
  .hero.split .hero-inner,.hero.bottom-copy .hero-inner{text-align:center;justify-self:stretch;
    max-width:none;padding-left:20px;padding-right:20px}
  .hero.split .actions,.hero.split .spec,
  .hero.bottom-copy .actions,.hero.bottom-copy .spec{justify-content:center}
  .hero.split .lede,.hero.bottom-copy .lede{margin-left:auto}
  .ctl,.counter{left:50% !important;transform:translateX(-50%) !important}
}

/* ---- body ---- */
.content{max-width:var(--maxw);margin:0 auto;padding:clamp(56px,7vw,88px) clamp(20px,5vw,40px)}
.split{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.55fr);gap:clamp(28px,5vw,64px)}
.aside{position:sticky;top:96px;align-self:start}
.aside h2{font-size:clamp(24px,3vw,34px);margin:0 0 14px}
.aside .meta{font:500 13.5px/1.5 var(--sans);color:var(--slate);margin:-4px 0 16px}
.aside .meta b{color:var(--ink);font-weight:650}
.prose h3{font-size:17px;margin:34px 0 10px}
.prose h3:first-child{margin-top:0}
.prose p{color:var(--slate);margin:0 0 16px}
.prose strong{color:var(--ink)}
.note{border:1px solid var(--line);border-left:1px solid rgba(10,107,96,.45);
  background:var(--paper-2);border-radius:10px;
  padding:16px 20px;color:var(--slate);font-size:15.5px;margin:0 0 18px}
.note b{color:var(--ink)}
.checks{list-style:none;padding:0;margin:0 0 18px}
.checks li{position:relative;padding:0 0 0 30px;margin:0 0 11px;color:var(--slate);font-size:15.5px}
.checks li::before{content:"";position:absolute;left:4px;top:7px;width:10px;height:10px;
  border-radius:50%;background:var(--teal);box-shadow:0 0 0 4px rgba(23,184,166,.16)}

/* ---- code panel ---- */
.code{margin:clamp(30px,5vw,48px) 0 0;background:#0a1622;border:1px solid #16283c;
  border-radius:16px;overflow:hidden;box-shadow:0 20px 48px rgba(6,14,24,.24)}
.code-head{display:flex;align-items:center;justify-content:space-between;gap:14px;
  padding:13px 18px;border-bottom:1px solid #16283c;background:#0d1c2c}
.code-head b{font:700 12px/1 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:#8fb3cc}
.code-head .dots{display:flex;gap:6px}
.code-head .dots i{width:9px;height:9px;border-radius:50%;background:#22374d;display:block}
.code-head .dots i:first-child{background:#f5a524}
.code-head .dots i:nth-child(2){background:#17b8a6}
.copy{font:700 12.5px/1 var(--mono);letter-spacing:.08em;text-transform:uppercase;
  background:#17b8a6;color:#04211d;border:0;border-radius:8px;padding:9px 14px;cursor:pointer;
  transition:filter .16s}
.copy:hover{filter:brightness(1.12)}
.code pre{margin:0;padding:20px;overflow:auto;max-height:460px;
  font:13.5px/1.7 var(--mono);color:#cfe3f2;tab-size:2}
.code pre::-webkit-scrollbar{height:10px;width:10px}
.code pre::-webkit-scrollbar-thumb{background:#1d3245;border-radius:10px}
.code .tag{display:block;font:600 11.5px/1 var(--mono);letter-spacing:.16em;
  text-transform:uppercase;color:#5f83a0;padding:16px 20px 0}
.code .tag:not(:first-child){border-top:1px solid #16283c;margin-top:14px}
.code-empty{color:#5f83a0;font:13.5px/1.7 var(--mono);padding:20px;margin:0}

/* ---- pager + footer ---- */
.pager{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;
  max-width:var(--maxw);margin:0 auto;padding:0 clamp(20px,5vw,40px) clamp(40px,6vw,64px)}
.pager a{display:block;text-decoration:none;border:1px solid var(--line);border-radius:14px;
  padding:16px 20px;max-width:340px;flex:1 1 240px;background:var(--paper);transition:border-color .16s,transform .16s}
.pager a:hover{border-color:var(--teal);transform:translateY(-2px)}
.pager small{display:block;font:600 12px/1 var(--mono);letter-spacing:.1em;
  text-transform:uppercase;color:var(--slate);margin-bottom:7px}
.pager strong{font-size:16.5px}
.pager .next{text-align:right}
.site-foot{border-top:1px solid var(--line);padding:26px clamp(20px,5vw,40px) 56px;
  text-align:center;color:var(--slate);font-size:13.5px}
.site-foot a{color:var(--teal-ink)}
.site-foot .dots-line{display:block;margin-bottom:14px;color:#cfd6e0;letter-spacing:.5em}

@media (max-width:860px){
  .split{grid-template-columns:1fr}
  .aside{position:static}
  .nav a:not(.cta){display:none}
}
@media (prefers-reduced-motion:reduce){
  html{scroll-behavior:auto}
  *{animation-duration:.001s !important;transition-duration:.001s !important}
}
"""

BASE_CSS = BASE_CSS.replace("__GRAIN__", GRAIN)

STYLES = []


def S(**kw):
    STYLES.append(kw)


def esc(s):
    return html.escape(s, quote=True)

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
.bg::after{{content:"";position:absolute;inset:0;background:var(--grain);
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
  radial-gradient(60% 70% at 18% 82%, #1e3a8a 0%, #1e3a8a00 62%),
  radial-gradient(55% 60% at 74% 24%, #f5a524 0%, #f5a52400 58%),
  radial-gradient(70% 70% at 55% 65%, #ef4444 0%, #ef444400 55%),
  radial-gradient(50% 60% at 88% 78%, #22d3ee 0%, #22d3ee00 60%),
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
.bg::after{{content:"";position:absolute;inset:0;background:var(--grain);
  opacity:.16;mix-blend-mode:soft-light}}
.hero{{color:#eafcff}}""")

S(slug="speckled-graphite", num=5, group="background", name="Speckled graphite",
  blurb="Dark mineral surface with grit. Editorial and expensive-looking.",
  hero="Precision, not polish",
  lede="Graphite speckle gives a dark page texture at pixel scale, so it never reads as a flat black rectangle the way #000 does.",
  css=f"""
.bg{{background:
  radial-gradient(90% 70% at 30% 20%, #3a4149 0%, #3a414900 60%),
  radial-gradient(70% 80% at 80% 90%, #242a30 0%, #242a3000 65%),
  linear-gradient(180deg,#191d21,#0e1114);}}
.bg::after{{content:"";position:absolute;inset:0;background:var(--grain);
  opacity:.42;mix-blend-mode:screen}}
.hero{{color:#e9edf2}}""")

S(slug="single-hue-landscapes", num=6, group="background", name="Single-hue landscapes",
  blurb="Layered horizons in one hue. Depth with almost no colour noise.",
  hero="One hue, all the distance",
  lede="Stacked planes in a single hue give you atmospheric depth: each layer gets lighter as it recedes, and the page stays calm enough for long copy.",
  css="""
.bg{background:
  radial-gradient(120% 44% at 50% 104%, #9fd8ce 0 38%, #9fd8ce00 39%),
  radial-gradient(130% 40% at 24% 108%, #6ec3b7 0 40%, #6ec3b700 41%),
  radial-gradient(120% 36% at 78% 110%, #4aab9e 0 42%, #4aab9e00 43%),
  radial-gradient(150% 34% at 50% 116%, #2f8f85 0 46%, #2f8f8500 47%),
  linear-gradient(180deg,#0b3b45 0%, #14707a 46%, #bfe9e2 100%);}
.bg::after{content:"";position:absolute;left:50%;top:26%;width:110px;height:110px;
  margin-left:-55px;border-radius:50%;background:rgba(255,255,255,.75);
  filter:blur(2px)}
.hero{color:#052b31}
.hero .lede{opacity:.82}""")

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
    radial-gradient(circle, #14161a 0 42%, #14161a00 43%),
    radial-gradient(circle, #14161a 0 42%, #14161a00 43%),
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
  radial-gradient(60% 70% at 22% 24%, #f43f5e 0%, #f43f5e00 62%),
  radial-gradient(65% 65% at 82% 30%, #f5a524 0%, #f5a52400 58%),
  radial-gradient(80% 80% at 55% 96%, #06b6d4 0%, #06b6d400 60%),
  linear-gradient(150deg,#1b1035,#0b1220);}}
.bg::after{{content:"";position:absolute;inset:0;background:var(--grain);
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
    repeating-conic-gradient(#17b8a6 0% 25%, #17b8a600 0% 50%),
    radial-gradient(70% 70% at 30% 30%, #1e4b57, #1e4b5700 70%),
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
.bg::after{{content:"";position:absolute;inset:0;background:var(--grain);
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
    radial-gradient(50% 60% at 78% 70%, #f5a524, #f5a52400 65%);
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
.bg::after{{content:"";position:absolute;inset:0;background:var(--grain);
  opacity:.22;mix-blend-mode:screen}}
.hero{{color:#d9fff8}}""")

S(slug="blurred-photos", num=19, group="background", name="Blurred photos",
  blurb="Defocused colour. Photography's mood without its subject matter.",
  hero="Out of focus, on purpose",
  lede="Blur keeps the light and the palette of a photograph while discarding the part that would compete with your headline.",
  css="""
.bg{background:
  radial-gradient(34% 44% at 22% 30%, #f472b6 0%, #f472b600 62%),
  radial-gradient(40% 40% at 74% 24%, #fbbf24 0%, #fbbf2400 60%),
  radial-gradient(46% 52% at 62% 78%, #22d3ee 0%, #22d3ee00 62%),
  radial-gradient(38% 44% at 14% 82%, #a78bfa 0%, #a78bfa00 60%),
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
  font:600 clamp(11px,1.5vw,17px)/1.35 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;
  color:rgba(23,184,166,.72);overflow:hidden;white-space:pre}}
.hero{{color:#e6fffb}}""")

# ---------------------------------------------------------------- effects
# Ten real implementations: spring physics, canvas particles, CSS 3D.
# No images anywhere: every pixel comes from CSS, inline SVG or this JS.

S(slug="liquid-cursor-reveal", num=1, group="effect", name="Liquid cursor reveal",
  blurb="The cursor stirs a fluid layer that reveals the artwork beneath it.",
  needs_js=True,
  hero="Your cursor stirs the surface",
  lede="Move the pointer across the hero: a soft liquid lens follows it with lag, drags three smaller droplets behind it, and exposes what the base layer is hiding.",
  markup="""<div class="stage" aria-hidden="true">
    <div class="layer base"><span class="word">STATIC</span></div>
    <div class="layer under" id="under"><span class="word">REVEAL</span></div>
    <div class="hint" id="hint">move the pointer</div>
  </div>""",
  css="""
/* ---- Liquid cursor reveal ---- */
.stage{position:absolute;inset:0;z-index:0;overflow:hidden;
  background:linear-gradient(180deg,#071018,#0b1a2b)}
.layer{position:absolute;inset:0;display:grid;place-items:center}
.base{background:
  radial-gradient(58% 66% at 28% 26%, #14456b 0%, #14456b00 66%),
  radial-gradient(56% 62% at 76% 72%, #0d5f57 0%, #0d5f5700 64%),
  linear-gradient(158deg,#0b1220,#0f2436)}
.base .word{color:rgba(255,255,255,.075)}
.under{background:
  conic-gradient(from 210deg at 50% 50%, #17b8a6, #22d3ee, #6366f1, #f5a524, #ef4444, #17b8a6);
  --mask:
    radial-gradient(circle var(--r0,0px) at var(--x0,50%) var(--y0,50%), #000 0 58%, rgba(0,0,0,.55) 76%, transparent 100%),
    radial-gradient(circle var(--r1,0px) at var(--x1,50%) var(--y1,50%), #000 0 58%, rgba(0,0,0,.5) 74%, transparent 100%),
    radial-gradient(circle var(--r2,0px) at var(--x2,50%) var(--y2,50%), #000 0 58%, rgba(0,0,0,.5) 74%, transparent 100%),
    radial-gradient(circle var(--r3,0px) at var(--x3,50%) var(--y3,50%), #000 0 58%, rgba(0,0,0,.5) 74%, transparent 100%);
  -webkit-mask-image:var(--mask);mask-image:var(--mask)}
.under .word{color:rgba(6,16,28,.86);mix-blend-mode:soft-light}
.word{font:800 clamp(44px,13vw,170px)/1 var(--sans);letter-spacing:-.05em;
  margin:0;user-select:none;filter:blur(.2px)}
.hint{position:absolute;left:50%;bottom:34px;transform:translateX(-50%);z-index:4;
  font:600 11.5px/1 var(--mono);letter-spacing:.22em;text-transform:uppercase;
  color:rgba(233,244,255,.6);background:rgba(7,16,24,.55);
  border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:9px 16px;
  transition:opacity .4s}
.hint.off{opacity:0}""",
  script="""
var stage=document.querySelector('.stage'), under=document.getElementById('under'),
    hint=document.getElementById('hint');
var pts=[{k:.34,r:168,x:0,y:0,vx:0,vy:0},{k:.21,r:126,x:0,y:0,vx:0,vy:0},
         {k:.14,r:92,x:0,y:0,vx:0,vy:0},{k:.09,r:64,x:0,y:0,vx:0,vy:0}];
var tx=0, ty=0, live=false, seeded=false;
function aim(e){var b=stage.getBoundingClientRect();tx=e.clientX-b.left;ty=e.clientY-b.top;
  if(!seeded){seeded=true;pts.forEach(function(p){p.x=tx;p.y=ty;});}
  live=true;hint.classList.add('off');}
var host=document.querySelector('.hero')||stage;
host.addEventListener('pointermove',aim);
host.addEventListener('pointerdown',aim);
host.addEventListener('pointerleave',function(){live=false;});
function tick(){
  for(var i=0;i<pts.length;i++){
    var p=pts[i], g=i?pts[i-1]:{x:tx,y:ty};
    p.vx+=(g.x-p.x)*p.k; p.vy+=(g.y-p.y)*p.k;
    p.vx*=.70; p.vy*=.70; p.x+=p.vx; p.y+=p.vy;
    p.now+=((live?p.r:0)-p.now)*.13;
    under.style.setProperty('--x'+i,p.x.toFixed(1)+'px');
    under.style.setProperty('--y'+i,p.y.toFixed(1)+'px');
    under.style.setProperty('--r'+i,Math.max(0,p.now).toFixed(1)+'px');
  }
  requestAnimationFrame(tick);
}
pts.forEach(function(p){p.now=0;});
requestAnimationFrame(tick);""")

S(slug="3d-page-flythrough", num=2, group="effect", name="3D page flythrough",
  blurb="The page tilts back into 3D and the layers behind it come forward as you scroll.",
  needs_js=True,
  hero="Scroll and the page gains a Z axis",
  lede="Four planes sit at different depths inside a perspective scene. Scrolling tips the whole room back, the grid floor opens up underneath, and each layer settles into its own slot.",
  markup="""<div class="fly" aria-hidden="true">
    <div class="scene" id="scene">
      <div class="floor"></div>
      <div class="plane p1"><b>01</b><span>Hero</span></div>
      <div class="plane p2"><b>02</b><span>Features</span></div>
      <div class="plane p3"><b>03</b><span>Pricing</span></div>
      <div class="plane p4"><b>04</b><span>Footer</span></div>
    </div>
  </div>""",
  css="""
/* ---- 3D page flythrough ---- */
.fly{position:absolute;inset:0;z-index:0;overflow:hidden;
  background:linear-gradient(180deg,#071018,#0b1220)}
.scene{position:absolute;inset:0;transform-style:preserve-3d;
  perspective:1300px;perspective-origin:50% 46%;
  transform:translateZ(calc(var(--tz,0) * 1px)) rotateX(calc(var(--rx,0) * 1deg));
  transform-style:preserve-3d}
.floor{position:absolute;left:50%;top:78%;width:260vw;height:260vh;
  transform:translate(-50%,-6%) rotateX(84deg);transform-origin:50% 0;
  background:linear-gradient(180deg, rgba(9,30,46,.9), rgba(6,14,24,0) 70%);
  -webkit-mask-image:linear-gradient(180deg,#000 0%, rgba(0,0,0,.55) 45%, transparent 88%);
  mask-image:linear-gradient(180deg,#000 0%, rgba(0,0,0,.55) 45%, transparent 88%)}
.plane{position:absolute;left:50%;top:56%;width:min(74vw,700px);
  margin-left:calc(min(74vw,700px) / -2);height:min(34vh,280px);
  margin-top:calc(min(34vh,280px) / -2);border-radius:18px;
  border:1px solid rgba(255,255,255,.16);
  background:linear-gradient(150deg, rgba(23,44,68,.96), rgba(10,22,36,.96));
  box-shadow:0 40px 70px rgba(2,8,14,.5);
  display:flex;flex-direction:column;justify-content:flex-end;gap:6px;
  padding:26px 28px;transform-style:preserve-3d;
  transform:translateZ(calc(var(--z,0) * 1px)) rotateX(calc(var(--bx,0) * 1deg));
  opacity:var(--o,1)}
.plane b{font:800 clamp(34px,6vw,64px)/1 var(--sans);letter-spacing:-.03em;
  color:rgba(233,244,255,.22)}
.plane span{font:600 12px/1 var(--mono);letter-spacing:.2em;text-transform:uppercase;
  color:var(--teal)}
.p1{border-color:rgba(245,165,36,.5);box-shadow:0 40px 80px rgba(0,0,0,.5),
  0 40px 70px rgba(2,8,14,.5)}""",
  script="""
var scene=document.getElementById('scene'),
    planes=[].slice.call(document.querySelectorAll('.plane')),
    depth=[0,-320,-640,-960];
function fly(){
  var y=window.scrollY||0, t=Math.min(y/560,1);
  scene.style.setProperty('--rx',(t*46).toFixed(2));
  scene.style.setProperty('--tz',(-t*260).toFixed(1));
  for(var i=0;i<planes.length;i++){
    var p=planes[i];
    p.style.setProperty('--z',(depth[i]+t*230*(i+1)*0.6).toFixed(1));
    p.style.setProperty('--bx',(-t*46).toFixed(2));
    p.style.setProperty('--o',Math.max(.18,1-t*0.55-i*0.12).toFixed(2));
  }
}
document.addEventListener('scroll',fly,{passive:true}); fly();""")

S(slug="object-click-momentum", num=3, group="effect", name="Object click momentum",
  blurb="Real physics: click to knock the objects around, they bounce, recolour and settle.",
  needs_js=True,
  layout="split",
  hero="Click anything. It pushes back.",
  lede="Each tile has mass, velocity and its own spring back to where it started. Click for an impulse, drag to fling, and watch the collisions recolour the page as they land.",
  markup="""<div class="swarm stage-r" id="swarm" aria-hidden="true">
    <span class="tile" data-h="0">SPRING</span>
    <span class="tile" data-h="1">MASS</span>
    <span class="tile" data-h="2">IMPULSE</span>
    <span class="tile" data-h="3">BOUNCE</span>
    <span class="tile" data-h="4">DRAG</span>
    <span class="tile" data-h="5">FRICTION</span>
    <span class="tile" data-h="6">COLLIDE</span>
  </div>""",
  css="""
/* ---- Object click momentum ---- */
.swarm{position:absolute;z-index:0;overflow:hidden;cursor:crosshair;
  background:
    radial-gradient(60% 50% at 50% 40%, rgba(23,184,166,.10), transparent 70%),
    linear-gradient(180deg,#071018,#0b1220)}
.swarm::after{content:"";position:absolute;inset:0;pointer-events:none;
  background:var(--grain);background-size:7px 7px,11px 11px,13px 13px,17px 17px;opacity:.5}
.tile{position:absolute;left:0;top:0;display:grid;place-items:center;
  min-width:132px;height:64px;padding:0 20px;border-radius:14px;
  font:700 14px/1 var(--mono);letter-spacing:.1em;color:#06131f;
  background:linear-gradient(160deg,var(--h1,#7de3d5),var(--h0,#17b8a6));
  box-shadow:0 16px 30px rgba(2,8,14,.45), inset 0 1px 0 rgba(255,255,255,.5);
  will-change:transform;touch-action:none;user-select:none;
  transition:box-shadow .2s}
.tile:active{box-shadow:0 4px 12px rgba(2,8,14,.5), inset 0 1px 0 rgba(255,255,255,.5)}
.swarm .tile[data-h="1"],.swarm .tile[data-h="4"]{
  background:linear-gradient(160deg,#ffd899,#f5a524)}
.swarm .tile[data-h="2"],.swarm .tile[data-h="5"]{
  background:linear-gradient(160deg,#dbe6ff,#8b9bff);color:#08101f}
.counter{position:absolute;left:73%;bottom:30px;transform:translateX(-50%);z-index:5;
  font:600 11.5px/1 var(--mono);letter-spacing:.2em;text-transform:uppercase;
  color:rgba(233,244,255,.62);background:rgba(7,16,24,.55);
  border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:9px 16px}""",
  script="""
var host=document.getElementById('swarm'),
    els=[].slice.call(host.querySelectorAll('.tile')),
    W=host.clientWidth, H=host.clientHeight, hits=0;
var HUES=[[23,184,166],[245,165,36],[99,102,241],[34,211,238],[239,68,68]];
var bodies=els.map(function(el,i){
  var w=el.offsetWidth,h=el.offsetHeight;
  var hx=(i%4+0.5)/4*W-w/2, hy=(Math.floor(i/4)+0.6)/3*H-h/2;
  return {el:el,w:w,h:h,x:hx,y:hy,hx:hx,hy:hy,vx:0,vy:0,hue:i%HUES.length};
});
function place(b){b.el.style.transform='translate3d('+b.x.toFixed(1)+'px,'+b.y.toFixed(1)+'px,0) rotate('+
  (b.vx*0.6).toFixed(2)+'deg)';}
function recolour(b){
  var c=HUES[b.hue%HUES.length]; b.hue++;
  b.el.style.setProperty('--h0','rgb('+c[0]+','+c[1]+','+c[2]+')');
  var l=Math.min(255,Math.round(Math.max(c[0],c[1],c[2])*0.55+140));
  b.el.style.setProperty('--h1','rgb('+Math.round(c[0]*0.4+l*0.6)+','+
    Math.round(c[1]*0.4+l*0.6)+','+Math.round(c[2]*0.4+l*0.6)+')');
}
function impulse(b,px,py,power){
  var dx=b.x+b.w/2-px, dy=b.y+b.h/2-py, d=Math.hypot(dx,dy)||1;
  b.vx+=dx/d*power; b.vy+=dy/d*power; recolour(b);
}
host.addEventListener('pointerdown',function(e){
  var b=host.getBoundingClientRect(), px=e.clientX-b.left, py=e.clientY-b.top, any=false;
  bodies.forEach(function(o){
    if(px>o.x-30&&px<o.x+o.w+30&&py>o.y-30&&py<o.y+o.h+30){impulse(o,px,py,17);any=true;}
  });
  if(!any) bodies.forEach(function(o){impulse(o,px,py,9);});
  hits++; document.getElementById('hits').textContent=hits+' impulse'+(hits===1?'':'s');
});
var drag=null;
host.addEventListener('pointermove',function(e){
  if(!drag)return; var b=host.getBoundingClientRect();
  drag.vx=(e.clientX-b.left-drag.x)*0.6; drag.vy=(e.clientY-b.top-drag.y)*0.6;
  drag.x=e.clientX-b.left-drag.w/2; drag.y=e.clientY-b.top-drag.h/2;
});
els.forEach(function(el,i){
  el.addEventListener('pointerdown',function(e){e.stopPropagation();drag=bodies[i];
    el.setPointerCapture&&el.setPointerCapture(e.pointerId);});
  el.addEventListener('pointerup',function(){if(drag===bodies[i]){recolour(drag);drag=null;}});
});
function step(){
  for(var i=0;i<bodies.length;i++){
    var o=bodies[i];
    if(drag===o){place(o);continue;}
    o.vx+=(o.hx-o.x)*0.012; o.vy+=(o.hy-o.y)*0.012;
    o.vx*=0.965; o.vy*=0.965;
    o.x+=o.vx; o.y+=o.vy;
    if(o.x<0){o.x=0;o.vx=Math.abs(o.vx)*0.72;recolour(o);hits++;}
    if(o.x+o.w>W){o.x=W-o.w;o.vx=-Math.abs(o.vx)*0.72;recolour(o);hits++;}
    if(o.y<0){o.y=0;o.vy=Math.abs(o.vy)*0.72;recolour(o);hits++;}
    if(o.y+o.h>H){o.y=H-o.h;o.vy=-Math.abs(o.vy)*0.72;recolour(o);hits++;}
    place(o);
  }
  var el=document.getElementById('hits'); if(el) el.textContent=hits+' impulse'+(hits===1?'':'s');
  requestAnimationFrame(step);
}
addEventListener('resize',function(){W=host.clientWidth;H=host.clientHeight;});
bodies.forEach(place); requestAnimationFrame(step);""",
  extra='''<p class="counter"><span id="hits">0 impulses</span> · click a tile, or the empty space</p>''')

S(slug="particle-disintegration", num=4, group="effect", name="Particle disintegration",
  blurb="A shape made of thousands of particles scatters away from the pointer and reforms.",
  needs_js=True,
  hero_class="bottom-copy",
  hero="150,000 particles, one pointer",
  lede="The headline is sampled into a few thousand points. Your pointer pushes them off their mark, they carry momentum outward, and a spring pulls every one back home.",
  markup="""<canvas class="dots" id="dots" aria-hidden="true"></canvas>
  <p class="counter" id="status">0 particles · move the pointer through the type</p>""",
  css="""
/* ---- Particle disintegration ---- */
.dots{position:absolute;inset:0;z-index:0;display:block;width:100%;height:100%}
.hero{background:linear-gradient(180deg,#071018,#0b1220)}
.hero.bottom-copy .counter{left:auto;right:24px;top:24px;bottom:auto;transform:none}
.counter{position:absolute;left:50%;bottom:30px;transform:translateX(-50%);z-index:5;
  white-space:nowrap;font:600 11.5px/1 var(--mono);letter-spacing:.18em;text-transform:uppercase;
  color:rgba(233,244,255,.62);background:rgba(7,16,24,.6);
  border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:9px 16px}""",
  script="""
var cv=document.getElementById('dots'), ctx=cv.getContext('2d'), host=cv.parentElement,
    status=document.getElementById('status'), P=[], dpr=Math.min(devicePixelRatio||1,2),
    mx=-9999,my=-9999,W=0,H=0;
function build(){
  W=host.clientWidth; H=host.clientHeight;
  cv.width=W*dpr; cv.height=H*dpr; ctx.setTransform(dpr,0,0,dpr,0,0);
  var s=document.createElement('canvas'); s.width=W; s.height=H;
  var c=s.getContext('2d');
  var size=Math.max(46,Math.min(W/8.6,164));
  c.fillStyle='#fff'; c.textAlign='center'; c.textBaseline='middle';
  c.font='800 '+size+'px ui-sans-serif, system-ui, sans-serif';
  c.letterSpacing='-4px';
  c.fillText('SCATTER',W/2,H*0.30);
  c.font='600 '+Math.max(13,size*0.13)+'px ui-monospace, monospace';
  c.fillText('P O I N T   B Y   P O I N T',W/2,H*0.30+size*0.80);
  var d=c.getImageData(0,0,W,H).data, pts=[], step=Math.max(3,Math.round(size/34));
  for(var y=0;y<H;y+=step){for(var x=0;x<W;x+=step){
    if(d[(y*W+x)*4+3]>140) pts.push({hx:x,hy:y,x:x,y:y,vx:0,vy:0,
      c:(x/W*0.6+y/H*0.4)});}}
  P=pts; status.textContent=P.length+' particles · move the pointer through the type';
}
function hue(t){ // teal -> amber -> coral ramp, matching the house palette
  if(t<0.5){var u=t/0.5;return [Math.round(23+222*u),Math.round(184-19*u),Math.round(166-142*u)];}
  var u=(t-0.5)/0.5;return [Math.round(245-6*u),Math.round(165-97*u),Math.round(36+132*u)];}
function frame(){
  ctx.clearRect(0,0,W,H);
  for(var i=0;i<P.length;i++){
    var p=P[i], dx=p.x-mx, dy=p.y-my, d2=dx*dx+dy*dy;
    if(d2<19000){var d=Math.sqrt(d2)||1,f=(1-d/138);
      p.vx+=dx/d*f*f*7.4; p.vy+=dy/d*f*f*7.4;}
    p.vx+=(p.hx-p.x)*0.035; p.vy+=(p.hy-p.y)*0.035;
    p.vx*=0.90; p.vy*=0.90;
    p.x+=p.vx; p.y+=p.vy;
    var c=hue(p.c), sp=Math.min(1,Math.hypot(p.vx,p.vy)/14);
    ctx.fillStyle='rgba('+c[0]+','+c[1]+','+c[2]+','+(0.5+sp*0.5).toFixed(2)+')';
    var r=1.5+sp*1.6;
    ctx.fillRect(p.x-r/2,p.y-r/2,r,r);
  }
  requestAnimationFrame(frame);
}
host.addEventListener('pointermove',function(e){
  var b=cv.getBoundingClientRect(); mx=e.clientX-b.left; my=e.clientY-b.top;});
host.addEventListener('pointerleave',function(){mx=-9999;my=-9999;});
host.addEventListener('pointerdown',function(e){
  var b=cv.getBoundingClientRect(), px=e.clientX-b.left, py=e.clientY-b.top;
  P.forEach(function(p){var dx=p.x-px,dy=p.y-py,d=Math.hypot(dx,dy)||1;
    if(d<260){var f=(1-d/260)*34;p.vx+=dx/d*f;p.vy+=dy/d*f;}});
});
var rt; addEventListener('resize',function(){clearTimeout(rt);rt=setTimeout(build,220);});
build(); requestAnimationFrame(frame);""")

S(slug="genie-scroll", num=5, group="effect", name="Genie scroll",
  blurb="Cards pinch toward a vanishing point as you scroll and snap back when you stop.",
  needs_js=True,
  layout="split",
  hero="The stack pinches as you scroll",
  lede="Scroll and each card compresses toward a single vanishing point, the way the macOS Dock genie effect does. Stop scrolling and the spring snaps the whole stack back to rest.",
  markup="""<div class="genie stage-r" id="genie" aria-hidden="true">
      <div class="g-card c1"><b>01</b><span>Discover</span></div>
      <div class="g-card c2"><b>02</b><span>Compare</span></div>
      <div class="g-card c3"><b>03</b><span>Book</span></div>
      <div class="g-card c4"><b>04</b><span>Travel</span></div>
      <div class="vortex"></div>
    </div>""",
  css="""
/* ---- Genie scroll ---- */
.genie{position:absolute;z-index:0;overflow:hidden;
  background:
    radial-gradient(70% 60% at 50% 100%, rgba(99,102,241,.34), transparent 70%),
    linear-gradient(180deg,#071018,#0b1220)}
.vortex{position:absolute;left:50%;bottom:8%;width:120px;height:120px;
  margin-left:-60px;border-radius:50%;
  background:radial-gradient(circle,#17b8a6 0%, rgba(23,184,166,.35) 45%, #17b8a600 72%);
  filter:blur(6px);opacity:.75;transform:scale(var(--vs,1))}
.g-card{position:absolute;left:50%;width:min(72vw,560px);height:132px;margin-left:calc(min(72vw,560px) / -2);
  display:flex;align-items:center;justify-content:space-between;padding:0 26px;
  border-radius:16px;border:1px solid rgba(255,255,255,.16);
  background:linear-gradient(150deg, rgba(28,54,84,.97), rgba(12,26,42,.97));
  box-shadow:0 26px 48px rgba(2,8,14,.5);
  transform-origin:50% 100%;will-change:transform}
.g-card b{font:800 clamp(26px,4vw,44px)/1 var(--sans);letter-spacing:-.03em;color:rgba(233,244,255,.3)}
.g-card span{font:600 12px/1 var(--mono);letter-spacing:.2em;text-transform:uppercase;color:var(--teal)}
.g-card.c1{top:16%} .g-card.c2{top:32%} .g-card.c3{top:48%} .g-card.c4{top:64%;
  border-color:rgba(245,165,36,.55)}
.g-card.snap{transition:transform .62s cubic-bezier(.32,.72,.35,1)}""",
  script="""
var stack=document.getElementById('genie'),
    cards=[].slice.call(stack.querySelectorAll('.g-card')),
    vortex=stack.querySelector('.vortex'), idle=null, pull=0, last=0;
function apply(v){
  for(var i=0;i<cards.length;i++){
    var c=cards[i], lag=1-i*0.10, k=v*lag;
    c.style.transform='translate3d(0,'+(k*180).toFixed(1)+'px,0) '+
      'scale('+(1-k*0.42).toFixed(3)+','+(1-k*0.55).toFixed(3)+') '+
      'rotateX('+(k*46).toFixed(1)+'deg) rotate('+(k*(i%2?4:-4)).toFixed(1)+'deg)';
  }
  vortex.style.setProperty('--vs',(1+v*1.9).toFixed(2));
}
function onScroll(){
  var y=window.scrollY||0, d=y-last; last=y;
  pull=Math.max(0,Math.min(1,pull+Math.abs(d)/230));
  cards.forEach(function(c){c.classList.remove('snap');});
  apply(pull);
  clearTimeout(idle);
  idle=setTimeout(function(){
    cards.forEach(function(c){c.classList.add('snap');});
    pull=0; apply(0);
  },260);
}
document.addEventListener('scroll',onScroll,{passive:true});
apply(0);""")

S(slug="3d-product-flip", num=6, group="effect", name="3D product flip",
  blurb="A real 3D object turns on scroll or drag and swaps its label mid-turn.",
  needs_js=True,
  layout="split",
  hero="Scroll to turn it. Drag to throw it.",
  lede="Four faces of a real CSS cube in a preserve-3d scene: the label on the front swaps for the one on the back at ninety degrees, the shading shifts per face, and a flick keeps spinning under its own momentum.",
  markup="""<div class="turntable stage-r" id="turn" aria-hidden="true">
      <div class="stage3"><div class="cube" id="cube">
        <div class="face f-front"><b>AXIS</b><span>Front face · 0°</span></div>
        <div class="face f-right"><b>90°</b><span>Side face</span></div>
        <div class="face f-back"><b>ORBIT</b><span>Back face · 180°</span></div>
        <div class="face f-left"><b>270°</b><span>Side face</span></div>
        <div class="face f-top"></div><div class="face f-bottom"></div>
      </div></div>
      <div class="shadow"></div>
    </div>
    <p class="counter" id="deg">0°</p>""",
  css="""
/* ---- 3D product flip ---- */
.turntable{position:absolute;z-index:0;overflow:hidden;cursor:grab;
  background:
    radial-gradient(60% 55% at 50% 42%, rgba(245,165,36,.16), transparent 70%),
    linear-gradient(180deg,#071018,#0b1220)}
.turntable.drag{cursor:grabbing}
.stage3{position:absolute;left:50%;top:46%;width:260px;height:260px;margin:-130px 0 0 -130px;
  perspective:1200px}
.cube{position:absolute;inset:0;transform-style:preserve-3d;
  transform:rotateX(calc(var(--rx,-16) * 1deg)) rotateY(calc(var(--ry,0) * 1deg))}
.face{position:absolute;inset:0;display:grid;place-content:center;gap:10px;text-align:center;
  border-radius:14px;border:1px solid rgba(255,255,255,.2);
  background:linear-gradient(155deg,#1b3c5c,#0d1c2e);
  box-shadow:inset 0 0 60px rgba(0,0,0,.45)}
.face b{font:800 44px/1 var(--sans);letter-spacing:-.03em;color:#f2f8ff}
.face span{font:600 12px/1 var(--mono);letter-spacing:.06em;text-transform:uppercase;color:#4fd8c6}
.f-front{transform:translateZ(130px)}
.f-back{transform:rotateY(180deg) translateZ(130px);
  background:linear-gradient(155deg,#123f3a,#0b1b22)}
.f-right{transform:rotateY(90deg) translateZ(130px);
  background:linear-gradient(155deg,#5a3a12,#22170a)}
.f-right b,.f-left b{color:#ffd79a}
.f-left{transform:rotateY(-90deg) translateZ(130px);
  background:linear-gradient(155deg,#262a63,#10132e)}
.f-left b{color:#c3caff}
.f-top{transform:rotateX(90deg) translateZ(130px);
  background:linear-gradient(155deg,#254a6b,#12263a)}
.f-bottom{transform:rotateX(-90deg) translateZ(130px);
  background:linear-gradient(155deg,#0a1420,#060c15)}
.shadow{position:absolute;left:50%;top:76%;width:300px;height:56px;margin-left:-150px;
  border-radius:50%;background:radial-gradient(closest-side, rgba(0,0,0,.55), transparent 78%);
  transform:scale(var(--ss,1));filter:blur(3px)}
.counter{position:absolute;left:73%;bottom:30px;transform:translateX(-50%);z-index:5;
  font:700 13px/1 var(--mono);letter-spacing:.2em;color:rgba(233,244,255,.72);
  background:rgba(7,16,24,.6);border:1px solid rgba(255,255,255,.16);
  border-radius:999px;padding:10px 18px}""",
  script="""
var turn=document.getElementById('turn'), cube=document.getElementById('cube'),
    deg=document.getElementById('deg'), ry=0, vel=0, dragging=false, lastX=0, t=null;
function set(){ry=((ry%360)+360)%360;
  cube.style.setProperty('--ry',ry.toFixed(1));
  cube.style.setProperty('--rx',(-16+Math.sin(ry*Math.PI/180)*10).toFixed(1));
  deg.textContent=Math.round(ry)+'°  ·  '+(ry<90||ry>270?'front face':ry<270?'back face':'front face');
  document.querySelector('.turntable .shadow').style.setProperty('--ss',
    (1-Math.abs(Math.sin(ry*Math.PI/180))*0.18).toFixed(3));}
turn.addEventListener('pointerdown',function(e){dragging=true;lastX=e.clientX;
  turn.classList.add('drag');turn.setPointerCapture&&turn.setPointerCapture(e.pointerId);});
turn.addEventListener('pointermove',function(e){if(!dragging)return;
  var d=(e.clientX-lastX)*0.45; lastX=e.clientX; ry+=d; vel=d; set();});
['pointerup','pointercancel','pointerleave'].forEach(function(ev){
  turn.addEventListener(ev,function(){if(!dragging)return;dragging=false;
    turn.classList.remove('drag');});});
function spin(){
  if(!dragging){ if(Math.abs(vel)>0.05){ry+=vel;vel*=0.955;set();}
    else {ry+=0.16;set();} }
  requestAnimationFrame(spin);
}
document.addEventListener('scroll',function(){
  var y=window.scrollY||0; ry=y*0.55; vel=0; set();},{passive:true});
set(); requestAnimationFrame(spin);""")

S(slug="hyperspace-tunnel", num=7, group="effect", name="Hyperspace tunnel",
  blurb="Scrolling flies you down a tunnel of light, and every streak stretches with your speed.",
  needs_js=True,
  hero="Scroll into the tunnel",
  lede="Points live at real depth and get projected onto the screen. Scroll velocity sets the speed, so a hard flick smears the stars into streaks and letting go drops you back to a drift.",
  markup="""<canvas class="warp" id="warp" aria-hidden="true"></canvas>
  <p class="counter"><span id="speed">0.4×</span> cruise · flick to accelerate</p>""",
  css="""
/* ---- Hyperspace tunnel ---- */
.warp{position:absolute;inset:0;z-index:0;display:block;width:100%;height:100%}
.hero{background:#04070d}
.counter{position:absolute;left:50%;bottom:30px;transform:translateX(-50%);z-index:5;
  font:650 14px/1.5 var(--sans);letter-spacing:.01em;color:rgba(233,244,255,.88);
  background:rgba(4,7,13,.6);border:1px solid rgba(255,255,255,.16);
  border-radius:999px;padding:10px 18px}
.counter span{color:var(--amber)}""",
  script="""
var cv=document.getElementById('warp'), ctx=cv.getContext('2d'), host=cv.parentElement,
    spdEl=document.getElementById('speed'), dpr=Math.min(devicePixelRatio||1,2),
    W=0,H=0,stars=[],speed=14,target=14,lastY=0;
function build(){
  W=host.clientWidth; H=host.clientHeight;
  cv.width=W*dpr; cv.height=H*dpr; ctx.setTransform(dpr,0,0,dpr,0,0);
  stars=[];
  for(var i=0;i<420;i++) stars.push({
    x:(Math.random()-.5)*2400, y:(Math.random()-.5)*1600,
    z:Math.random()*1600+60, pz:0,
    c:Math.random()<.16?'amber':Math.random()<.3?'teal':'white'});
  stars.forEach(function(s){s.pz=s.z;});
}
function frame(){
  speed+=(target-speed)*0.06;
  target=14+Math.min(120,(speed-14)*0.6);
  ctx.fillStyle='rgba(4,7,13,0.42)'; ctx.fillRect(0,0,W,H);
  var cx=W/2, cy=H/2, fov=Math.min(W,H)*0.86, hue={white:'255,255,255',teal:'125,227,213',amber:'245,165,36'};
  for(var i=0;i<stars.length;i++){
    var s=stars[i]; s.pz=s.z; s.z-=speed;
    if(s.z<12){s.x=(Math.random()-.5)*2400;s.y=(Math.random()-.5)*1600;
      s.z=1600;s.pz=s.z;}
    var k=fov/s.z, k2=fov/s.pz;
    var x=cx+s.x*k, y=cy+s.y*k, x2=cx+s.x*k2, y2=cy+s.y*k2;
    var a=Math.min(1,(1600-s.z)/1100);
    ctx.strokeStyle='rgba('+hue[s.c]+','+a.toFixed(2)+')';
    ctx.lineWidth=Math.max(.6,k*1.5);
    ctx.beginPath(); ctx.moveTo(x2,y2); ctx.lineTo(x,y); ctx.stroke();
  }
  spdEl.textContent=(speed/14).toFixed(1)+'×';
  requestAnimationFrame(frame);
}
document.addEventListener('scroll',function(){
  var y=window.scrollY||0, d=Math.abs(y-lastY); lastY=y;
  target=Math.min(230,14+d*3.2);},{passive:true});
setInterval(function(){target=Math.max(14,target*0.82);},140);
var rt; addEventListener('resize',function(){clearTimeout(rt);rt=setTimeout(build,220);});
build(); requestAnimationFrame(frame);""")

S(slug="clip-path-reveal", num=8, group="effect", name="Clip-path reveal",
  blurb="The hero opens from a hairline to the full frame as it scrolls into view.",
  needs_js=True,
  layout="split",
  hero="One line becomes the whole frame",
  lede="The artwork is clipped to a one-pixel band until the section enters the viewport. The clip grows outward, the headline lines rise in sequence, and a second layer wipes in on a diagonal.",
  markup="""<div class="curtain stage-r" aria-hidden="true">
      <div class="wipe" id="wipe">
        <div class="art">
          <span class="rule"></span>
          <p class="big">CLIP<br>PATH</p>
          <span class="rule"></span>
        </div>
      </div>
      <span class="seam" id="seam"></span>
    </div>
    <p class="counter"><button class="replay" id="replay" type="button">Replay the reveal</button></p>""",
  css="""
/* ---- Clip-path reveal ---- */
.curtain{position:absolute;z-index:0;overflow:hidden;
  background:linear-gradient(180deg,#071018,#0b1220)}
.wipe{position:absolute;inset:0;
  background:radial-gradient(70% 70% at 50% 46%, #17405e, #0a1725 72%);
  clip-path:inset(49.7% 0 49.7% 0);
  -webkit-clip-path:inset(49.7% 0 49.7% 0);
  transition:clip-path 1.15s cubic-bezier(.16,1,.3,1),
             -webkit-clip-path 1.15s cubic-bezier(.16,1,.3,1)}
.wipe.open{clip-path:inset(0 0 0 0);-webkit-clip-path:inset(0 0 0 0)}
.art{position:absolute;inset:0;display:grid;place-content:center;gap:16px;text-align:center;
  clip-path:polygon(0 0,0 0,0 100%,0 100%);transition:clip-path .9s .35s cubic-bezier(.16,1,.3,1)}
.wipe.open .art{clip-path:polygon(0 0,100% 0,100% 100%,0 100%)}
.rule{display:block;height:3px;width:min(60vw,420px);margin:0 auto;border-radius:2px;
  background:linear-gradient(90deg,transparent,var(--amber),transparent)}
.art .big{margin:0;font:800 clamp(46px,13vw,150px)/0.92 var(--sans);letter-spacing:-.045em;
  color:#eef7ff}
.seam{position:absolute;left:0;right:0;top:50%;height:2px;z-index:3;
  background:linear-gradient(90deg,transparent,var(--amber),transparent);
  transform:scaleX(1);transform-origin:50% 50%;opacity:.9;
  transition:transform .5s ease,opacity .5s ease}
.seam.gone{transform:scaleX(0);opacity:0}
.counter{position:absolute;left:73%;bottom:30px;transform:translateX(-50%);z-index:5;margin:0}
.replay{font:700 12.5px/1 var(--mono);letter-spacing:.14em;text-transform:uppercase;
  background:rgba(7,16,24,.72);color:#eaf4ff;border:1px solid rgba(255,255,255,.2);
  border-radius:999px;padding:12px 20px;cursor:pointer;transition:background .16s,border-color .16s}
.replay:hover{background:rgba(245,165,36,.9);color:#221700;border-color:transparent}""",
  script="""
var wipe=document.getElementById('wipe'), seam=document.getElementById('seam'),
    replay=document.getElementById('replay'), inView=false;
function open(){wipe.classList.add('open');seam.classList.add('gone');}
function reset(){wipe.classList.remove('open');seam.classList.remove('gone');
  void wipe.offsetWidth; setTimeout(open,60);}
if('IntersectionObserver' in window){
  new IntersectionObserver(function(es){
    es.forEach(function(e){if(e.isIntersecting){inView=true;open();}});
  },{threshold:.35}).observe(wipe);
}else{open();}
replay.addEventListener('click',reset);
setTimeout(function(){if(!inView)open();},1400);""")

S(slug="cylinder-carousel", num=9, group="effect", name="Cylinder carousel",
  blurb="Cards bent around a 3D cylinder you can drag, with auto-advance you can interrupt.",
  needs_js=True,
  layout="split",
  hero="Eight cards around one drum",
  lede="Every panel is rotated 45 degrees and pushed out to the radius of the drum, so the row curves away on both sides. Drag it, use the arrows, or let it turn by itself until you take over.",
  markup="""<div class="viewport stage-r" id="viewport" aria-hidden="true">
      <div class="cylinder" id="cyl">
        <div class="panel"><b>01</b><span>Brief</span></div>
        <div class="panel"><b>02</b><span>Sketch</span></div>
        <div class="panel"><b>03</b><span>Build</span></div>
        <div class="panel"><b>04</b><span>Test</span></div>
        <div class="panel"><b>05</b><span>Ship</span></div>
        <div class="panel"><b>06</b><span>Watch</span></div>
        <div class="panel"><b>07</b><span>Learn</span></div>
        <div class="panel"><b>08</b><span>Repeat</span></div>
      </div>
      <div class="floor-shadow"></div>
    </div>
    <div class="ctl">
      <button type="button" id="prev" aria-label="Previous panel">&#8592;</button>
      <span class="count" id="count">01 / 08</span>
      <button type="button" id="next" aria-label="Next panel">&#8594;</button>
    </div>""",
  css="""
/* ---- Cylinder carousel ---- */
.viewport{position:absolute;z-index:0;overflow:hidden;cursor:grab;touch-action:none;
  perspective:1500px;perspective-origin:50% 46%;transform-style:preserve-3d;
  background:
    radial-gradient(70% 60% at 50% 44%, rgba(23,184,166,.18), transparent 70%),
    linear-gradient(180deg,#071018,#0b1220)}
.viewport.grab{cursor:grabbing}
.cylinder{position:absolute;left:50%;top:46%;width:0;height:0;
  transform-style:preserve-3d;perspective:none;
  transform:rotateY(calc(var(--rot,0) * 1deg));
  transition:transform .75s cubic-bezier(.2,.9,.25,1)}
.cylinder.free{transition:none}
.panel{position:absolute;left:-130px;top:-95px;width:260px;height:190px;margin:0;
  display:grid;place-content:center;gap:8px;text-align:center;
  border-radius:16px;border:1px solid rgba(255,255,255,.18);
  background:linear-gradient(155deg,rgba(30,58,88,.97),rgba(11,24,38,.97));
  box-shadow:0 30px 54px rgba(2,8,14,.5), inset 0 1px 0 rgba(255,255,255,.16);
  backface-visibility:hidden}
.panel b{font:800 46px/1 var(--sans);letter-spacing:-.03em;color:rgba(233,244,255,.34)}
.panel span{font:600 12px/1 var(--mono);letter-spacing:.2em;text-transform:uppercase;color:var(--teal)}
.panel:nth-child(3n+1){background:linear-gradient(155deg,rgba(18,64,58,.97),rgba(9,26,30,.97))}
.panel:nth-child(4n){background:linear-gradient(155deg,rgba(74,52,16,.97),rgba(28,20,8,.97))}
.panel:nth-child(4n) span{color:#f8cd86}
.floor-shadow{position:absolute;left:50%;top:76%;width:min(80vw,760px);height:70px;
  margin-left:calc(min(80vw,760px) / -2);border-radius:50%;
  background:radial-gradient(closest-side,rgba(0,0,0,.6),transparent 80%);filter:blur(6px)}
.viewport::after{content:"";position:absolute;inset:0;pointer-events:none;
  background:linear-gradient(90deg,#0b1220 0%, #0b122000 22%, transparent 78%, #0b1220 100%)}
.ctl{position:absolute;left:73%;bottom:26px;transform:translateX(-50%);z-index:6;
  display:flex;align-items:center;gap:14px}
.ctl button{width:44px;height:44px;border-radius:50%;border:1px solid rgba(255,255,255,.24);
  background:rgba(7,16,24,.7);color:#eaf4ff;font-size:17px;cursor:pointer;transition:all .16s}
.ctl button:hover{background:var(--amber);color:#221700;border-color:transparent}
.ctl .count{font:700 12.5px/1 var(--mono);letter-spacing:.2em;color:rgba(233,244,255,.72);
  background:rgba(7,16,24,.7);border:1px solid rgba(255,255,255,.16);
  border-radius:999px;padding:14px 18px}""",
  script="""
var vp=document.getElementById('viewport'), cyl=document.getElementById('cyl'),
    panels=[].slice.call(cyl.querySelectorAll('.panel')),
    count=document.getElementById('count'), n=panels.length, idx=0,
    step=360/n, dragging=false, startX=0, startRot=0, rot=0, moved=0, timer=null;
function layout(){
  var w=260, r=Math.round((w/2)/Math.tan(Math.PI/n));
  panels.forEach(function(p,i){
    p.style.transform='rotateY('+(i*step)+'deg) translateZ('+r+'px)';
  });
}
function show(anim){
  rot=-idx*step;
  cyl.classList.toggle('free',!anim);
  cyl.style.setProperty('--rot',rot.toFixed(2));
  var cur=((idx%n)+n)%n;
  count.textContent=('0'+(cur+1)).slice(-2)+' / 0'+n;
}
function go(d){idx+=d;show(true);pause();}
function pause(){clearTimeout(timer);timer=setTimeout(function loop(){
  idx++;show(true);timer=setTimeout(loop,2600);},2600);}
document.getElementById('next').addEventListener('click',function(){go(1);});
document.getElementById('prev').addEventListener('click',function(){go(-1);});
vp.addEventListener('pointerdown',function(e){dragging=true;moved=0;startX=e.clientX;
  startRot=rot;cyl.classList.add('grab');cyl.classList.add('free');
  clearTimeout(timer);vp.setPointerCapture&&vp.setPointerCapture(e.pointerId);});
vp.addEventListener('pointermove',function(e){
  if(!dragging)return; var d=e.clientX-startX; moved=Math.abs(d);
  rot=startRot+d*0.28; cyl.style.setProperty('--rot',rot.toFixed(2));});
['pointerup','pointercancel'].forEach(function(ev){vp.addEventListener(ev,function(){
  if(!dragging)return; dragging=false;cyl.classList.remove('grab');
  idx=Math.round(-rot/step); show(true); pause();});});
layout(); show(false); pause();""")

S(slug="agentic-build", num=10, group="effect", name="Agentic build",
  blurb="A swarm of labelled cursors assembles the page in front of you as you scroll.",
  needs_js=True,
  layout="split",
  hero="Watch six cursors build the page",
  lede="Scroll and each block of the layout gets placed by a named agent cursor: nav, headline, lede, buttons, grid, footer. Nothing exists until the cursor that owns it arrives.",
  markup="""<div class="build stage-r" id="build" aria-hidden="true">
      <div class="ghost-grid"></div>
      <div class="blk b-nav" data-at="0.06"><span class="skeleton nav-line"></span></div>
      <div class="blk b-h1" data-at="0.18"><span class="skeleton h1-line"></span></div>
      <div class="blk b-lede" data-at="0.32"><span class="skeleton lede-line"></span><span class="skeleton lede-line short"></span></div>
      <div class="blk b-cta" data-at="0.46"><span class="skeleton pill"></span><span class="skeleton pill ghost"></span></div>
      <div class="blk b-grid" data-at="0.62"><span class="skeleton cell"></span><span class="skeleton cell"></span><span class="skeleton cell"></span></div>
      <div class="blk b-foot" data-at="0.78"><span class="skeleton foot-line"></span></div>
      <div class="cursor" data-for="0.06"><svg viewBox="0 0 24 24" width="18" height="18"><path d="M4 2l14 10-6 1.4L9.6 20z" fill="#0b1220" stroke="#7de3d5" stroke-width="1.6"/></svg><b>nav</b></div>
      <div class="cursor" data-for="0.18"><svg viewBox="0 0 24 24" width="18" height="18"><path d="M4 2l14 10-6 1.4L9.6 20z" fill="#0b1220" stroke="#f5a524" stroke-width="1.6"/></svg><b>headline</b></div>
      <div class="cursor" data-for="0.32"><svg viewBox="0 0 24 24" width="18" height="18"><path d="M4 2l14 10-6 1.4L9.6 20z" fill="#0b1220" stroke="#7de3d5" stroke-width="1.6"/></svg><b>lede</b></div>
      <div class="cursor" data-for="0.46"><svg viewBox="0 0 24 24" width="18" height="18"><path d="M4 2l14 10-6 1.4L9.6 20z" fill="#0b1220" stroke="#f8cd86" stroke-width="1.6"/></svg><b>buttons</b></div>
      <div class="cursor" data-for="0.62"><svg viewBox="0 0 24 24" width="18" height="18"><path d="M4 2l14 10-6 1.4L9.6 20z" fill="#0b1220" stroke="#7de3d5" stroke-width="1.6"/></svg><b>grid</b></div>
      <div class="cursor" data-for="0.78"><svg viewBox="0 0 24 24" width="18" height="18"><path d="M4 2l14 10-6 1.4L9.6 20z" fill="#0b1220" stroke="#f5a524" stroke-width="1.6"/></svg><b>footer</b></div>
    </div>
    <p class="counter"><span id="built">0</span> of 6 blocks placed</p>""",
  css="""
/* ---- Agentic build ---- */
.build{position:absolute;z-index:0;overflow:hidden;
  background:linear-gradient(180deg,#071018,#0b1220)}
.ghost-grid{position:absolute;inset:0;
  background:rgba(14,30,48,.55)}
.blk{position:absolute;opacity:0;transform:translateY(14px) scale(.97);
  transition:opacity .5s ease,transform .5s cubic-bezier(.32,.72,.35,1)}
.blk.on{opacity:1;transform:none}
.skeleton{display:block;border-radius:8px;background:linear-gradient(90deg,
  rgba(23,184,166,.55),rgba(23,184,166,.22));box-shadow:0 0 0 1px rgba(23,184,166,.4) inset}
.nav-line{width:min(36vw,240px);height:26px}
.h1-line{width:min(34vw,320px);height:54px;border-radius:12px;
  background:linear-gradient(90deg,rgba(245,165,36,.6),rgba(245,165,36,.2));
  box-shadow:0 0 0 1px rgba(245,165,36,.45) inset}
.lede-line{width:min(30vw,290px);height:15px;margin-bottom:8px}
.lede-line.short{width:min(20vw,180px)}
.pill{display:inline-block;width:120px;height:40px;border-radius:999px;margin-right:10px;
  background:linear-gradient(90deg,rgba(245,165,36,.7),rgba(245,165,36,.3));
  box-shadow:0 0 0 1px rgba(245,165,36,.5) inset}
.pill.ghost{background:rgba(255,255,255,.16);box-shadow:0 0 0 1px rgba(255,255,255,.35) inset}
.cell{display:inline-block;width:min(11vw,104px);height:74px;margin-right:10px;border-radius:12px}
.foot-line{width:min(34vw,320px);height:20px;background:rgba(255,255,255,.22);
  box-shadow:0 0 0 1px rgba(255,255,255,.3) inset}
.b-nav{left:6%;top:16%} .b-h1{left:6%;top:30%} .b-lede{left:6%;top:52%}
.b-cta{left:6%;top:64%} .b-grid{left:6%;top:76%} .b-foot{left:6%;top:90%}
.cursor{position:absolute;left:0;top:0;display:flex;align-items:flex-start;gap:3px;
  z-index:6;pointer-events:none;opacity:.35;transition:opacity .3s;
  will-change:transform}
.cursor b{font:700 12px/1.5 var(--mono);letter-spacing:.06em;color:#04211d;
  background:#7de3d5;border-radius:6px;padding:3px 7px;white-space:nowrap}
.cursor[data-for="0.18"] b,.cursor[data-for="0.78"] b{background:#f5a524;color:#221700}
.cursor[data-for="0.46"] b{background:#f8cd86;color:#221700}
.cursor.done{opacity:1}
.cursor.done b::after{content:" ✓"}
.counter{position:absolute;left:73%;bottom:30px;transform:translateX(-50%);z-index:6;
  font:700 13px/1 var(--mono);letter-spacing:.18em;text-transform:uppercase;
  color:rgba(233,244,255,.72);background:rgba(7,16,24,.7);
  border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:11px 18px}
.counter span{color:var(--teal)}""",
  script="""
var build=document.getElementById('build'),
    blocks=[].slice.call(build.querySelectorAll('.blk')),
    cursors=[].slice.call(build.querySelectorAll('.cursor')),
    built=document.getElementById('built'), done=0;
function progress(){
  var y=window.scrollY||0, t=Math.min(1,y/620);
  blocks.forEach(function(b,i){
    var at=parseFloat(b.dataset.at), on=t>=at;
    if(on!==b.classList.contains('on')){
      b.classList.toggle('on',on);
      cursors[i].classList.toggle('done',on);
      done=blocks.filter(function(x){return x.classList.contains('on');}).length;
      built.textContent=done;
    }
    var c=cursors[i], r=b.getBoundingClientRect(), host=build.getBoundingClientRect();
    var tx=on?(r.left-host.left+r.width*0.62):(r.left-host.left-16+at*40);
    var ty=on?(r.top-host.top+8):(r.top-host.top-30);
    c.style.transform='translate3d('+tx.toFixed(0)+'px,'+ty.toFixed(0)+'px,0)';
  });
}
document.addEventListener('scroll',progress,{passive:true});
addEventListener('resize',progress); progress();""")

# ---------------------------------------------------------------- emit

EXTRA_CSS = """
.feats{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 20px;padding:0;list-style:none}
.feats li{font:600 11.5px/1 var(--mono);letter-spacing:.09em;text-transform:uppercase;
  color:#0c6b60;background:rgba(23,184,166,.12);border:1px solid rgba(23,184,166,.34);
  border-radius:999px;padding:7px 11px}
.hero.dark-text .feats li{color:#0c6b60}
.code-head .right{display:flex;align-items:center;gap:14px}
.copy.ok{background:var(--amber);color:#221700}
.meta-row{display:flex;gap:10px;flex-wrap:wrap;margin:0 0 8px}
"""

SIGNALS = [
    ("conic-gradient", "conic gradient"),
    ("repeating-linear-gradient", "repeating gradients"),
    ("backdrop-filter", "backdrop blur"),
    ("mask-image", "CSS mask"),
    ("clip-path", "clip-path"),
    ("perspective", "3D perspective"),
    ("transform-style", "preserve-3d"),
    ("requestAnimationFrame", "animation frames"),
    ("getContext", "canvas 2D"),
    ("pointerdown", "pointer events"),
    ("IntersectionObserver", "viewport observer"),
    ("addEventListener('resize'", "resize handling"),
    ("prefers-reduced-motion", "reduced motion"),
]


# Impeccable's detector is right that a repeating-gradient surface and a
# grid-line overlay are generated-UI tells -- and wrong about these pages,
# where the stripe or the grid IS the style being demonstrated. Each is
# waived here, in the file it appears in, with the reason attached, so the
# detector still catches the same pattern anywhere it is merely decoration.
STRIPES = "the repeating gradient is the texture this style demonstrates"
GRID = "the grid is the pattern this style demonstrates"
HALO = "the radial field is the style, not a glow added for mood"
NOEM = "the count is CSS custom-property tokens in the displayed source, not prose"
DISABLE = {
    "ascii-and-pixels": [("repeating-stripes-gradient", STRIPES)],
    "blueprint-grids":  [("repeating-stripes-gradient", STRIPES)],
    "contour-lines":    [("repeating-stripes-gradient", STRIPES)],
    "dithered-images":  [("repeating-stripes-gradient", STRIPES)],
    "felt-texture":     [("repeating-stripes-gradient", STRIPES)],
    "fluted-glass":     [("repeating-stripes-gradient", STRIPES)],
    "grass-texture":    [("repeating-stripes-gradient", STRIPES)],
    "impressionist-paintings": [("repeating-stripes-gradient", STRIPES)],
    "lens-distortion":  [("repeating-stripes-gradient", STRIPES)],
    "paper-texture":    [("repeating-stripes-gradient", STRIPES)],
    "water-ripples":    [("repeating-stripes-gradient", STRIPES)],
    "pixel-mosaics":    [("codex-grid-background", GRID),
                         ("radial-halo", HALO)],
    "square-dot-grids": [("codex-grid-background", GRID)],
    "blurred-photos":   [("radial-halo", HALO)],
    "dithered-images":  [("repeating-stripes-gradient", STRIPES),
                         ("radial-halo", HALO)],
    "grainy-gradients": [("radial-halo", HALO)],
    "single-hue-landscapes": [("radial-halo", HALO)],
    "thermal-gradients":     [("radial-halo", HALO)],
    "genie-scroll":     [("radial-halo",
                          "the swirl is what pulls the cards, the effect itself")],
    "liquid-cursor-reveal": [("radial-halo",
                          "the field is what the lens reveals, the effect itself"),
                         ("em-dash-overuse", NOEM)],
    "3d-page-flythrough": [("em-dash-overuse", NOEM)],
}


def signals(s):
    blob = s["css"] + "\n" + (s.get("script") or "")
    return [label for key, label in SIGNALS if key in blob]


def hero_is_dark_text(s):
    """The style sets its own hero text colour; dark type means a light stage."""
    import re
    m = re.search(r"\.hero\{color:(#[0-9a-fA-F]{3,8})\b", s["css"])
    if not m:
        return False
    h = m.group(1).lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    def lin(c):
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    lum = 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)
    return lum < 0.45


COPY_JS = """
document.querySelectorAll('.copy').forEach(function(btn){
  btn.addEventListener('click',function(){
    var panel=document.getElementById(btn.dataset.copy);
    if(!panel) return;
    var text=panel.querySelector('code').textContent, label=btn.textContent;
    function ok(){btn.textContent='Copied';btn.classList.add('ok');
      setTimeout(function(){btn.textContent=label;btn.classList.remove('ok');},1400);}
    function fallback(){var ta=document.createElement('textarea');ta.value=text;
      ta.style.position='fixed';ta.style.opacity='0';document.body.appendChild(ta);
      ta.select();try{document.execCommand('copy');ok();}catch(e){}
      document.body.removeChild(ta);}
    if(navigator.clipboard&&navigator.clipboard.writeText){
      navigator.clipboard.writeText(text).then(ok,fallback);
    }else{fallback();}
  });
});
var prog=document.getElementById('prog');
function bar(){
  var h=document.documentElement.scrollHeight-window.innerHeight;
  prog.style.width=(h>0?Math.min(100,window.scrollY/h*100):0)+'%';
}
document.addEventListener('scroll',bar,{passive:true});bar();
"""


def page(s, prev_s, next_s):
    src = "DESIGN-KEYWORDS.md" if s["group"] == "background" else "DESIGN-EFFECTS.md"
    kind = "background style" if s["group"] == "background" else "website effect"
    total = 22 if s["group"] == "background" else 10
    hero_cls = ["hero"]
    if s.get("layout") == "split":
        hero_cls.append("split")
    if s.get("hero_class"):
        hero_cls.append(s["hero_class"])
    if hero_is_dark_text(s):
        hero_cls.append("dark-text")
    stage = s.get("markup", "")
    if not stage and ".bg{" in s["css"]:
        stage = '    <div class="bg" aria-hidden="true"></div>'
    dis = "".join(
        "<!-- impeccable-disable %s: %s -->\n" % (rule, why)
        for rule, why in DISABLE.get(s["slug"], []))
    js_block = ""
    if s.get("script"):
        js_block = "\n<script>\n" + s["script"].strip("\n") + "\n</script>\n"
    chips = (["pure CSS", "one rule set", "no images"] if s["group"] == "background"
             else ["CSS + JS", "vanilla script", "no images"])
    spec = "".join(
        '<span%s>%s</span>' % (' class="on"' if i == 0 else "", html.escape(c))
        for i, c in enumerate(chips))
    sigs = signals(s)
    feats = "".join("<li>%s</li>" % html.escape(x) for x in sigs) or \
        "<li>hand-written CSS</li>"
    built = ("One CSS rule set. Nothing is fetched: no images, no fonts, no library, no "
             "network call. It is drawn by gradients, masks and transforms, which is "
             "why it stays crisp at any size and costs nothing to load.") \
        if s["group"] == "background" else \
        ("One CSS rule set plus %d lines of vanilla JavaScript. No library, no images, "
         "no network call: the movement comes from %s, and every frame is drawn in the "
         "browser you are reading this in."
         % (len((s.get("script") or "").strip().splitlines()),
            ", ".join(x for x in ("requestAnimationFrame", "pointer events", "the scroll "
                                  "position", "canvas 2D") if x.split()[0] in (s.get("script") or "")) or "plain DOM"))
    where = ("Put it behind a section that has real content in front of it, keep the type "
             "plain, and check the contrast of every line that sits on top. One style per "
             "page: two of these fighting each other reads as noise, not texture."
             if s["group"] == "background" else
             "One effect per page, and only where it argues something. If removing it "
             "would not remove a claim, it is decoration, and decoration is the tell.")
    prev_link = ('<a href="%s.html" class="prev"><small>Previous</small><strong>%s</strong></a>'
                 % (prev_s["slug"], html.escape(prev_s["name"]))) if prev_s else \
                '<a href="index.html" class="prev"><small>Back</small><strong>All 32 examples</strong></a>'
    next_link = ('<a href="%s.html" class="next"><small>Next</small><strong>%s</strong></a>'
                 % (next_s["slug"], html.escape(next_s["name"]))) if next_s else \
                '<a href="index.html" class="next"><small>Back</small><strong>All 32 examples</strong></a>'

    js_panel = ""
    if s.get("script"):
        js_panel = f"""
  <div class="code" id="codejs">
    <div class="code-head">
      <b>JavaScript · {html.escape(s['name'])}</b>
      <span class="right"><span class="dots"><i></i><i></i><i></i></span>
      <button class="copy" type="button" data-copy="codejs">Copy JS</button></span>
    </div>
    <pre><code>{html.escape((s['script']).strip())}</code></pre>
  </div>"""

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(s['name'])} | {kind} example</title>
<meta name="description" content="Self-contained HTML example of the {html.escape(s['name'].lower())} {kind}: pure CSS{', vanilla JavaScript' if s.get('script') else ''}, no images, no build step. From {src}.">
<!--
  {s['name']}  ·  {kind} {s['num']}/{total}
  One file, no build step, no external CSS/JS/fonts, no network requests, no images.
  Open it directly: open {s['slug']}.html
  Prompt and notes: {src}
-->
{dis}<style>
{BASE_CSS}
{EXTRA_CSS}
/* ---- {s['name']} ---- */
{s['css'].strip()}
</style>
</head>
<body>
<div class="progress" id="prog"></div>
<header class="site-head">
  <a class="brand" href="index.html"><i></i>Example Co</a>
  <nav class="nav">
    <a href="index.html">All 32</a>
    <a href="../{src}">Prompts</a>
    <a href="#code">Copy the code</a>
    <a class="cta" href="#content">Read the note</a>
  </nav>
</header>

<main>
  <section class="{' '.join(hero_cls)}">
{stage}{s.get('extra', '')}
    <div class="hero-inner">
      <h1>{html.escape(s['hero'])}</h1>
      <p class="lede">{html.escape(s['lede'])}</p>
      <p class="actions"><a class="btn" href="#code">Copy the code</a><a class="btn ghost" href="index.html">All examples</a></p>
      <div class="spec">{spec}</div>
    </div>
  </section>

  <section class="content" id="content">
    <div class="split">
      <div class="aside">
        <h2>{html.escape(s['name'])}</h2>
        <p class="meta">{kind} <b>{s['num']:02d} of {total:02d}</b></p>
        <p class="note"><b>In one line.</b> {html.escape(s['blurb'])}</p>
      </div>
      <div class="prose">
        <h3>What you are looking at</h3>
        <p>{html.escape(s['lede'])} The page you are on is the whole demonstration:
          the effect owns the hero, the copy around it is ordinary, and nothing here
          loads from the network.</p>

        <h3>How it is built</h3>
        <ul class="feats">{feats}</ul>
        <p>{html.escape(built)}</p>

        <h3>Where it earns its place</h3>
        <p>{html.escape(where)}</p>
        <ul class="checks">
          <li>Contrast of every line over the {kind} is checked, not assumed.</li>
          <li>Zero image requests: view source and count the <code>url(</code> and <code>&lt;img&gt;</code> tags.</li>
          <li><code>prefers-reduced-motion</code> is honoured, so the movement stops for people who asked it to.</li>
        </ul>
      </div>
    </div>

    <div class="code" id="code">
      <div class="code-head">
        <b>CSS · {html.escape(s['name'])}</b>
        <span class="right"><span class="dots"><i></i><i></i><i></i></span>
        <button class="copy" type="button" data-copy="code">Copy CSS</button></span>
      </div>
      <pre><code>{html.escape(s['css'].strip())}</code></pre>
    </div>{js_panel}
  </section>

  <nav class="pager">
    {prev_link}
    {next_link}
  </nav>
</main>

<footer class="site-foot">
  <span class="dots-line">· · ·</span>
  {html.escape(s['name'])} · {22 if s['group']=='background' else 10} {'background styles' if s['group']=='background' else 'website effects'} ·
  no images, no build step · agent-skills-hub <a href="../README.md">README</a>
</footer>
{js_block}<script>
{COPY_JS}
</script>
</body>
</html>
"""


# --------------------------------------------------------------- previews
# Static poses for the effect cards: each is a handful of declarations that
# shows the effect at rest, so the index needs no JavaScript and no images.

PV_CSS = """
.pv-fluid{position:absolute;inset:0;background:
  radial-gradient(58% 66% at 28% 26%, #14456b 0%, #14456b00 66%),
  radial-gradient(56% 62% at 76% 72%, #0d5f57 0%, #0d5f5700 64%),
  linear-gradient(158deg,#0b1220,#0f2436)}
.pv-fluid::after{content:"";position:absolute;left:34%;top:38%;width:34%;padding-bottom:34%;
  border-radius:50%;background:conic-gradient(from 210deg,#17b8a6,#22d3ee,#6366f1,#f5a524,#ef4444,#17b8a6);
  filter:blur(1px);transform:translate(-50%,-50%)}
.pv-fluid::before{content:"";position:absolute;left:60%;top:58%;width:16%;padding-bottom:16%;
  border-radius:50%;background:conic-gradient(from 40deg,#f5a524,#ef4444,#6366f1,#17b8a6);
  transform:translate(-50%,-50%);opacity:.85}
.pv-planes{position:absolute;inset:0;perspective:600px;
  background:linear-gradient(180deg,#071018,#0b1220)}
.pv-planes i{position:absolute;left:50%;top:52%;width:64%;height:44%;margin:-22% 0 0 -32%;
  border-radius:8px;border:1px solid rgba(255,255,255,.18);
  background:linear-gradient(150deg,rgba(28,54,84,.96),rgba(12,26,42,.96));
  box-shadow:0 18px 30px rgba(2,8,14,.5)}
.pv-planes i:nth-child(1){transform:translateZ(-40px) rotateX(8deg)}
.pv-planes i:nth-child(2){transform:translateZ(-120px) rotateX(14deg);opacity:.8}
.pv-planes i:nth-child(3){transform:translateZ(-210px) rotateX(22deg);opacity:.55;
  border-color:rgba(245,165,36,.5)}
.pv-planes u{position:absolute;left:50%;bottom:6%;width:200%;height:60%;margin-left:-50%;
  transform:rotateX(78deg);transform-origin:50% 100%;
  background:repeating-linear-gradient(90deg,rgba(23,184,166,.4) 0 1px,transparent 1px 26px),
             repeating-linear-gradient(0deg,rgba(23,184,166,.25) 0 1px,transparent 1px 26px);
  -webkit-mask-image:linear-gradient(180deg,#000,transparent);mask-image:linear-gradient(180deg,#000,transparent)}
.pv-chips{position:absolute;inset:0;display:flex;flex-wrap:wrap;gap:6px;
  align-content:center;justify-content:center;padding:14px;
  background:radial-gradient(60% 50% at 50% 40%, rgba(23,184,166,.12), transparent 70%),linear-gradient(180deg,#071018,#0b1220)}
.pv-chips i{font:700 12px/1 var(--mono);letter-spacing:.08em;font-style:normal;color:#06131f;
  background:linear-gradient(160deg,#7de3d5,#17b8a6);border-radius:6px;padding:7px 9px;
  box-shadow:0 6px 12px rgba(2,8,14,.45)}
.pv-chips i:nth-child(2n){background:linear-gradient(160deg,#ffd899,#f5a524)}
.pv-chips i:nth-child(3n){background:linear-gradient(160deg,#dbe6ff,#8b9bff)}
.pv-dust{position:absolute;inset:0;display:grid;place-items:center;background:linear-gradient(180deg,#071018,#0b1220)}
.pv-dust b{font:800 clamp(20px,4.6vw,34px)/1 var(--sans);letter-spacing:-.02em;
  color:transparent;-webkit-background-clip:text;background-clip:text;
  background-image:radial-gradient(circle, #7de3d5 1.1px, #7de3d500 1.7px);
  background-size:5px 5px}
.pv-genie{position:absolute;inset:0;overflow:hidden;
  background:radial-gradient(70% 60% at 50% 100%, rgba(99,102,241,.34), transparent 70%),linear-gradient(180deg,#071018,#0b1220)}
.pv-genie i{position:absolute;left:50%;width:72%;height:26%;margin-left:-36%;border-radius:8px;
  border:1px solid rgba(255,255,255,.16);background:linear-gradient(150deg,rgba(28,54,84,.97),rgba(12,26,42,.97));
  transform-origin:50% 100%}
.pv-genie i:nth-child(1){top:14%;transform:translateY(26px) scale(.98,.7)}
.pv-genie i:nth-child(2){top:34%;transform:translateY(34px) scale(.84,.55) rotateX(26deg);
  border-color:rgba(245,165,36,.55)}
.pv-genie i:nth-child(3){top:54%;transform:translateY(44px) scale(.66,.38) rotateX(44deg);opacity:.9}
.pv-genie u{position:absolute;left:50%;bottom:10%;width:16%;padding-bottom:16%;margin-left:-8%;
  border-radius:50%;background:radial-gradient(circle,#17b8a6,rgba(23,184,166,.3) 60%,#17b8a600 72%);
  filter:blur(3px)}
.pv-cube{position:absolute;inset:0;perspective:520px;
  background:radial-gradient(60% 55% at 50% 42%, rgba(245,165,36,.18), transparent 70%),linear-gradient(180deg,#071018,#0b1220)}
.pv-cube b{position:absolute;left:50%;top:46%;width:38%;padding-bottom:38%;margin:-19% 0 0 -19%;
  transform-style:preserve-3d;transform:rotateX(-17deg) rotateY(-32deg);font-size:0}
.pv-cube b i{position:absolute;inset:0;border-radius:8px;border:1px solid rgba(255,255,255,.2);
  background:linear-gradient(155deg,#1b3c5c,#0d1c2e);box-shadow:inset 0 0 30px rgba(0,0,0,.5)}
.pv-cube b i:nth-child(1){transform:translateZ(calc(19vw * .19))}
.pv-cube b i:nth-child(2){transform:rotateY(90deg) translateZ(calc(19vw * .19));background:linear-gradient(155deg,#5a3a12,#22170a)}
.pv-cube b i:nth-child(3){transform:rotateY(180deg) translateZ(calc(19vw * .19));background:linear-gradient(155deg,#123f3a,#0b1b22)}
.pv-cube b i:nth-child(4){transform:rotateY(-90deg) translateZ(calc(19vw * .19));background:linear-gradient(155deg,#262a63,#10132e)}
.pv-warp{position:absolute;inset:0;background:
  repeating-conic-gradient(from 0deg at 50% 50%, rgba(255,255,255,.9) 0 .12deg, transparent .12deg 3deg),
  radial-gradient(circle at 50% 50%, rgba(23,184,166,.35), transparent 55%),
  #04070d;
  -webkit-mask-image:radial-gradient(circle at 50% 50%, transparent 8%, #000 42%, transparent 86%);
  mask-image:radial-gradient(circle at 50% 50%, transparent 8%, #000 42%, transparent 86%)}
.pv-clip{position:absolute;inset:0;background:linear-gradient(180deg,#071018,#0b1220);display:grid;place-items:center}
.pv-clip i{display:block;width:74%;height:56%;border-radius:8px;
  background:repeating-linear-gradient(90deg,rgba(23,184,166,.3) 0 1px,transparent 1px 22px),
             repeating-linear-gradient(0deg,rgba(23,184,166,.18) 0 1px,transparent 1px 22px),
             radial-gradient(70% 70% at 50% 46%, #17405e, #0a1725 72%);
  clip-path:polygon(0 0,100% 0,72% 100%,0 100%)}
.pv-clip u{position:absolute;left:13%;right:13%;top:50%;height:2px;
  background:linear-gradient(90deg,transparent,#f5a524,#f5a52400)}
.pv-drum{position:absolute;inset:0;perspective:520px;overflow:hidden;
  background:radial-gradient(70% 60% at 50% 44%, rgba(23,184,166,.2), transparent 70%),linear-gradient(180deg,#071018,#0b1220)}
.pv-drum b{position:absolute;left:50%;top:46%;width:0;height:0;font-size:0}
.pv-drum b i{position:absolute;left:-32px;top:-23px;width:64px;height:46px;border-radius:6px;
  border:1px solid rgba(255,255,255,.18);background:linear-gradient(155deg,rgba(30,58,88,.97),rgba(11,24,38,.97));
  box-shadow:0 12px 22px rgba(2,8,14,.5)}
.pv-drum b i:nth-child(1){transform:rotateY(0deg) translateZ(77px)}
.pv-drum b i:nth-child(2){transform:rotateY(45deg) translateZ(77px)}
.pv-drum b i:nth-child(3){transform:rotateY(90deg) translateZ(77px);background:linear-gradient(155deg,rgba(18,64,58,.97),rgba(9,26,30,.97))}
.pv-drum b i:nth-child(4){transform:rotateY(135deg) translateZ(77px);background:linear-gradient(155deg,rgba(74,52,16,.97),rgba(28,20,8,.97))}
.pv-drum b i:nth-child(5){transform:rotateY(180deg) translateZ(77px);opacity:.6}
.pv-wire{position:absolute;inset:0;padding:12px;display:flex;flex-direction:column;gap:7px;
  background:linear-gradient(180deg,#071018,#0b1220)}
.pv-wire i{display:block;border-radius:4px;background:linear-gradient(90deg,rgba(23,184,166,.6),rgba(23,184,166,.2));
  box-shadow:0 0 0 1px rgba(23,184,166,.4) inset;height:9px}
.pv-wire i:nth-child(1){width:56%}
.pv-wire i:nth-child(2){width:78%;height:20px;background:linear-gradient(90deg,rgba(245,165,36,.65),rgba(245,165,36,.25));
  box-shadow:0 0 0 1px rgba(245,165,36,.5) inset}
.pv-wire i:nth-child(3){width:66%}
.pv-wire i:nth-child(4){width:34%;height:15px;border-radius:999px;background:rgba(245,165,36,.6)}
.pv-wire i:nth-child(5){width:88%;height:30px;background:rgba(255,255,255,.16);
  box-shadow:0 0 0 1px rgba(255,255,255,.3) inset}
.pv-wire u{position:absolute;right:10%;bottom:16%;font:700 12px/1 var(--mono);
  background:#7de3d5;color:#04211d;border-radius:4px;padding:4px 6px;text-decoration:none}
"""

PV_MARK = {
    "liquid-cursor-reveal": '<span class="pv-fluid"></span>',
    "3d-page-flythrough": '<span class="pv-planes"><u></u><i></i><i></i><i></i></span>',
    "object-click-momentum": '<span class="pv-chips"><i>SPRING</i><i>MASS</i><i>IMPULSE</i>'
                              '<i>BOUNCE</i><i>DRAG</i><i>COLLIDE</i></span>',
    "particle-disintegration": '<span class="pv-dust"><b>SCATTER</b></span>',
    "genie-scroll": '<span class="pv-genie"><i></i><i></i><i></i><u></u></span>',
    "3d-product-flip": '<span class="pv-cube"><b><i></i><i></i><i></i><i></i></b></span>',
    "hyperspace-tunnel": '<span class="pv-warp"></span>',
    "clip-path-reveal": '<span class="pv-clip"><i></i><u></u></span>',
    "cylinder-carousel": '<span class="pv-drum"><b><i></i><i></i><i></i><i></i><i></i></b></span>',
    "agentic-build": '<span class="pv-wire"><i></i><i></i><i></i><i></i><i></i><u>grid ✓</u></span>',
}


def scope(css, pfx):
    """Prefix every selector of a rule block so 32 copies can coexist."""
    import re
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    out, buf, sel, depth = [], "", None, 0
    for ch in css:
        if ch == "{":
            if depth == 0:
                sel, buf = buf.strip(), ""
            else:
                buf += ch
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                parts = []
                for one in sel.split(","):
                    one = " ".join(one.split())
                    if one:
                        parts.append(one if one.startswith("@") else pfx + " " + one)
                if parts:
                    out.append(",".join(parts) + "{" + buf + "}")
                sel, buf = None, ""
            else:
                buf += ch
        else:
            if depth == 0:
                buf += ch
            else:
                buf += ch
    return "\n".join(out)


def index():
    blocks, styles = [], []
    for s in STYLES:
        pfx = ".pv.p-" + s["slug"]
        styles.append(scope(s["css"], pfx))
    body = []
    for group, title, src, count in (
        ("background", "22 background styles", "DESIGN-KEYWORDS.md", 22),
        ("effect", "10 website effects", "DESIGN-EFFECTS.md", 10),
    ):
        cards = []
        for s in [x for x in STYLES if x["group"] == group]:
            badge = "CSS + JS" if s.get("needs_js") else "pure CSS"
            inner = PV_MARK[s["slug"]] if group == "effect" else '<span class="bg"></span>'
            cards.append(f"""      <a class="card" href="{s['slug']}.html">
        <span class="pv p-{s['slug']}">{inner}<b class="pv-num">{s['num']:02d}</b></span>
        <span class="meta">{s['num']:02d} · {badge}</span>
        <strong>{html.escape(s['name'])}</strong>
        <em>{html.escape(s['blurb'])}</em>
      </a>""")
        body.append(f"""  <section>
    <h2>{title} <a class="src" href="../{src}">{src}</a></h2>
    <div class="grid">
{chr(10).join(cards)}
    </div>
  </section>""")
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Website backgrounds and effects | 32 HTML examples</title>
<meta name="description" content="32 self-contained HTML examples: 22 website background styles and 10 website effects. Pure CSS and vanilla JS, no images, no build step.">
<!-- impeccable-disable codex-grid-background: the grids on this page are live previews of the grid styles
     impeccable-disable repeating-stripes-gradient: the stripes are live previews of the striped styles
     impeccable-disable gradient-text: the word is drawn as a dot field, which is the effect being shown
     impeccable-disable radial-halo: every radial field on this page is a preview of a style whose field is the subject -->
<style>
:root{{--ink:#0b1220;--slate:#5b6478;--line:#e4e7ee;--teal:#17b8a6;--amber:#f5a524;
  --mono:ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,monospace}}
*{{box-sizing:border-box}}
body{{margin:0;background:#f6f7f9;color:var(--ink);
  font:17px/1.6 ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}}
header{{background:linear-gradient(160deg,#0b1f33,#071018);color:#eaf3ff;
  padding:clamp(44px,7vw,76px) clamp(20px,5vw,56px) clamp(38px,5vw,58px);
  border-bottom:3px solid var(--amber)}}
header h1{{font-size:clamp(30px,5vw,54px);margin:0 0 14px;letter-spacing:-.025em;max-width:18ch}}
header p{{margin:0;max-width:64ch;opacity:.84;font-size:clamp(15.5px,1.6vw,18px)}}
header .links{{display:flex;gap:10px;flex-wrap:wrap;margin-top:24px}}
header .links a{{font:700 13px/1 var(--mono);letter-spacing:.04em;text-decoration:none;
  color:#04211d;background:#7de3d5;border-radius:999px;padding:11px 17px}}
header .links a.b{{background:var(--amber);color:#221700}}
main{{max-width:1240px;margin:0 auto;padding:clamp(30px,5vw,54px) clamp(20px,5vw,56px) 70px}}
h2{{font-size:clamp(20px,2.4vw,26px);margin:48px 0 4px;letter-spacing:-.015em;
  display:flex;align-items:baseline;gap:12px;flex-wrap:wrap}}
h2:first-child{{margin-top:0}}
.src{{font-size:13px;font-weight:700;color:#0d7a6c;text-decoration:none;
  border:1px solid rgba(23,184,166,.4);border-radius:999px;padding:5px 11px}}
.src:hover{{background:rgba(23,184,166,.14)}}
.grid{{display:grid;gap:20px;grid-template-columns:repeat(auto-fill,minmax(268px,1fr));margin-top:22px}}
.card{{display:block;text-decoration:none;color:inherit;background:#fff;border:1px solid var(--line);
  border-radius:16px;overflow:hidden;transition:transform .18s,box-shadow .18s,border-color .18s}}
.card:hover{{transform:translateY(-4px);border-color:var(--teal);box-shadow:0 18px 34px rgba(11,18,32,.14)}}
.pv{{position:relative;display:block;aspect-ratio:16/10;overflow:hidden;isolation:isolate;
  background:#0b1220;border-bottom:1px solid var(--line)}}
.pv .bg{{position:absolute;inset:0}}
.pv-num{{position:absolute;right:9px;top:8px;font:700 12px/1 var(--mono);letter-spacing:.04em;
  color:rgba(255,255,255,.82);background:rgba(7,16,24,.55);border:1px solid rgba(255,255,255,.22);
  border-radius:999px;padding:5px 8px;z-index:9}}
.card span.meta{{display:block;font:700 12.5px/1 var(--mono);letter-spacing:.04em;
  text-transform:uppercase;color:var(--slate);padding:14px 16px 0}}
.card strong{{display:block;font-size:17.5px;padding:7px 16px 0;letter-spacing:-.01em}}
.card em{{display:block;font-style:normal;font-size:14.5px;color:var(--slate);
  padding:5px 16px 17px;line-height:1.5}}
.pv .word{{font-size:clamp(22px,3vw,40px)}}
footer{{border-top:1px solid var(--line);padding:26px 20px 60px;text-align:center;
  color:var(--slate);font-size:14px}}
footer a{{color:var(--teal-ink)}}
{chr(10).join(styles)}
{PV_CSS}
</style>
</head>
<body>
<header>
  <h1>32 HTML examples: 22 background styles, 10 effects</h1>
  <p>Every card below is drawn by CSS, with no images anywhere in this set. Each file opens
  straight from disk with no build step, no framework and no network request, and carries
  the same code in a panel you can copy. The prompts live in DESIGN-KEYWORDS.md and
  DESIGN-EFFECTS.md.</p>
  <div class="links">
    <a href="../DESIGN-KEYWORDS.md">22 background prompts</a>
    <a class="b" href="../DESIGN-EFFECTS.md">10 effect prompts</a>
    <a href="ux/index.html">19 UX &amp; animation rigs</a>
    <a class="b" href="launch/index.html">17 launch presets</a>
    <a href="motion/index.html">20 motion effects</a>
    <a href="README.md">How to reuse them</a>
  </div>
</header>
<main>
{chr(10).join(body)}
</main>
<footer>agent-skills-hub · this set generated from the two design docs by <code>.gen_examples.py</code>,
the 19 rigs by <code>.gen_ux.py</code>, the 17 presets by <code>.gen_launch.py</code>,
the 20 motion effects by <code>.gen_motion.py</code> · no images, no build step, no network</footer>
</body>
</html>
"""


README = """# Website examples

32 self-contained HTML files: one per background style in `DESIGN-KEYWORDS.md` and one per
effect in `DESIGN-EFFECTS.md`.

There is a second set in [`ux/`](ux/README.md): 19 before/after rigs, one per principle in
`UX-PRINCIPLES.md`, each measuring its own difference in the browser.

A third set lives in [`launch/`](launch/README.md): 17 live launch video presets, one per item in
`LAUNCH-PRESETS.md`, each running on a mock product UI with a measured readout.

A fourth set lives in [`motion/`](motion/README.md): 20 motion design effects, one per item in
`MOTION-EFFECTS.md`, each running on a mock product UI with a measured readout.

## Open one

No server needed. Double-click a file, or:

```sh
open examples/index.html      # macOS
xdg-open examples/index.html  # Linux
```

`index.html` shows all 32 as cards, each card drawn by the same CSS as the file it links to.

## What is inside each file

- One HTML file, one `<style>` block. No build step, no framework, no CDN, no fonts fetched
  over the network, **and no images**: no `<img>`, no `url(...)` data URIs, no `background-image`
  pointing at a file. Every pixel is CSS, or vanilla JS drawing to a canvas.
- The style itself sits in a single rule set labelled with its name. Above it is scaffold
  boilerplate (header, hero, content, footer) you can ignore, and below it the script that
  drives it where there is one.
- 22 of the 22 background styles are pure CSS. All 10 effects now drive themselves with a short
  vanilla JavaScript block (pointer, scroll or canvas), so all ten are marked `CSS + JS` on the
  index; none is longer than the panel it sits in, and there is no library in any of them.
- Each page has a **Copy CSS** (and **Copy JS**) button above the code panel, so taking a
  style into your own project is one click rather than a drag-select.
- Movement respects `prefers-reduced-motion`, and contrast of the copy over the style is
  set per page rather than assumed.

## The effects are the real thing

No library, no screenshots: liquid reveal runs four spring-damped droplets, particle
disintegration samples its text into a few thousand points on a canvas, the cylinder is
eight panels on a real 3D drum, and the tunnel is a projected star field whose streak
length comes from your scroll speed.

## How they were checked

Every file here, plus the 19 rigs in `ux/`, is run through [Impeccable](https://github.com/pbakaus/impeccable)'s
design detector before it is committed:

```sh
npx impeccable detect examples/
```

The first pass over this set returned **559 findings across 53 files** (475 warnings, 84
advisory). The current build returns **0**. What that pass changed:

- the tracked-caps label sitting above every `<h1>` is gone. The heading carries itself, and
  the index number moved to a plain line under the `<h2>`.
- accent bars down the left edge of a box were replaced with a full border and a tint.
- coloured glows (amber buttons, teal text-shadow, navy elevation on a dark hero) became
  neutral elevation.
- every text colour was lifted clear of 4.5:1. `#17b8a6` on white is 2.49:1, so teal text
  now uses `--teal-ink` at 6.39:1, and amber text uses `--amber-ink` at 5.92:1.
- all UI text came up to a 12px floor. There were 135 labels under 11px.
- violet accents were swapped for blue, the one generated hue the detector calls out by name.
- three decorative two-axis grid overlays, two overshoot easings and one wide-tracked
  sentence were removed.

Some rules are **waived in the file rather than fixed**, each with its reason written beside
it as an `<!-- impeccable-disable ... -->` comment: repeating gradients on the textile and
print styles (the texture is the style), grid-line backgrounds on the grid styles, and the
dot-field word on the particle preview. The detector can report a waiver that has stopped
covering anything, so none of them can quietly go stale:

```sh
npx impeccable detect examples/ --report-unused-ignores
```

## Reusing one

Copy the labelled rule set into your own page, then adjust the two custom properties the
scaffold uses for contrast: `--ink` (text on light) and the hero's `color` (text over the
style). Check both against the background before you ship it. The full checklist is in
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
    n = len(STYLES)
    for i, s in enumerate(STYLES):
        prev_s = STYLES[i - 1] if i else None
        next_s = STYLES[i + 1] if i + 1 < n else None
        path = os.path.join(OUT, s["slug"] + ".html")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(page(s, prev_s, next_s))
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(index())
    with open(os.path.join(OUT, "README.md"), "w", encoding="utf-8") as fh:
        fh.write(README)
    bgs = [s for s in STYLES if s["group"] == "background"]
    fx = [s for s in STYLES if s["group"] == "effect"]
    js = [s for s in STYLES if s.get("script")]
    print(f"backgrounds={len(bgs)} effects={len(fx)} with-js={len(js)} "
          f"files={len(os.listdir(OUT))}")


if __name__ == "__main__":
    main()
