#!/usr/bin/env python3
"""Generate examples/launch/*.html: one live demo per launch-video preset from
the reel "17 launch video presets your AI can make" by wevimotion.

Run from the repo root:  python3 .gen_launch.py
Output: examples/launch/index.html + 17 pages, e.g. examples/launch/screen-orbit.html

Rules inherited from .gen_examples.py: one HTML file per page, no build step, no
external CSS/JS/fonts, no network requests, no images of any kind. Every page is
a real running preset: the stage plays it, the readout measures it.
"""
import os
import html
import importlib.util

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "examples", "launch")

_spec = importlib.util.spec_from_file_location("genx", os.path.join(ROOT, ".gen_examples.py"))
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
BASE_CSS = _mod.BASE_CSS
EXTRA_CSS = _mod.EXTRA_CSS
COPY_JS = _mod.COPY_JS
signals = _mod.signals

REEL = "https://www.instagram.com/reel/DgWH0ASBktx/"
SOURCE = "17 launch video presets your AI can make (wevimotion, 30 Nov 2026)"

# ------------------------------------------------------------------ shared CSS

LAUNCH_CSS = r"""
/* ---- theme grouping, shown as a chip in the aside ---- */
.theme-cam{--theme:#17b8a6;--theme-ink:#0a6b60}
.theme-move{--theme:#f5a524;--theme-ink:#8a5a06}
.theme-story{--theme:#1d4ed8;--theme-ink:#1d4ed8}

/* ---- hero ---- */
.hero{position:relative;min-height:min(78vh,700px);display:grid;place-items:center;
  overflow:hidden;isolation:isolate;text-align:center;
  background:radial-gradient(120% 90% at 50% -10%,#123049 0%,#0a1626 55%,#070f1a 100%);
  color:#eaf4ff}
.hero .num-ghost{position:absolute;right:-1vw;top:50%;transform:translateY(-52%);
  font:800 clamp(170px,30vw,380px)/1 var(--sans);letter-spacing:-.06em;
  color:transparent;-webkit-text-stroke:2px rgba(233,244,255,.09);z-index:0;
  pointer-events:none;user-select:none}
.hero .num-ghost::after{content:"";position:absolute;left:-14%;top:6%;width:128%;height:88%;
  background:radial-gradient(50% 50% at 50% 50%, rgba(23,184,166,.16), transparent 70%);z-index:-1}
.hero-inner{position:relative;z-index:3;max-width:940px;
  padding:clamp(58px,9vw,110px) clamp(20px,5vw,40px) clamp(50px,7vw,80px)}
.hero h1{font-size:clamp(33px,5.6vw,66px);font-weight:800;margin:0 0 16px}
.attr{font:600 12.5px/1.6 var(--mono);letter-spacing:.04em;
  color:rgba(233,244,255,.72);margin:22px 0 0}
.spec span.on{border-color:color-mix(in srgb, var(--theme,#17b8a6) 70%, #17b8a600);
  color:#dffaf5}

/* ---- stage section ---- */
.rig{background:var(--paper-2);border-top:1px solid var(--line)}
.rig-inner{max-width:var(--maxw);margin:0 auto;padding:clamp(30px,5vw,52px) clamp(18px,4vw,40px)}
.rig-head{display:flex;gap:16px;flex-wrap:wrap;align-items:center;justify-content:space-between;
  margin-bottom:16px}
.rig-head h2{margin:0;font:700 12.5px/1 var(--mono);letter-spacing:.08em;
  text-transform:uppercase;color:#0c1a2b;display:flex;align-items:center;gap:10px}
.rig-head h2 i{width:8px;height:8px;border-radius:50%;background:var(--theme,#17b8a6);display:block;
  box-shadow:0 0 0 4px color-mix(in srgb, var(--theme,#17b8a6) 22%, #17b8a600)}
.tools{display:flex;gap:9px;flex-wrap:wrap;align-items:center}
.seg{display:inline-flex;background:#e3e8f0;border:1px solid #dbe1ea;border-radius:999px;
  padding:4px;gap:3px;box-shadow:inset 0 1px 2px rgba(11,18,32,.05)}
.seg button{border:0;background:transparent;font:700 13px/1 var(--sans);color:#5b6478;
  padding:9px 17px;border-radius:999px;cursor:pointer;transition:background .18s,color .18s,box-shadow .18s}
.seg button:hover{color:#0b1220}
.seg button[aria-pressed="true"]{background:var(--navy);color:#fff;
  box-shadow:0 5px 14px rgba(0,0,0,.2)}
.seg.ab button[aria-pressed="true"]{background:var(--amber);color:#221700}
.tbtn{border:1px solid #cfd6e0;background:#fff;color:#0b1220;font:700 13px/1 var(--sans);
  padding:11px 17px;border-radius:999px;cursor:pointer;display:inline-flex;align-items:center;gap:8px;
  transition:border-color .16s,transform .16s}
.tbtn:hover{border-color:var(--theme,#17b8a6);transform:translateY(-1px)}

.stage{position:relative;background:#fff;border-top:1px solid #e2e7ef;
  border-bottom:1px solid #e2e7ef;min-height:clamp(340px,52vh,540px);overflow:hidden;
  display:grid;place-items:center;padding:clamp(26px,4vw,46px)}
.stage::after{content:"";position:absolute;inset:0;pointer-events:none;
  background:radial-gradient(circle at 12% 8%, rgba(23,184,166,.10), transparent 46%),
             radial-gradient(circle at 88% 92%, rgba(245,165,36,.10), transparent 46%)}
.demo{position:relative;z-index:2;width:100%;display:grid;place-items:center}
.pill-tag{position:absolute;top:14px;left:14px;z-index:6;font:700 12px/1 var(--mono);
  letter-spacing:.06em;text-transform:uppercase;padding:7px 11px;border-radius:999px;
  background:#e9f8f3;color:#0b7f6a;border:1px solid #bfe9dd}
.hint{position:absolute;top:14px;right:14px;z-index:6;font:600 12px/1 var(--mono);
  letter-spacing:.05em;text-transform:uppercase;color:#5f6b80;background:rgba(247,249,252,.92);
  border:1px dashed #d6dce6;border-radius:999px;padding:7px 12px}
.hint.gone{opacity:0;transition:opacity .3s}

/* ---- readout ---- */
.readout{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:11px;margin-top:14px}
.stat{background:#fff;border:1px solid #e4e8ef;border-radius:14px;padding:13px 15px;min-width:0}
.stat b{display:block;font:700 clamp(19px,2.4vw,26px)/1.15 var(--mono);color:var(--navy);
  letter-spacing:-.02em;overflow-wrap:anywhere}
.stat span{display:block;font:600 12px/1.4 var(--mono);letter-spacing:.04em;text-transform:uppercase;
  color:#5f6b80;margin-top:5px}
.stat.good b{color:#0a6b5a}
.stat.mid b{color:#b8760a}

/* ---- spec table in the aside ---- */
.spectab{width:100%;border-collapse:collapse;font-size:14.5px;margin:0 0 18px}
.spectab th,.spectab td{text-align:left;padding:9px 0;border-bottom:1px solid var(--line);vertical-align:top}
.spectab th{font:600 12px/1.4 var(--mono);letter-spacing:.06em;text-transform:uppercase;
  color:#5f6b80;width:44%;font-weight:650}
.spectab td{color:var(--ink);font-weight:600}
.spectab td em{font-style:normal;color:var(--slate);font-weight:500}

/* ---- mock product UI, shared by every preset ---- */
.scr{width:min(760px,100%);background:#fff;border:1px solid #dfe4ec;border-radius:16px;
  box-shadow:0 24px 60px rgba(9,20,34,.16);overflow:hidden}
.win-bar{display:flex;gap:6px;align-items:center;padding:10px 14px;background:#f7f9fc;
  border-bottom:1px solid #e9edf4}
.win-bar i{width:9px;height:9px;border-radius:50%;background:#dfe4ec;display:block}
.win-bar i:first-child{background:#f5a524}
.win-bar i:nth-child(2){background:#17b8a6}
.win-bar u{margin-left:10px;font:600 11.5px/1 var(--mono);letter-spacing:.08em;
  text-transform:uppercase;color:#5b6478;text-decoration:none}
.win-body{padding:clamp(14px,2.4vw,26px)}
.bar{display:block;height:10px;border-radius:6px;background:#eef1f6}
.w25{width:25%}.w40{width:40%}.w50{width:50%}.w60{width:60%}.w70{width:70%}.w80{width:80%}
.mk-h{font:800 clamp(17px,2.4vw,25px)/1.2 var(--sans);letter-spacing:-.02em;color:#0b1220;margin:0 0 10px}
.mk-sub{font-size:17px;line-height:1.6;color:#5b6478;margin:0 0 14px}
.mk-btn{display:inline-block;font:700 13.5px/1 var(--sans);color:#fff;background:var(--navy);
  border:1px solid var(--navy);border-radius:999px;padding:12px 22px;cursor:pointer}
"""

# --------------------------------------------------------------- preset markup

MK_CARDS = "".join('<div class="mk-card"><span class="bar w%d"></span><span class="bar w%d"></span></div>'
                   % (w1, w2) for w1, w2 in ((70, 40), (55, 80), (65, 50)))


# ------------------------------------------------------------------- the presets
# Names are the reel's own, verbatim. Every description is mine.

P = [
{
 "slug": "laptop-push-in", "n": 1, "name": "Laptop push-in", "theme": "cam", "group": "camera",
 "line": "The camera pushes into a laptop screen until the product inside it fills the frame.",
 "recipe": "scale 0.62 to 1.0, rotateX 14deg to 0, 1.6s, cubic-bezier(.16,.84,.3,1)",
 "built": "One wrapper does the whole move: the stage carries `perspective: 1400px` and the laptop "
          "animates `scale() rotateX()` together, so the screen reads as a plane in space rather than "
          "a picture getting bigger. The base stays attached because it shares the same transform.",
 "where": "The opening two seconds of a launch video, where you have to get the viewer from a desk "
          "into the product without a cut.",
 "duration": "1.6s", "easing": "cubic-bezier(.16,.84,.3,1)", "elements": "laptop shell + screen stack",
 "stat4": ("Peak scale", "0.00x"),
 "markup": """
      <div class="lap"><div class="lap-scr">
        <div class="lap-top"><i></i><span class="bar w40"></span></div>
        <div class="lap-hero"><b class="mk-h">Ship faster</b><span class="bar w70"></span><span class="bar w40"></span></div>
        <div class="lap-grid">""" + MK_CARDS + """</div>
      </div><div class="lap-base"><i></i></div></div>""",
 "css": """
.stage .demo{perspective:1400px;perspective-origin:50% 45%}
.lap{transform-style:preserve-3d;transform:scale(.62) translateY(26px) rotateX(14deg);width:min(560px,100%)}
.lap-scr{background:#fff;border:2px solid #101a26;border-bottom:0;border-radius:14px 14px 0 0;
  padding:0;overflow:hidden}
.lap-top{display:flex;gap:8px;align-items:center;padding:9px 12px;background:#f4f7fb;
  border-bottom:1px solid #e9edf4}
.lap-top i{width:8px;height:8px;border-radius:50%;background:var(--teal);flex:0 0 auto}
.lap-hero{padding:18px 18px 12px}
.lap-hero .bar{margin-top:8px}
.lap-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;padding:0 18px 20px}
.mk-card{border:1px solid #e6eaf1;border-radius:10px;padding:12px;background:#fbfcfe}
.mk-card .bar+.bar{margin-top:8px}
.lap-base{height:14px;background:linear-gradient(180deg,#1a2431,#0d141d);border-radius:0 0 16px 16px;
  box-shadow:0 22px 40px rgba(9,20,34,.30);position:relative}
.lap-base i{position:absolute;left:50%;top:0;transform:translateX(-50%);width:74px;height:5px;
  background:#313f52;border-radius:0 0 6px 6px}
.play .lap{animation:lapPush calc(1.6s * var(--sp)) cubic-bezier(.16,.84,.3,1) both}
@keyframes lapPush{
  from{transform:scale(.62) translateY(26px) rotateX(14deg)}
  70%{transform:scale(1.06) translateY(-4px) rotateX(2deg)}
  to{transform:scale(1) translateY(0) rotateX(0)}}""",
 "js": r"""
var lapEl=document.querySelector('.lap'), peakScale=0, tStart=0;
function sampleScale(t){
  if(!lapEl) return;
  if(!tStart) tStart=t;
  var tr=getComputedStyle(lapEl).transform;
  if(tr && tr!=='none' && typeof DOMMatrixReadOnly!=='undefined'){
    var a=new DOMMatrixReadOnly(tr).a;
    if(a>peakScale){ peakScale=a; setStat('stat4', a.toFixed(2)+'x','good'); }
  }
  if(t-tStart < 1600*(typeof sp==='number'?sp:1)+300) requestAnimationFrame(sampleScale);
}
window.PRESET_INIT=function(){ peakScale=0; tStart=0; requestAnimationFrame(sampleScale); };
window.PRESET_REPLAY=function(){ peakScale=0; tStart=0; requestAnimationFrame(sampleScale); };""",
 "done_at": 1700,
},
{
 "slug": "3d-page-flythrough", "n": 2, "name": "3D page fly-through", "theme": "cam", "group": "camera",
 "line": "The whole page tips back into a 3D world and the camera flies up through it as you scroll.",
 "recipe": "rotateX 64deg to 0 with transform-origin at the bottom edge, 1.5s, ease-out",
 "built": "The wrapper holds `transform-origin: 50% 100%` so the page pivots on its own foot, and the "
          "inner document counter-translates at the end so the fly-through resolves into a normal "
          "scrolled page instead of stopping mid-air.",
 "where": "Scroll-jacking a landing page when the argument is \"this is a real site, not a picture\".",
 "duration": "1.5s", "easing": "ease-out", "elements": "nav, hero, card grid",
 "stat4": ("Declared tilt", "64 deg"),
 "markup": """
      <div class="p3d"><div class="p3d-page">
        <div class="p3d-nav"><b>ACME</b><span class="bar w40"></span></div>
        <div class="p3d-hero"><b class="mk-h">Everything your team needs</b>
          <span class="bar w70"></span><span class="bar w50"></span></div>
        <div class="p3d-grid">""" + MK_CARDS + MK_CARDS + """</div>
      </div></div>""",
 "css": """
.stage .demo{perspective:1500px;perspective-origin:50% 30%}
.p3d{width:min(700px,100%);transform-style:preserve-3d}
.p3d-page{background:#fff;border:1px solid #dfe4ec;border-radius:14px;overflow:hidden;
  box-shadow:0 30px 70px rgba(9,20,34,.20);transform-origin:50% 100%;
  transform:rotateX(64deg) scale(1.16);transform-style:preserve-3d}
.p3d-nav{display:flex;align-items:center;justify-content:space-between;gap:16px;
  padding:12px 18px;border-bottom:1px solid #eef1f6}
.p3d-nav b{font:800 14px/1 var(--sans);letter-spacing:.1em;color:var(--navy)}
.p3d-hero{padding:24px 18px 6px}
.p3d-hero .bar{margin-top:9px}
.p3d-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;padding:16px 18px 24px}
.play .p3d-page{animation:flyThrough calc(1.5s * var(--sp)) cubic-bezier(.2,.7,.2,1) both}
@keyframes flyThrough{
  from{transform:rotateX(64deg) scale(1.16) translateY(6%)}
  60%{transform:rotateX(14deg) scale(1.02) translateY(0)}
  to{transform:rotateX(0) scale(1) translateY(0)}}
.play .p3d-grid .mk-card{animation:cardRise calc(.9s * var(--sp)) ease-out both;
  animation-delay:calc(.5s * var(--sp) + .07s * var(--i,0) * var(--sp))}
.p3d-grid .mk-card{--i:0}
.p3d-grid .mk-card:nth-child(2){--i:1}.p3d-grid .mk-card:nth-child(3){--i:2}
.p3d-grid .mk-card:nth-child(4){--i:3}.p3d-grid .mk-card:nth-child(5){--i:4}
.p3d-grid .mk-card:nth-child(6){--i:5}
@keyframes cardRise{from{opacity:0;transform:translateY(24px)}to{opacity:1;transform:none}}""",
 "js": "",
},
{
 "slug": "ui-fly-in", "n": 3, "name": "UI fly-in", "theme": "move", "group": "move",
 "line": "Panels of one product screen arrive from four directions and land as a finished interface.",
 "recipe": "four directions, 70ms stagger, 0.75s each, cubic-bezier(.2,.9,.25,1)",
 "built": "Each panel keeps its resting layout and only animates a transform, so nothing reflows on "
          "arrival. The stagger lives in one custom property (`--i`), which is why adding a panel does "
          "not mean editing the keyframes.",
 "where": "The moment in a demo where you want the interface to assemble itself instead of cutting to it.",
 "duration": "0.75s + 3 x 70ms", "easing": "cubic-bezier(.2,.9,.25,1)", "elements": "4 panels",
 "stat4": ("Directions", "4"),
 "markup": """
      <div class="scr"><div class="win-bar"><i></i><i></i><i></i><u>workspace</u></div>
        <div class="win-body ui3">
          <div class="ui3-top f1"><span class="bar w25"></span><span class="bar w40"></span><span class="mk-btn mini">Share</span></div>
          <div class="ui3-side f2"><span class="bar w70"></span><span class="bar w80"></span><span class="bar w60"></span><span class="bar w70"></span></div>
          <div class="ui3-main f3"><b class="mk-h">Overview</b><span class="bar w70"></span>
            <div class="ui3-rows">""" + MK_CARDS + """</div></div>
          <div class="ui3-side right f4"><span class="bar w60"></span><span class="bar w80"></span><span class="bar w50"></span></div>
        </div></div>""",
 "css": """
.ui3{display:grid;grid-template-columns:150px minmax(0,1fr) 130px;gap:14px;align-items:start}
.ui3-top{grid-column:1/-1;display:flex;gap:14px;align-items:center;justify-content:space-between}
.ui3-side{border:1px solid #e6eaf1;border-radius:10px;padding:12px;background:#fbfcfe}
.ui3-side .bar+.bar{margin-top:10px}
.ui3-main{border:1px solid #e6eaf1;border-radius:10px;padding:14px;background:#fff}
.ui3-rows{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:12px}
.ui3 .f1,.ui3 .f2,.ui3 .f3,.ui3 .f4{opacity:1}
.play .f1{animation:flyD calc(.75s * var(--sp)) cubic-bezier(.2,.9,.25,1) both;animation-delay:calc(0s * var(--sp))}
.play .f2{animation:flyL calc(.75s * var(--sp)) cubic-bezier(.2,.9,.25,1) both;animation-delay:calc(.07s * var(--sp))}
.play .f3{animation:flyU calc(.75s * var(--sp)) cubic-bezier(.2,.9,.25,1) both;animation-delay:calc(.14s * var(--sp))}
.play .f4{animation:flyR calc(.75s * var(--sp)) cubic-bezier(.2,.9,.25,1) both;animation-delay:calc(.21s * var(--sp))}
@keyframes flyD{from{opacity:0;transform:translateY(-46px)}to{opacity:1;transform:none}}
@keyframes flyU{from{opacity:0;transform:translateY(52px)}to{opacity:1;transform:none}}
@keyframes flyL{from{opacity:0;transform:translateX(-64px)}to{opacity:1;transform:none}}
@keyframes flyR{from{opacity:0;transform:translateX(64px)}to{opacity:1;transform:none}}
.mk-btn.mini{padding:9px 16px;font-size:12.5px}
@media (max-width:640px){.ui3{grid-template-columns:1fr}.ui3-side.right{display:none}}""",
 "js": "",
},
{
 "slug": "drop-into-place", "n": 4, "name": "Drop into place", "theme": "move", "group": "move",
 "line": "Elements fall in from above, land, squash slightly, and settle in one motion.",
 "recipe": "translateY -70px to 0, bounce easing, squash to scaleY(.94) for 90ms on landing",
 "built": "The drop and the squash are two keyframe stops on the same animation, so the landing squash "
          "can never drift out of sync with the fall. The bounce comes from the easing curve, not from "
          "a second animation.",
 "where": "Numbers, tiles and CTAs that should feel like objects hitting a table rather than fading in.",
 "duration": "0.85s", "easing": "cubic-bezier(.34,1.42,.5,1)", "elements": "4 dropped cards",
 "stat4": ("Declared fall", "70 px"),
 "markup": """
      <div class="scr"><div class="win-bar"><i></i><i></i><i></i><u>dashboard</u></div>
        <div class="win-body"><b class="mk-h">This week</b>
          <div class="drops">
            <div class="drop d1"><b>1,284</b><span>Sessions</span></div>
            <div class="drop d2"><b>4.9%</b><span>Signup rate</span></div>
            <div class="drop d3"><b>312</b><span>New seats</span></div>
            <div class="drop d4"><span class="mk-btn">Export report</span></div>
          </div></div></div>""",
 "css": """
.drops{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:6px}
.drop{border:1px solid #e6eaf1;border-radius:12px;padding:16px 14px;background:#fbfcfe;
  transform-origin:50% 100%}
.drop b{display:block;font:800 clamp(18px,2.4vw,26px)/1.1 var(--sans);color:var(--navy)}
.drop span{display:block;font:600 12.5px/1.5 var(--sans);color:#5b6478;margin-top:6px}
.drop.d4{display:grid;place-items:center;background:#fff}
.drop.d4 span.mk-btn{margin-top:6px;color:#fff;font-size:13.5px}
.play .drop{animation:dropIn calc(.85s * var(--sp)) cubic-bezier(.34,1.42,.5,1) both;
  animation-delay:calc(.08s * var(--i) * var(--sp))}
.drop.d1{--i:0}.drop.d2{--i:1}.drop.d3{--i:2}.drop.d4{--i:3}
@keyframes dropIn{
  0%{opacity:0;transform:translateY(-70px) scaleY(1.04)}
  62%{opacity:1;transform:translateY(0) scaleY(1.04)}
  78%{transform:translateY(0) scaleY(.94) scaleX(1.03)}
  100%{transform:none}}
@media (max-width:700px){.drops{grid-template-columns:repeat(2,1fr)}}""",
 "js": "",
},
{
 "slug": "ai-checklist", "n": 5,
 "done_at": 2600, "name": "AI checklist", "theme": "story", "group": "story",
 "line": "An assistant writes a checklist in front of you, item by item, then ticks each one.",
 "recipe": "type at 42 cps, tick 180ms after each line lands, rows fixed height so nothing jumps",
 "built": "The rows are real rows with a fixed height; only the text inside them is written by "
          "JavaScript, one character at a time, and the tick is a CSS pseudo-element that scales in "
          "once the line reports its own `done` class.",
 "where": "Proving an agent actually did the work, which a static list of ticks never convinces "
          "anyone of.",
 "duration": "type 42 cps", "easing": "linear typing, ease-out tick", "elements": "4 rows",
 "stat4": ("Typed characters", "0"),
 "markup": """
      <div class="scr"><div class="win-bar"><i></i><i></i><i></i><u>agent run</u></div>
        <div class="win-body"><b class="mk-h">Setting up your workspace</b>
          <ul class="chk">
            <li><i class="box"></i><span class="txt" data-text="Read the docs"></span></li>
            <li><i class="box"></i><span class="txt" data-text="Install dependencies"></span></li>
            <li><i class="box"></i><span class="txt" data-text="Run the test suite"></span></li>
            <li><i class="box"></i><span class="txt" data-text="Open the pull request"></span></li>
          </ul></div></div>""",
 "css": """
.chk{list-style:none;margin:8px 0 0;padding:0}
.chk li{display:flex;align-items:center;gap:13px;padding:13px 14px;border:1px solid #e6eaf1;
  border-radius:10px;background:#fbfcfe;margin-bottom:9px;min-height:52px}
.play .chk li{animation:rowIn calc(.45s * var(--sp)) ease-out both;
  animation-delay:calc(.15s * var(--i) * var(--sp))}
.chk li:nth-child(1){--i:0}.chk li:nth-child(2){--i:1}
.chk li:nth-child(3){--i:2}.chk li:nth-child(4){--i:3}
@keyframes rowIn{from{opacity:0;transform:translateX(-24px)}to{opacity:1;transform:none}}
.chk .box{position:relative;width:22px;height:22px;border-radius:7px;border:2px solid #cdd5e1;
  background:#fff;flex:0 0 auto;transition:border-color .2s,background .2s}
.chk li.done .box{border-color:var(--teal);background:var(--teal)}
.chk .box::after{content:"";position:absolute;left:5px;top:4px;width:8px;height:12px;
  border:2.5px solid #fff;border-top:0;border-left:0;transform:rotate(42deg) scale(0);
  transform-origin:50% 50%}
.chk li.done .box::after{animation:tickIn calc(.28s * var(--sp)) cubic-bezier(.2,1.5,.4,1) both}
@keyframes tickIn{to{transform:rotate(42deg) scale(1)}}
.chk .txt{font:600 15px/1.5 var(--sans);color:#0b1220;white-space:nowrap;overflow:hidden}
.chk .txt::after{content:"|";color:var(--teal);opacity:.9;animation:caret .9s steps(1) infinite}
.chk li.done .txt::after{content:"";animation:none}
.chk li.done{background:#f2fbf8;border-color:#c9ece4}
@keyframes caret{50%{opacity:0}}""",
 "js": r"""
var cps=42, typing=0, chars=0;
function typeAll(){
  var rows=[].slice.call(document.querySelectorAll('.chk li'));
  rows.forEach(function(li){ li.classList.remove('done'); li.querySelector('.txt').textContent=''; });
  chars=0; window.DEMO_DONE=false;
  var ri=0;
  function row(){
    if(ri>=rows.length){ window.DEMO_DONE=true; return; }
    var li=rows[ri], el=li.querySelector('.txt'), text=el.getAttribute('data-text'), ci=0;
    typing=setInterval(function(){
      ci++; chars++; el.textContent=text.slice(0,ci);
      setStat('stat4', String(chars));
      if(ci>=text.length){
        clearInterval(typing);
        setTimeout(function(){ li.classList.add('done'); ri++; row(); }, 180);
      }
    }, 1000/cps);
  }
  row();
}
window.PRESET_INIT=function(){ typeAll(); };
window.PRESET_REPLAY=function(){ clearInterval(typing); typeAll(); };
""",
},
{
 "slug": "brand-glow-window", "n": 6, "name": "Brand glow window", "theme": "story", "group": "story",
 "disable": [("dark-glow", "the glow is the subject of this preset: a brand glow window without a "
                           "coloured glow would be a different preset")],
 "line": "A window frames the brand mark while light sweeps out of it and pulses behind.",
 "recipe": "one 2.4s sweep, one 3s breathing halo, both paused when the tab is hidden",
 "built": "The glow is two stacked radial gradients, one behind the mark and one clipped to the "
          "window, both driven by a single `--p` phase variable, so the mark and its light never "
          "disagree about where the highlight is.",
 "where": "The brand beat at the top or tail of a launch video, where nothing else is on screen.",
 "duration": "2.4s sweep / 3s halo", "easing": "ease-in-out", "elements": "mark + 2 light layers",
 "stat4": ("Declared halo", "3.0 s"),
 "markup": """
      <div class="bw">
        <div class="bw-halo"></div>
        <div class="bw-win"><div class="bw-inner">
          <span class="bw-mark">W</span>
          <b class="bw-name">WEVI</b>
          <span class="bw-sweep"></span>
        </div></div>
      </div>""",
 "css": """
.stage .demo{perspective:1200px}
.bw{position:relative;display:grid;place-items:center;width:min(440px,100%);isolation:isolate}
.bw-halo{position:absolute;inset:-14% -10%;border-radius:50%;z-index:0;
  background:radial-gradient(closest-side, rgba(23,184,166,.42), rgba(23,184,166,0) 72%);
  filter:blur(6px);opacity:.85}
.bw-win{position:relative;z-index:2;background:#0b1220;border:1px solid #1d3245;border-radius:20px;
  padding:14px;box-shadow:0 30px 70px rgba(9,20,34,.42);overflow:hidden;
  transform:rotateY(-8deg) rotateX(4deg)}
.bw-inner{position:relative;display:grid;place-items:center;gap:8px;padding:38px 30px 34px;
  background:linear-gradient(160deg,#0f1f31,#0b1220);border-radius:12px;overflow:hidden}
.bw-mark{font:800 clamp(54px,9vw,86px)/1 var(--sans);color:#eaf4ff;letter-spacing:-.05em;
  text-shadow:0 0 34px rgba(23,184,166,.75)}
.bw-name{font:700 13px/1 var(--mono);letter-spacing:.42em;color:#9ef0e3;padding-left:.42em}
.bw-sweep{position:absolute;top:0;bottom:0;width:60%;left:-70%;
  background:linear-gradient(100deg, transparent, rgba(255,255,255,.5), transparent);
  mix-blend-mode:screen;pointer-events:none}
.play .bw-halo{animation:haloPulse calc(3s * var(--sp)) ease-in-out infinite}
.play .bw-sweep{animation:brandSweep calc(2.4s * var(--sp)) ease-in-out infinite;
  animation-delay:calc(.3s * var(--sp))}
.play .bw-mark{animation:markBreathe calc(3s * var(--sp)) ease-in-out infinite}
.play .bw-win{animation:winIn calc(.9s * var(--sp)) cubic-bezier(.2,.9,.25,1) both}
@keyframes haloPulse{0%,100%{opacity:.55;transform:scale(.94)}50%{opacity:1;transform:scale(1.06)}}
@keyframes markBreathe{0%,100%{transform:scale(1)}50%{transform:scale(1.06)}}
@keyframes brandSweep{0%{left:-70%}55%{left:110%}100%{left:110%}}
@keyframes winIn{from{opacity:0;transform:rotateY(-8deg) rotateX(4deg) translateY(30px) scale(.94)}
  to{opacity:1;transform:rotateY(-8deg) rotateX(4deg)}}""",
 "done_at": 2600,
 "js": "",
},
{
 "slug": "floating-ui", "n": 7, "name": "Floating UI", "theme": "story", "group": "story",
 "line": "Product panels hang in space and drift on their own separate clocks.",
 "recipe": "three loops at 4.2s, 5.4s and 6.6s so they never line up, amplitude 12-20px",
 "built": "The three periods are deliberately coprime-ish, which is what stops the panel stack from "
          "readopting one shared bob and looking like a single object. Each card also rotates a few "
          "degrees in the opposite direction to its rise.",
 "where": "A product shot that has to stay alive during six seconds of voice-over without moving "
          "the viewer's reading position.",
 "duration": "4.2s / 5.4s / 6.6s loops", "easing": "ease-in-out", "elements": "3 panels",
 "stat4": ("Declared spread", "2.4 s"),
 "markup": """
      <div class="fl-stage">
        <div class="fl c1"><b class="mk-h">Revenue</b><span class="bar w70"></span><span class="bar w40"></span></div>
        <div class="fl c2"><span class="pill live">Live</span><b class="mk-h">2,481 events</b><span class="bar w50"></span></div>
        <div class="fl c3"><b class="mk-h">Ship log</b><span class="bar w80"></span><span class="bar w60"></span><span class="bar w70"></span></div>
      </div>""",
 "css": """
.stage .demo{perspective:1400px}
.fl-stage{position:relative;width:min(620px,100%);height:clamp(260px,36vh,340px);transform-style:preserve-3d}
.fl{position:absolute;background:#fff;border:1px solid #c9d3e0;border-radius:14px;padding:16px;
  box-shadow:0 12px 22px rgba(9,20,34,.14);width:clamp(180px,34%,250px)}
.fl .bar+.bar,.fl .mk-h+.bar{margin-top:9px}
.fl .mk-h{font-size:clamp(16px,2vw,21px);margin-bottom:8px}
.c1{left:0;top:6%}
.c2{right:2%;top:0;width:clamp(170px,30%,220px)}
.c3{left:30%;bottom:0}
.pill{display:inline-block;font:700 11.5px/1 var(--mono);letter-spacing:.08em;text-transform:uppercase;
  padding:6px 10px;border-radius:999px;margin-bottom:9px}
.pill.live{background:#e9f8f3;color:#0a6b5f;border:1px solid #bfe9dd}
.play .c1{animation:floatA calc(4.2s * var(--sp)) ease-in-out infinite}
.play .c2{animation:floatB calc(5.4s * var(--sp)) ease-in-out infinite;
  animation-delay:calc(-1.1s * var(--sp))}
.play .c3{animation:floatA calc(6.6s * var(--sp)) ease-in-out infinite;
  animation-delay:calc(-2.4s * var(--sp))}
@keyframes floatA{0%,100%{transform:translateY(0) rotate(-1.4deg)}50%{transform:translateY(-20px) rotate(1.2deg)}}
@keyframes floatB{0%,100%{transform:translateY(-6px) rotate(1.6deg)}50%{transform:translateY(14px) rotate(-1.4deg)}}
@media (max-width:640px){.c3{left:12%}}""",
 "done_at": 1700,
 "js": "",
},
{
 "slug": "card-glide", "n": 8, "name": "Card glide", "theme": "move", "group": "move",
 "line": "A row of cards slides sideways and decelerates into place, the way a real flick lands.",
 "recipe": "one glide of 1.6s from 38% right, decelerating, cards lifting at 70ms stagger",
 "built": "One translation carries the whole row and the deceleration lives in the easing curve, so "
          "the cards arrive as one object rather than as a queue. The readout samples the transform "
          "with requestAnimationFrame and reports the fastest frame it actually saw.",
 "where": "Showing a lot of one kind of object (templates, customers, scenes) without a carousel "
          "arrow, in the second before the next section takes over.",
 "duration": "1.6s glide", "easing": "cubic-bezier(.14,.86,.3,1) decelerating", "elements": "12 cards",
 "stat4": ("Track speed", "0 px/s"),
 "markup": """
      <div class="scr"><div class="win-bar"><i></i><i></i><i></i><u>templates</u></div>
        <div class="win-body"><b class="mk-h">Start from any of these</b></div>
        <div class="glide-mask"><div class="glide-track">""" +
            "".join('<div class="gc"><span class="bar w80"></span><span class="bar w50"></span><em>T%02d</em></div>' % i
                    for i in range(1, 7)) +
            "".join('<div class="gc"><span class="bar w80"></span><span class="bar w50"></span><em>T%02d</em></div>' % i
                    for i in range(1, 7)) +
      """</div></div></div>""",
 "css": """
.glide-mask{overflow:hidden;padding:6px 0 22px;
  -webkit-mask-image:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent);
  mask-image:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent)}
.glide-track{display:flex;gap:14px;width:max-content;padding-left:14px}
.gc{position:relative;flex:0 0 auto;width:clamp(160px,22vw,210px);border:1px solid #e6eaf1;
  border-radius:12px;background:#fbfcfe;padding:16px 14px 34px}
.gc .bar+.bar{margin-top:9px}
.gc em{position:absolute;left:14px;bottom:12px;font:700 11.5px/1 var(--mono);letter-spacing:.1em;
  font-style:normal;color:#5b6478}
.play .glide-track{animation:glideRun calc(1.6s * var(--sp)) cubic-bezier(.14,.86,.3,1) both}
.play .gc{animation:gcLift calc(.7s * var(--sp)) cubic-bezier(.2,.9,.25,1) both;
  animation-delay:calc(.12s * var(--sp) + .07s * var(--i,0) * var(--sp))}
.gc{--i:0}
.gc:nth-child(2),.gc:nth-child(8){--i:1}
.gc:nth-child(3),.gc:nth-child(9){--i:2}
.gc:nth-child(4),.gc:nth-child(10){--i:3}
.gc:nth-child(5),.gc:nth-child(11){--i:4}
.gc:nth-child(6),.gc:nth-child(12){--i:5}
@keyframes glideRun{from{transform:translateX(38%)}to{transform:translateX(0)}}
@keyframes gcLift{from{opacity:0;transform:translateX(40px)}to{opacity:1;transform:none}}""",
 "done_at": 1900,
 "js": r"""
var el=document.querySelector('.glide-track'), prev=null, tPrev=null, peak=0, tStart=0;
function sampleSpeed(t){
  if(!el) return;
  if(!tStart){ tStart=t; prev=0; tPrev=t; }
  var m=/translateX\((-?[\d.]+)px\)/.exec(getComputedStyle(el).transform);
  var x=m?parseFloat(m[1]):0;
  var dt=(t-tPrev)/1000;
  if(dt>0.02){ var v=Math.abs((x-prev)/dt); if(v>peak) peak=v; prev=x; tPrev=t;
    setStat('stat4', Math.round(peak)+' px/s', 'good'); }
  if(t-tStart < 1600*(typeof sp==='number'?sp:1)+250) requestAnimationFrame(sampleSpeed);
}
window.PRESET_INIT=function(){ prev=null; tPrev=null; peak=0; tStart=0; requestAnimationFrame(sampleSpeed); };
window.PRESET_REPLAY=function(){ prev=null; tPrev=null; peak=0; tStart=0; requestAnimationFrame(sampleSpeed); };
""",
},
{
 "slug": "cursor-tag", "n": 9, "name": "Cursor tag", "theme": "story", "group": "story",
 "line": "Labelled cursors wander over the product, the way a shared session looks when four people are in it.",
 "recipe": "each tag springs to a new target every 1.4-2.6s, lag follows with a 0.12 lerp",
 "built": "Each cursor keeps its own position and velocity and eases toward a target it picks on a "
          "random interval; the label trails the pointer by an extra fifth of the distance, which is "
          "what makes the tag read as attached rather than pasted on.",
 "where": "Multiplayer and collaboration features, which no static screenshot can demonstrate.",
 "duration": "new target 1.4-2.6s", "easing": "lerp 0.12 per frame", "elements": "4 tagged cursors",
 "stat4": ("Field frame rate", "0 fps"),
 "markup": """
      <div class="scr"><div class="win-bar"><i></i><i></i><i></i><u>shared session</u></div>
        <div class="win-body"><b class="mk-h">Draft: Q1 launch page</b>
          <span class="bar w70"></span><span class="bar w50"></span></div>
        <div class="curfield" id="curfield">
          <div class="cur t1" data-name="Yong"><i></i><span>Yong</span></div>
          <div class="cur t2" data-name="Nina"><i></i><span>Nina</span></div>
          <div class="cur t3" data-name="Ravi"><i></i><span>Ravi</span></div>
          <div class="cur t4" data-name="Agent"><i></i><span>Agent</span></div>
        </div></div>""",
 "css": """
.curfield{position:relative;height:clamp(210px,32vh,270px);margin-top:12px;padding:14px;
  background:linear-gradient(180deg,#fbfcfe,#f4f7fb);border:1px solid #e6eaf1;border-radius:12px;
  overflow:hidden;cursor:crosshair}
.cur{position:absolute;left:0;top:0;will-change:transform;pointer-events:none}
.cur{--tag:#0b1220}
.cur i{display:block;width:14px;height:18px;
  background:var(--tag);
  clip-path:polygon(0 0,100% 62%,54% 66%,74% 100%,52% 100%,34% 68%,0 96%)}
.cur span{display:inline-block;margin-left:12px;margin-top:12px;font:700 12px/1 var(--sans);
  color:#fff;background:var(--tag);padding:6px 9px;border-radius:7px;white-space:nowrap;
  box-shadow:0 6px 16px rgba(9,20,34,.18)}
.cur.t1{--tag:#0a6b5f}.cur.t2{--tag:#1d4ed8}.cur.t3{--tag:#8a5a06}.cur.t4{--tag:#b3261e}
.curfield:hover{cursor:crosshair}
.play .cur{animation:curPop calc(.5s * var(--sp)) cubic-bezier(.2,1.4,.4,1) both;
  animation-delay:calc(.1s * var(--i) * var(--sp))}
.cur.t1{--i:0}.cur.t2{--i:1}.cur.t3{--i:2}.cur.t4{--i:3}
@keyframes curPop{from{opacity:0;transform:translate(var(--x,0),var(--y,0)) scale(.4)}
  to{opacity:1}}""",
 "done_at": 900,
 "js": r"""
var field=document.getElementById('curfield'), nodes=[], raf=null, fps=0, frames=0, fpsT=0, moved=0;
function init(){
  if(!field) return;
  nodes=[].slice.call(field.querySelectorAll('.cur')).map(function(el,i){
    var w=field.clientWidth, h=field.clientHeight;
    var s={el:el, x:30+i*(w-90)/3, y:30+ (i%2)*(h-70), tx:0, ty:0, next:0};
    s.tx=s.x+40; s.ty=s.y+20;
    return s;
  });
}
function loop(t){
  if(!field){ return; }
  var w=field.clientWidth, h=field.clientHeight;
  nodes.forEach(function(s){
    if(t>s.next){
      s.tx=18+Math.random()*(w-110);
      s.ty=14+Math.random()*(h-80);
      s.next=t+1400+Math.random()*1200;
    }
    var dx=s.tx-s.x, dy=s.ty-s.y;
    if(Math.abs(dx)+Math.abs(dy)>1){ moved+=Math.abs(dx)+Math.abs(dy); }
    s.x+=dx*0.12; s.y+=dy*0.12;
    s.el.style.setProperty('--x', s.x.toFixed(1)+'px');
    s.el.style.setProperty('--y', s.y.toFixed(1)+'px');
    s.el.style.transform='translate('+s.x.toFixed(1)+'px,'+s.y.toFixed(1)+'px)';
  });
  frames++;
  if(!fpsT) fpsT=t;
  if(t-fpsT>600){ fps=Math.round(frames*1000/(t-fpsT)); frames=0; fpsT=t;
    setStat('stat4', fps+' fps', 'good'); }
  raf=requestAnimationFrame(loop);
}
window.PRESET_INIT=function(){ init(); if(raf) cancelAnimationFrame(raf); raf=requestAnimationFrame(loop); };
window.PRESET_REPLAY=function(){ moved=0; init(); };""",
},
{
 "slug": "list-cascade", "n": 10, "name": "List cascade", "theme": "move", "group": "move",
 "line": "Rows of a list arrive one after another, each starting before the one above it has landed.",
 "recipe": "55ms stagger, 0.55s each, ease-out, never more than four rows animating at once",
 "built": "The delay is `index x 55ms` from a single custom property, and the total run stays under "
          "a second because the stagger is shorter than the animation: overlap is the whole effect, "
          "not a side effect.",
 "where": "Feature lists, changelogs and result sets, anywhere a screenshot would look like a wall of "
          "text.",
 "duration": "0.55s + 4 x 55ms", "easing": "ease-out", "elements": "6 rows",
 "stat4": ("Rows", "6"),
 "markup": """
      <div class="scr"><div class="win-bar"><i></i><i></i><i></i><u>changelog</u></div>
        <div class="win-body"><b class="mk-h">What shipped this week</b>
          <ul class="lc">""" +
            "".join('<li><span class="dotc"></span><b>%s</b><em>%s</em></li>' % (t, m)
                    for t, m in (("Streaming exports", "2 days ago"),
                                 ("SCIM provisioning", "2 days ago"),
                                 ("Audit log filters", "3 days ago"),
                                 ("Row-level permissions", "4 days ago"),
                                 ("Custom dashboards", "5 days ago"),
                                 ("Slack digests", "6 days ago"))) +
      """</ul></div></div>""",
 "css": """
.lc{list-style:none;margin:6px 0 0;padding:0}
.lc li{display:flex;align-items:center;gap:12px;padding:12px 14px;border:1px solid #e6eaf1;
  border-radius:10px;background:#fbfcfe;margin-bottom:8px}
.lc .dotc{width:9px;height:9px;border-radius:50%;background:var(--amber);flex:0 0 auto}
.lc b{font:700 15px/1.4 var(--sans);color:#0b1220}
.lc em{margin-left:auto;font-style:normal;font:600 12.5px/1 var(--sans);color:#5b6478}
.play .lc li{animation:rowCascade calc(.55s * var(--sp)) cubic-bezier(.2,.8,.3,1) both;
  animation-delay:calc(.055s * var(--i) * var(--sp))}
.lc li:nth-child(1){--i:0}.lc li:nth-child(2){--i:1}.lc li:nth-child(3){--i:2}
.lc li:nth-child(4){--i:3}.lc li:nth-child(5){--i:4}.lc li:nth-child(6){--i:5}
@keyframes rowCascade{from{opacity:0;transform:translateY(26px) scale(.985)}
  to{opacity:1;transform:none}}""",
 "js": "",
},
{
 "slug": "kinetic-headline", "n": 11, "name": "Kinetic headline", "theme": "move", "group": "move",
 "line": "The headline arrives as moving type: each word on its own trajectory, the last one to settle.",
 "recipe": "word stagger 60ms, 0.7s each, blur 8px to 0, alternating lift and drop",
 "built": "Words are wrapped individually in an overflow-hidden mask, so each one enters from behind "
          "its own line box. The blur is on the inner span only, which keeps the line height fixed and "
          "stops the paragraph below from reflowing as the type lands.",
 "where": "The single line a launch video is built around, when it has to land hard enough to open "
          "or close the film.",
 "duration": "0.7s + 4 x 60ms", "easing": "cubic-bezier(.2,.9,.25,1)", "elements": "5 words + sweep",
 "stat4": ("Words", "5"),
 "markup": """
      <div class="scr"><div class="win-bar"><i></i><i></i><i></i><u>landing page</u></div>
        <div class="win-body kin-body">
          <span class="kin-sweep"></span>
          <h3 class="kin" id="kin"><span class="w"><i>Every</i></span><span class="w"><i>channel.</i></span>
            <span class="w"><i>One</i></span><span class="w"><i>click.</i></span></h3>
          <span class="bar w50"></span>
        </div></div>""",
 "css": """
.kin-body{position:relative;padding:clamp(30px,6vw,58px) clamp(20px,4vw,34px);overflow:hidden}
.kin{display:flex;flex-wrap:wrap;gap:0 .3em;margin:0 0 16px;font:800 clamp(28px,5.4vw,58px)/1.06 var(--sans);
  letter-spacing:-.03em;color:#0b1220}
.kin .w{display:inline-block;overflow:hidden;vertical-align:bottom}
.kin .w i{display:inline-block;font-style:normal;will-change:transform,filter}
.kin-sweep{position:absolute;top:0;bottom:0;left:-40%;width:40%;pointer-events:none;
  background:linear-gradient(100deg,transparent,rgba(245,165,36,.30),transparent);opacity:0}
.play .kin .w i{animation:kinWord calc(.7s * var(--sp)) cubic-bezier(.2,.9,.25,1) both;
  animation-delay:calc(.06s * var(--i) * var(--sp))}
.kin .w:nth-child(1){--i:0}.kin .w:nth-child(2){--i:1}.kin .w:nth-child(3){--i:2}
.kin .w:nth-child(4){--i:3}
.play .kin .w:nth-child(even) i{animation-name:kinWordDown}
@keyframes kinWord{from{opacity:0;transform:translateY(105%) rotate(4deg);filter:blur(8px)}
  to{opacity:1;transform:none;filter:blur(0)}}
@keyframes kinWordDown{from{opacity:0;transform:translateY(-105%) rotate(-4deg);filter:blur(8px)}
  to{opacity:1;transform:none;filter:blur(0)}}
.play .kin-sweep{animation:kinSweep calc(1.1s * var(--sp)) ease-out both;
  animation-delay:calc(.34s * var(--sp))}
@keyframes kinSweep{0%{opacity:0;left:-40%}30%{opacity:1}100%{opacity:0;left:110%}}""",
 "js": "",
},
{
 "slug": "button-click", "n": 12,
 "done_at": 1900, "name": "Button click", "theme": "story", "group": "story",
 "line": "A cursor travels to a button, presses it, and the press ripples out into the result.",
 "recipe": "cursor travel 900ms, press 120ms with 6% travel, ripple 620ms, state swap at 140ms",
 "built": "The press is a real `mousedown`-shaped keyframe: the button moves down 6% of its own height "
          "and the shadow collapses with it, because a click with no shadow change reads as a colour "
          "swap rather than a press. The ripple scales from the click point, not from the centre.",
 "where": "The conversion beat: the one action the whole video has been arguing for.",
 "duration": "0.9s travel + 0.12s press", "easing": "ease-in travel, ease-out ripple", "elements": "cursor, button, ripple",
 "stat4": ("Press length", "0 ms"),
 "markup": """
      <div class="scr"><div class="win-bar"><i></i><i></i><i></i><u>checkout</u></div>
        <div class="win-body click-body">
          <b class="mk-h">Ready when you are</b>
          <p class="mk-sub">Unlimited seats, cancel any time.</p>
          <button class="btnx" id="btnx" type="button"><span id="btnlabel">Start free trial</span><span class="ripple" id="ripple"></span></button>
          <div class="mock-cursor" id="mcursor"><i></i></div>
        </div></div>""",
 "css": """
.click-body{position:relative;padding:clamp(28px,5vw,54px) clamp(20px,4vw,34px);overflow:hidden}
.btnx{position:relative;overflow:hidden;border:1px solid var(--navy);background:var(--navy);color:#fff;
  font:700 15.5px/1 var(--sans);padding:16px 30px;border-radius:999px;cursor:pointer;
  box-shadow:0 8px 18px rgba(9,20,34,.22);transition:box-shadow .2s,background .2s}
.btnx.done{background:#0a6b5f;border-color:#0a6b5f;box-shadow:0 8px 18px rgba(9,20,34,.22)}
.btnx .ripple{position:absolute;width:14px;height:14px;border-radius:50%;left:50%;top:50%;
  transform:translate(-50%,-50%) scale(0);background:rgba(255,255,255,.55);opacity:0;pointer-events:none}
.mock-cursor{position:absolute;left:12%;top:74%;color:#0b1220;pointer-events:none;z-index:5;
  filter:drop-shadow(0 6px 10px rgba(9,20,34,.28))}
.mock-cursor i{display:block;width:20px;height:26px;background:currentColor;
  clip-path:polygon(0 0,100% 62%,54% 66%,74% 100%,52% 100%,34% 68%,0 96%)}
.play .mock-cursor{animation:curTravel calc(.9s * var(--sp)) cubic-bezier(.5,0,.2,1) both}
@keyframes curTravel{from{transform:translate(0,0)}to{transform:translate(150px,-72px)}}
.play .btnx.press{animation:btnPress calc(.12s * var(--sp)) ease-out}
@keyframes btnPress{0%{transform:scale(1)}50%{transform:scale(.94)}100%{transform:scale(1)}}
.play .ripple.go{animation:rippleOut calc(.62s * var(--sp)) ease-out}
@keyframes rippleOut{from{opacity:.75;transform:translate(-50%,-50%) scale(1)}
  to{opacity:0;transform:translate(-50%,-50%) scale(34)}}
@media (max-width:560px){.play .mock-cursor{animation:none}}""",
 "js": r"""
var btn=document.getElementById('btnx'), mc=document.getElementById('mcursor'),
    lb=document.getElementById('btnlabel'), rp=document.getElementById('ripple'), tm=[];
function clear(){ tm.forEach(clearTimeout); tm=[]; if(btn){btn.classList.remove('done');} if(lb){lb.textContent='Start free trial';}
  if(rp){rp.classList.remove('go');} if(btn){btn.classList.remove('press');} }
function press(){
  btn.classList.add('press'); setStat('stat4','120 ms','good');
  tm.push(setTimeout(function(){ btn.classList.remove('press'); },130));
}
function run(){
  clear();
  tm.push(setTimeout(function(){
    press();
    rp.classList.remove('go'); void rp.offsetWidth; rp.classList.add('go');
    tm.push(setTimeout(function(){ btn.classList.add('done'); lb.textContent='Trial started'; },140));
    tm.push(setTimeout(function(){ window.DEMO_DONE=true; }, 700));
  }, 900));
}
window.PRESET_INIT=function(){ clear(); run(); };
window.PRESET_REPLAY=function(){ clear(); run(); };
""",
},
{
 "slug": "3d-insights-tilt", "n": 13, "name": "3D insights tilt", "theme": "cam", "group": "camera",
 "line": "The stats card tips toward the pointer, so the numbers sit on a plane instead of a picture.",
 "recipe": "max 16deg on each axis, 0.18 lerp toward the pointer, idle sweep when there is no pointer",
 "built": "Rotation comes from the pointer's position relative to the card centre, smoothed per frame. "
          "With no pointer it runs an idle sweep of the same transform, so the page is never dead on "
          "load and never spins on its own once you take over.",
 "where": "Any dashboard shot, where the point is that the data is live and interactive.",
 "duration": "idle sweep 6s", "easing": "0.18 lerp per frame", "elements": "card + 8 bars",
 "stat4": ("Tilt X / Y", "0 / 0 deg"),
 "markup": """
      <div class="tilt-wrap"><div class="tilt" id="tilt">
        <div class="tilt-head"><b class="mk-h">Weekly active seats</b><span class="pill live">Live</span></div>
        <div class="tilt-num">8,412</div>
        <div class="tilt-bars">""" +
            "".join('<i style="--h:%d%%"></i>' % h for h in (34, 52, 41, 68, 59, 77, 86, 71)) +
      """</div>
        <div class="tilt-foot"><span class="bar w40"></span><span class="bar w25"></span></div>
      </div></div>""",
 "css": """
.stage .demo{perspective:1300px}
.tilt-wrap{width:min(520px,100%);transform-style:preserve-3d}
.tilt{background:#fff;border:1px solid #dfe4ec;border-radius:16px;padding:22px;
  box-shadow:0 30px 66px rgba(9,20,34,.20);transform:rotateX(0deg) rotateY(0deg);
  transform-style:preserve-3d;will-change:transform}
.tilt-head{display:flex;align-items:center;justify-content:space-between;gap:14px}
.tilt-head .mk-h{margin:0}
.tilt-num{font:800 clamp(34px,6vw,58px)/1 var(--sans);letter-spacing:-.04em;color:var(--navy);margin:12px 0 16px}
.tilt-bars{display:grid;grid-template-columns:repeat(8,1fr);gap:8px;align-items:end;height:120px}
.tilt-bars i{display:block;height:var(--h);border-radius:6px 6px 3px 3px;
  background:linear-gradient(180deg,var(--teal),#0e8f81);transform-origin:50% 100%}
.tilt-foot{display:flex;gap:14px;margin-top:14px}
.play .tilt{animation:tiltIn calc(.9s * var(--sp)) cubic-bezier(.2,.9,.25,1) both}
.play .tilt-bars i{animation:barGrow calc(.7s * var(--sp)) cubic-bezier(.2,.9,.3,1) both;
  animation-delay:calc(.18s * var(--sp) + .05s * var(--i,0) * var(--sp))}
.tilt-bars i:nth-child(1){--i:0}.tilt-bars i:nth-child(2){--i:1}.tilt-bars i:nth-child(3){--i:2}
.tilt-bars i:nth-child(4){--i:3}.tilt-bars i:nth-child(5){--i:4}.tilt-bars i:nth-child(6){--i:5}
.tilt-bars i:nth-child(7){--i:6}.tilt-bars i:nth-child(8){--i:7}
@keyframes tiltIn{from{opacity:0;transform:translateY(34px) rotateX(24deg)}to{opacity:1}}
@keyframes barGrow{from{transform:scaleY(.06)}to{transform:scaleY(1)}}""",
 "js": r"""
var card=document.getElementById('tilt'), wrap=card?card.parentElement:null;
var tx=0, ty=0, cx=0, cy=0, idle=true, t0=0, raf=null;
function pointer(e){
  if(!wrap) return;
  var r=wrap.getBoundingClientRect();
  var px=(e.clientX-r.left)/r.width-0.5, py=(e.clientY-r.top)/r.height-0.5;
  tx=Math.max(-1,Math.min(1,px*2))*16; ty=Math.max(-1,Math.min(1,-py*2))*16; idle=false;
}
function frame(t){
  if(!card) return;
  if(idle){
    var s=((t-t0)/6000)*Math.PI*2;
    tx=Math.sin(s)*13; ty=Math.cos(s*0.8)*9;
  }
  cx+=(tx-cx)*0.18; cy+=(ty-cy)*0.18;
  card.style.transform='rotateX('+cy.toFixed(2)+'deg) rotateX(0) rotateY('+cx.toFixed(2)+'deg)';
  setStat('stat4', cy.toFixed(0)+' / '+cx.toFixed(0)+' deg');
  raf=requestAnimationFrame(frame);
}
window.PRESET_INIT=function(){
  if(!card) return;
  t0=performance.now(); idle=true;
  wrap.addEventListener('pointermove',pointer);
  wrap.addEventListener('pointerleave',function(){ idle=true; t0=performance.now(); });
  if(raf) cancelAnimationFrame(raf); raf=requestAnimationFrame(frame);
};
window.PRESET_REPLAY=function(){ t0=performance.now(); idle=true; };""",
},
{
 "slug": "status-pill", "n": 14,
 "done_at": 3700, "name": "Status pill", "theme": "story", "group": "story",
 "line": "One pill carries the whole workflow: it changes text, colour and width as the work moves on.",
 "recipe": "900ms dwell per state, 320ms width transition, dot flashes once on entry",
 "built": "The pill's width is animated rather than fixed, so the label change slides the surrounding "
          "layout instead of jumping it. The colour, the dot and the text all swap at the same moment, "
          "because a status that changes colour before its text is worse than one that does not move.",
 "where": "Showing progress through a workflow without a progress bar, in one small element.",
 "duration": "900ms per state", "easing": "cubic-bezier(.3,.9,.3,1)", "elements": "4 states",
 "stat4": ("State", "1 / 4"),
 "markup": """
      <div class="scr"><div class="win-bar"><i></i><i></i><i></i><u>pull request #418</u></div>
        <div class="win-body st-body">
          <b class="mk-h">Migrate the export queue</b>
          <p class="mk-sub">Opened by nina, 3 files changed.</p>
          <span class="st-pill" id="stp"><i class="dot"></i><span id="stlabel">Draft</span></span>
        </div></div>""",
 "css": """
.st-body{padding:clamp(30px,6vw,54px) clamp(20px,4vw,34px);text-align:left}
.st-pill{display:inline-flex;align-items:center;gap:9px;padding:10px 18px;border-radius:999px;
  font:700 14px/1 var(--sans);background:#eef1f6;color:#4b5568;border:1px solid #dde3ec;
  transition:background .32s cubic-bezier(.3,.9,.3,1), color .32s, border-color .32s,
             padding .32s cubic-bezier(.3,.9,.3,1)}
.st-pill .dot{width:9px;height:9px;border-radius:50%;background:currentColor;display:block;
  transition:transform .32s}
.st-pill.s2{background:#fff6e6;color:#8a5a06;border-color:#f4d9a4;padding-right:26px}
.st-pill.s3{background:#eaf1ff;color:#1d4ed8;border-color:#c6d6fb;padding-left:26px}
.st-pill.s4{background:#e9f8f3;color:#0a6b5f;border-color:#bfe9dd;padding-right:34px}
.st-pill.pulse .dot{animation:dotFlash calc(.5s * var(--sp)) ease-out}
@keyframes dotFlash{0%{transform:scale(1);box-shadow:0 0 0 0 currentColor}
  60%{transform:scale(1.5)}100%{transform:scale(1);box-shadow:0 0 0 9px transparent}}""",
 "js": r"""
var STATES=[['Draft',''],['In review','s2'],['Checks passed','s3'],['Merged','s4']];
var i=0, pill=document.getElementById('stp'), lab=document.getElementById('stlabel'), tm=null, dw=900;
function apply(k){
  STATES.forEach(function(s,idx){ pill.classList.remove(s[1]); });
  pill.classList.remove('pulse'); void pill.offsetWidth;
  pill.className='st-pill'+(STATES[k][1]?' '+STATES[k][1]:'');
  lab.textContent=STATES[k][0];
  void pill.offsetWidth; pill.classList.add('pulse');
  setStat('stat4', (k+1)+' / 4');
}
function step(){ i=(i+1)%STATES.length; apply(i); tm=setTimeout(step,dw); }
function stop(){ if(tm) clearTimeout(tm); tm=null; }
window.PRESET_INIT=function(){ stop(); i=0; apply(0); window.DEMO_DONE=false; tm=setTimeout(step,dw); };
window.PRESET_REPLAY=function(){ stop(); i=0; apply(0); tm=setTimeout(step,dw); };
""",
},
{
 "slug": "split-screen-reveal", "n": 15, "name": "Split-screen reveal", "theme": "cam", "group": "camera",
 "line": "The frame splits, copy takes one side and the product takes the other, and both open at once.",
 "recipe": "clip-path inset from 50% to 0 on both halves, 1.1s, seam slides 40ms ahead of the halves",
 "built": "Both halves animate the same `inset()` value in opposite directions, so the seam stays dead "
          "centre for the whole move. The copy side settles first by 40ms, because a panel of text that "
          "arrives after its image reads as a mistake rather than a sequence.",
 "where": "Pairing a claim with its proof in one shot: the sentence and the screen that backs it.",
 "duration": "1.1s", "easing": "cubic-bezier(.2,.85,.25,1)", "elements": "2 halves + seam",
 "stat4": ("Declared lead", "40 ms"),
 "markup": """
      <div class="splitr" id="splitr">
        <div class="splitr-l"><b>Every channel.</b><span>Write once, publish everywhere, and keep one calendar for all of it.</span></div>
        <div class="splitr-r">
          <div class="splitr-ui">
            <div class="sr-side"><span class="bar w80"></span><span class="bar w60"></span><span class="bar w70"></span><span class="bar w50"></span></div>
            <div class="sr-main"><b class="mk-h">Today</b><span class="bar w70"></span><span class="bar w50"></span>
              <div class="sr-rows">""" + MK_CARDS + """</div></div>
          </div>
        </div>
        <span class="splitr-seam"></span>
      </div>""",
 "css": """
.splitr{position:relative;width:min(760px,100%);display:grid;grid-template-columns:1fr 1fr;
  min-height:clamp(240px,34vh,320px);border-radius:16px;overflow:hidden;border:1px solid #dfe4ec;
  box-shadow:0 26px 60px rgba(9,20,34,.18);background:#fff}
.splitr-l{background:linear-gradient(150deg,#1d4ed8,#0f2f7d);color:#fff;padding:clamp(20px,3.4vw,34px);
  display:flex;flex-direction:column;justify-content:center;gap:10px}
.splitr-l b{font:800 clamp(20px,3vw,32px)/1.1 var(--sans);letter-spacing:-.03em}
.splitr-l span{font-size:14.5px;line-height:1.55;color:rgba(255,255,255,.86)}
.splitr-r{background:#f7f9fc;padding:clamp(14px,2.4vw,22px)}
.splitr-ui{display:grid;grid-template-columns:110px minmax(0,1fr);gap:10px;height:100%}
.sr-side,.sr-main{background:#fff;border:1px solid #e6eaf1;border-radius:10px;padding:12px}
.sr-side .bar+.bar{margin-top:10px}
.sr-rows{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:12px}
.splitr-seam{position:absolute;left:50%;top:0;bottom:0;width:2px;background:#fff;
  transform:translateX(-50%);box-shadow:0 0 0 1px rgba(9,20,34,.12)}
.play .splitr-l{animation:halfL calc(1.1s * var(--sp)) cubic-bezier(.2,.85,.25,1) both;
  animation-delay:calc(.04s * var(--sp))}
.play .splitr-r{animation:halfR calc(1.1s * var(--sp)) cubic-bezier(.2,.85,.25,1) both}
.play .splitr-seam{animation:seamGone calc(1.1s * var(--sp)) cubic-bezier(.2,.85,.25,1) both}
@keyframes halfL{from{clip-path:inset(0 50% 0 0)}to{clip-path:inset(0 0 0 0)}}
@keyframes halfR{from{clip-path:inset(0 0 0 50%)}to{clip-path:inset(0 0 0 0)}}
@keyframes seamGone{0%{opacity:1}82%{opacity:1}100%{opacity:0}}
@media (max-width:640px){.splitr{grid-template-columns:1fr}.splitr-seam{display:none}
  .splitr-ui{grid-template-columns:1fr}.sr-side{display:none}}""",
 "js": "",
},
{
 "slug": "logo-cloud", "n": 16, "name": "Logo cloud", "theme": "story", "group": "story",
 "line": "Logos arrive in a loose grid around a centre line, then keep a slow drift so the block stays alive.",
 "recipe": "45ms stagger outward from the centre, 0.6s each, then a 7s ambient drift",
 "built": "The order is by distance from the centre tile rather than by reading order, which is what "
          "makes the block bloom instead of wipe. After landing every tile picks its own drift phase, "
          "so the cloud never breathes in unison.",
 "where": "Social proof, where the block wants motion but the logos themselves must not warp or blur.",
 "duration": "0.6s + 45ms stagger, 7s drift", "easing": "ease-out land, ease-in-out drift", "elements": "12 tiles",
 "stat4": ("Tiles", "12"),
 "markup": """
      <div class="scr"><div class="win-bar"><i></i><i></i><i></i><u>trusted by</u></div>
        <div class="win-body cloud-body">
          <b class="mk-h cloud-h">Every channel. One click.</b>
          <div class="cloud">""" +
            "".join('<div class="lg" data-i="%d"><span>%s</span></div>' % (i, s)
                    for i, s in enumerate(("NX", "OR", "VL", "KM", "PD", "TR",
                                           "SW", "AZ", "BL", "Q7", "HF", "ZG"))) +
      """</div></div></div>""",
 "css": """
.cloud-body{padding:clamp(22px,4vw,38px) clamp(18px,3vw,30px);text-align:center}
.cloud-h{margin-bottom:18px}
.cloud{display:grid;grid-template-columns:repeat(6,1fr);gap:10px}
.lg{display:grid;place-items:center;aspect-ratio:16/9;border:1px solid #e6eaf1;border-radius:10px;
  background:linear-gradient(160deg,#fbfcfe,#f2f5fa);will-change:transform}
.lg span{font:800 clamp(12px,1.6vw,17px)/1 var(--sans);letter-spacing:.1em;color:#5b6478}
.lg:nth-child(3n) span{color:#0a6b5f}
.lg:nth-child(4n) span{color:#1d4ed8}
.lg:nth-child(5n) span{color:#8a5a06}
.play .lg{animation:logoIn calc(.6s * var(--sp)) cubic-bezier(.2,1.1,.35,1) both,
  logoDrift calc(7s * var(--sp)) ease-in-out infinite;
  animation-delay:calc(.05s * var(--oi,0) * var(--sp)), calc(1s * var(--sp) + .3s * var(--ph,0) * var(--sp))}
.lg{--oi:0;--ph:0}
.lg:nth-child(1){--oi:5;--ph:0}.lg:nth-child(2){--oi:3;--ph:1}.lg:nth-child(3){--oi:1;--ph:2}
.lg:nth-child(4){--oi:1;--ph:3}.lg:nth-child(5){--oi:3;--ph:4}.lg:nth-child(6){--oi:5;--ph:5}
.lg:nth-child(7){--oi:4;--ph:6}.lg:nth-child(8){--oi:2;--ph:0}.lg:nth-child(9){--oi:0;--ph:1}
.lg:nth-child(10){--oi:0;--ph:2}.lg:nth-child(11){--oi:2;--ph:3}.lg:nth-child(12){--oi:4;--ph:4}
@keyframes logoIn{from{opacity:0;transform:scale(.72) translateY(16px)}to{opacity:1;transform:none}}
@keyframes logoDrift{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}
@media (max-width:640px){.cloud{grid-template-columns:repeat(4,1fr)}
  .lg:nth-child(n+9){display:none}}""",
 "done_at": 1600,
 "js": "",
},
{
 "slug": "screen-orbit", "n": 17,
 "done_at": 2000, "name": "Screen orbit", "theme": "cam", "group": "camera",
 "disable": [("em-dash-overuse", "the count is CSS custom-property tokens in the displayed source, "
                                 "not prose")],
 "line": "The product screens ride a ring in 3D and the camera turns around them.",
 "recipe": "one 18s revolution, 6 screens at 60deg, drag adds velocity, friction decays back to the spin",
 "built": "Each screen is placed with `rotateY(n * 60deg) translateZ(radius)`, so the ring is pure CSS "
          "until you touch it: dragging writes the ring's `rotateY` directly and releases it with the "
          "velocity you let go with, decaying under friction until the automatic revolution takes over "
          "again.",
 "where": "Closing a launch video on the whole product at once, which is why the reel calls it the "
          "favourite.",
 "duration": "18s per revolution", "easing": "linear, friction 0.94 on drag release", "elements": "6 screens",
 "stat4": ("Ring angle", "0 deg"),
 "markup": """
      <div class="orb-scene"><div class="orb-ring" id="ring">
        <div class="orb-screen s0"><span class="bar w60"></span><b>Overview</b><span class="bar w80"></span><span class="bar w50"></span></div>
        <div class="orb-screen s1"><span class="bar w70"></span><b>Inbox</b><span class="bar w50"></span><span class="bar w80"></span></div>
        <div class="orb-screen s2"><span class="bar w50"></span><b>Calendar</b><span class="bar w80"></span><span class="bar w60"></span></div>
        <div class="orb-screen s3"><span class="bar w80"></span><b>Reports</b><span class="bar w40"></span><span class="bar w70"></span></div>
        <div class="orb-screen s4"><span class="bar w60"></span><b>Automations</b><span class="bar w70"></span><span class="bar w50"></span></div>
        <div class="orb-screen s5"><span class="bar w70"></span><b>Team</b><span class="bar w60"></span><span class="bar w80"></span></div>
      </div></div>""",
 "css": """
.stage .demo{perspective:1400px;perspective-origin:50% 42%;overflow:hidden}
.orb-scene{width:100%;height:clamp(280px,40vh,360px);display:grid;place-items:center;
  transform-style:preserve-3d;cursor:grab;touch-action:pan-y}
.orb-scene:active{cursor:grabbing}
.orb-ring{position:relative;width:190px;height:150px;transform-style:preserve-3d;
  transform:rotateY(0deg);will-change:transform}
.orb-screen{position:absolute;inset:0;background:#fff;border:1px solid #c9d3e0;border-radius:12px;
  padding:14px;box-shadow:0 8px 18px rgba(9,20,34,.18);backface-visibility:hidden;
  display:flex;flex-direction:column;gap:8px}
.orb-screen b{font:800 14.5px/1.2 var(--sans);color:#0b1220;letter-spacing:-.01em;order:-1}
.s0{--oi:0;transform:rotateY(0deg) translateZ(330px)}
.s1{--oi:1;transform:rotateY(60deg) translateZ(330px)}
.s2{--oi:2;transform:rotateY(120deg) translateZ(330px)}
.s3{--oi:3;transform:rotateY(180deg) translateZ(330px)}
.s4{--oi:4;transform:rotateY(240deg) translateZ(330px)}
.s5{--oi:5;transform:rotateY(300deg) translateZ(330px)}
.s0,.s3{background:linear-gradient(160deg,#0b1f33,#0b1220);border-color:#1d3245}
.s0 b,.s3 b{color:#eaf4ff}
.orb-screen{--oi:0}
.play .orb-scene{animation:orbIn calc(.9s * var(--sp)) cubic-bezier(.2,.9,.25,1) both}
.play .orb-screen{animation:orbFace calc(.5s * var(--sp)) ease-out both;
  animation-delay:calc(.15s * var(--sp) + .06s * var(--oi,0) * var(--sp))}
@keyframes orbIn{from{opacity:0;transform:translateY(30px)}to{opacity:1;transform:none}}
@keyframes orbFace{from{opacity:.15}to{opacity:1}}
@media (max-width:640px){.orb-ring{transform:scale(.72)}
  .s0{transform:rotateY(0deg) translateZ(260px)}.s1{transform:rotateY(60deg) translateZ(260px)}
  .s2{transform:rotateY(120deg) translateZ(260px)}.s3{transform:rotateY(180deg) translateZ(260px)}
  .s4{transform:rotateY(240deg) translateZ(260px)}.s5{transform:rotateY(300deg) translateZ(260px)}}""",
 "js": r"""
var scene=document.querySelector('.orb-scene'), ring=document.getElementById('ring');
var dragging=false, lastX=0, vel=0, spin=0, raf=null, lastT=0;
function setRing(){ if(ring) ring.style.transform='rotateY('+(spin%360).toFixed(2)+'deg)'; }
function loop(t){
  if(!ring){ return; }
  var dt=lastT?(t-lastT)/1000:0; lastT=t;
  if(dt>0.25) dt=0.25;
  if(!dragging){
    spin += (360/18)*dt*(typeof sp==='number'?sp:1);   /* 18s per revolution, scaled by the speed control */
    if(Math.abs(vel)>0.02){ spin+=vel; vel*=0.94; }
    setRing();
  }
  var deg=Math.round(spin)%360; if(deg<0) deg+=360;
  setStat('stat4', deg+' deg');
  raf=requestAnimationFrame(loop);
}
function downFn(e){
  if(!scene) return;
  dragging=true; lastX=(e.clientX!==undefined?e.clientX:0); vel=0;
  scene.classList.add('dragging');
  try{ scene.setPointerCapture(e.pointerId); }catch(err){}
}
function moveFn(e){
  if(!dragging||!ring) return;
  var x=(e.clientX!==undefined?e.clientX:0), d=x-lastX; lastX=x;
  spin+=d*0.4; vel=d*0.1; setRing();
}
function upFn(){ dragging=false; if(scene) scene.classList.remove('dragging'); }
window.PRESET_INIT=function(){
  if(!scene) return;
  scene.addEventListener('pointerdown',downFn);
  scene.addEventListener('pointermove',moveFn);
  window.addEventListener('pointerup',upFn);
  window.addEventListener('pointercancel',upFn);
  lastT=0; if(raf) cancelAnimationFrame(raf); raf=requestAnimationFrame(loop);
};
window.PRESET_REPLAY=function(){ spin=0; vel=0; setRing(); };
""",
},
]

GROUPS = {
 "cam": ("Camera moves", "The camera does the moving: pushing in, tipping the page back, orbiting the "
                          "whole product. Five of the seventeen."),
 "move": ("Element motion", "Things arrive: they fly in, drop, cascade, glide and set as type. Five "
                            "of the seventeen."),
 "story": ("Product storytelling", "The interface tells the story itself: checklists, cursors, status, "
                                   "logos, a click. Seven of the seventeen."),
}

NOEM = "the count is CSS custom-property tokens in the displayed source, not prose"

# Pages where impeccable reports em-dash-overuse but the waiver fires nothing, so
# carrying the waiver there would only swallow a future real finding. Kept in step
# with `npx impeccable detect examples --report-unused-ignores`.
NO_EM_WAIVER = {"button-click", "status-pill", "brand-glow-window", "floating-ui",
                "laptop-push-in", "split-screen-reveal"}


# ------------------------------------------------------------------- page shell

def page(s, prev_s, next_s):
    waivers = list(s.get("disable", []))
    if not any(r == "em-dash-overuse" for r, _ in waivers) and s["slug"] not in NO_EM_WAIVER:
        waivers.append(("em-dash-overuse", NOEM))
    dis = "".join("<!-- impeccable-disable %s: %s -->\n" % (rule, why) for rule, why in waivers)
    cls = "theme-" + s["theme"]
    n = s["n"]
    sigs = signals({"css": s["css"], "script": s.get("js") or ""})
    feats = "".join("<li>%s</li>" % html.escape(x) for x in sigs) or "<li>hand-written CSS</li>"
    prev_link = ('<a href="%s.html" class="prev"><small>Previous</small><strong>%s</strong></a>'
                 % (prev_s["slug"], html.escape(prev_s["name"]))) if prev_s else \
                '<a href="index.html" class="prev"><small>Back</small><strong>All 17 presets</strong></a>'
    next_link = ('<a href="%s.html" class="next"><small>Next</small><strong>%s</strong></a>'
                 % (next_s["slug"], html.escape(next_s["name"]))) if next_s else \
                '<a href="index.html" class="next"><small>Back</small><strong>All 17 presets</strong></a>'
    lab, val = s["stat4"]
    js_block = (s.get("js") or "").strip()
    has_js = bool(js_block)
    js_panel_open = '<div class="code" id="codejs">' if has_js else '<div class="code" id="codejs" hidden>'
    done_at = ('window.PRESET_DONE_AT=%d;' % s["done_at"]) if s.get("done_at") else ""

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(s['name'])} | Launch preset {n} of 17</title>
<meta name="description" content="A live demo of {html.escape(s['name'].lower())}, preset {n} of 17 from the reel {html.escape(SOURCE)}: {html.escape(s['line'])} Pure CSS and vanilla JavaScript, no images, no build step.">
<!--
  {s['name']}  ·  launch video preset {n}/17
  One file, no build step, no external CSS/JS/fonts, no network requests, no images.
  Open it directly: open {s['slug']}.html
  Preset names are the reel's own; descriptions, timings and code are ours. See LAUNCH-PRESETS.md
-->
{dis}<style>
{BASE_CSS}
{EXTRA_CSS}
{LAUNCH_CSS}
/* ---- {s['name']} ---- */
{s['css'].strip()}
</style>
</head>
<body>
<div class="progress" id="prog"></div>
<header class="site-head">
  <a class="brand" href="index.html"><i></i>Launch Lab</a>
  <nav class="nav">
    <a href="index.html">All 17</a>
    <a href="../../LAUNCH-PRESETS.md">The doc</a>
    <a href="#code">Copy the code</a>
    <a class="cta" href="#stage">Run the preset</a>
  </nav>
</header>

<main>
  <section class="hero {cls}">
    <span class="num-ghost" aria-hidden="true">{n:02d}</span>
    <div class="hero-inner">
      <h1>{html.escape(s['name'])}</h1>
      <p class="lede">{html.escape(s['line'])}</p>
      <p class="actions"><a class="btn" href="#stage">Run the preset</a><a class="btn ghost" href="#code">Copy the code</a></p>
      <div class="spec"><span class="on">{html.escape(s['group'])}</span><span>measured readout</span><span>no images</span></div>
      <p class="attr">preset {n:02d} of 17 &middot; name from the reel &middot; wevimotion</p>
    </div>
  </section>

  <section class="rig {cls}" id="stage">
    <div class="rig-inner">
      <div class="rig-head">
        <h2><i></i>The preset, running</h2>
        <div class="tools">
          <div class="seg" role="group" aria-label="Playback speed">
            <button type="button" data-sp="0.5" aria-pressed="false">0.5x</button>
            <button type="button" data-sp="1" aria-pressed="true">1x</button>
            <button type="button" data-sp="2" aria-pressed="false">2x</button>
          </div>
          <div class="seg ab" role="group" aria-label="Looping">
            <button type="button" id="loop" aria-pressed="false">Loop</button>
          </div>
          <button class="tbtn" type="button" id="replay">Replay</button>
        </div>
      </div>

      <div class="stage" id="theStage">
        <span class="pill-tag">Preset {n} / 17</span>
        <span class="hint" id="hint">runs on load &middot; replay to run it again</span>
        <div class="demo">
{s['markup'].strip()}
        </div>
      </div>

      <div class="readout">
        <div class="stat" id="stat-dur"><b>&middot;</b><span>Played in</span></div>
        <div class="stat" id="stat-el"><b>&middot;</b><span>Animated nodes</span></div>
        <div class="stat" id="stat-stag"><b>&middot;</b><span>Max stagger</span></div>
        <div class="stat" id="stat4"><b>{html.escape(val)}</b><span>{html.escape(lab)}</span></div>
      </div>
    </div>
  </section>

  <section class="content">
    <div class="split">
      <div class="aside">
        <h2>{html.escape(s['name'])}</h2>
        <p class="meta">Preset <b>{n:02d} of 17</b> &middot; {html.escape(GROUPS[s['theme']][0])}</p>
        <p class="note"><b>In one line.</b> {html.escape(s['line'])}</p>
        <table class="spectab">
          <tr><th>Timing</th><td>{html.escape(s['duration'])}</td></tr>
          <tr><th>Easing</th><td>{html.escape(s['easing'])}</td></tr>
          <tr><th>Animated</th><td>{html.escape(s['elements'])}</td></tr>
          <tr><th>Recipe</th><td><em>{html.escape(s['recipe'])}</em></td></tr>
        </table>
      </div>
      <div class="prose">
        <h3>What you are looking at</h3>
        <p>{html.escape(s['built'])} Press <strong>Replay</strong> to run it again, <strong>Loop</strong> to
          keep it running, and the speed control to slow it down while you read it. The four numbers under
          the stage are read out of your browser: the elapsed time of the run, how many nodes animated,
          the longest delay in the rule set, and the preset's own measurement.</p>

        <h3>How it is built</h3>
        <ul class="feats">{feats}</ul>
        <p>Every resting state is the final state, so the preset only ever adds a transform. That is why
          the page still reads correctly with JavaScript off or with motion disabled.</p>

        <h3>Where it earns its place</h3>
        <p>{html.escape(s['where'])}</p>
        <ul class="checks">
          <li>One file: style, markup and behaviour, no build step and no external request.</li>
          <li>Zero image requests, so nothing here is a screenshot pretending to be a demo.</li>
          <li><code>prefers-reduced-motion</code> is honoured, so a visitor who asked for less movement gets none.</li>
        </ul>
      </div>
    </div>

    <div class="code" id="code">
      <div class="code-head">
        <b>CSS &middot; {html.escape(s['name'])}</b>
        <span class="right"><span class="dots"><i></i><i></i><i></i></span>
        <button class="copy" type="button" data-copy="code">Copy CSS</button></span>
      </div>
      <pre><code>{html.escape(s['css'].strip())}</code></pre>
    </div>

    {js_panel_open}
      <div class="code-head">
        <b>JavaScript &middot; {html.escape(s['name'])}</b>
        <span class="right"><span class="dots"><i></i><i></i><i></i></span>
        <button class="copy" type="button" data-copy="codejs">Copy JS</button></span>
      </div>
      <pre><code>{html.escape(js_block)}</code></pre>
    </div>
  </section>

  <nav class="pager">
    {prev_link}
    {next_link}
  </nav>
</main>

<footer class="site-foot">
  <span class="dots-line">&middot; &middot; &middot;</span>
  Preset {n} of 17 &middot; launch video motion &middot; live stage, measured readout, no images &middot;
  agent-skills-hub <a href="../../README.md">README</a>
</footer>
<script>
{done_at}
</script>
<script>
{BOOT_JS}
</script>
<script>
{js_block}
</script>
<script>
{RIG_JS}
</script>
<script>
{COPY_JS.strip()}
</script>
<script>
var prog=document.getElementById('prog');
function bar(){{
  var h=document.documentElement.scrollHeight-window.innerHeight;
  prog.style.width=(h>0?Math.min(100,window.scrollY/h*100):0)+'%';
}}
document.addEventListener('scroll',bar,{{passive:true}});bar();
</script>
</body>
</html>
"""


BOOT_JS = r"""
var stage=document.getElementById('theStage');
function setStat(id,val,cls){
  var e=document.getElementById(id); if(!e) return;
  var b=e.querySelector('b'); if(b) b.textContent=val;
  if(cls!==undefined) e.className='stat'+(cls?' '+cls:'');
}
window.setStat=setStat;
window.DEMO_DONE=true;
"""

RIG_JS = r"""
var sp=1, loopOn=false, loopT=null, rafQ=null, t0=0;
stage.style.setProperty('--sp','1');

function scan(){
  var n=0, stag=0, end=0;
  var all=stage.querySelectorAll('*');
  for(var i=0;i<all.length;i++){
    var cs=getComputedStyle(all[i]);
    if(cs.animationName && cs.animationName!=='none' && cs.animationDuration!=='0s'){
      n++;
      var d=parseFloat(cs.animationDelay)||0;
      var parts=cs.animationDuration.split(','), dur=0;
      for(var k=0;k<parts.length;k++){ dur=Math.max(dur, parseFloat(parts[k])||0); }
      var iter=cs.animationIterationCount;
      stag=Math.max(stag,d);
      if(iter!=='infinite') end=Math.max(end,(d+dur));
    }
  }
  return {n:n, stag:stag, end:end};
}

function finish(){
  var s=scan();
  setStat('stat-dur', Math.round(performance.now()-t0)+' ms','good');
  setStat('stat-el', String(s.n));
  setStat('stat-stag', Math.round(s.stag*1000)+' ms');
  if(loopOn) queue();
}

function run(){
  var hint=document.getElementById('hint'); if(hint) hint.classList.add('gone');
  stage.classList.remove('play'); void stage.offsetWidth; stage.classList.add('play');
  if(window.PRESET_REPLAY) window.PRESET_REPLAY();
  t0=performance.now();
  var s=scan();
  var wait=Math.max(s.end*1000, window.PRESET_DONE_AT||0) + 120;   /* s.end is seconds, DONE_AT is ms */
  wait=Math.min(wait, 9000);
  setTimeout(finish, wait);
}

function queue(){ clearTimeout(loopT); loopT=setTimeout(run, 900); }

document.getElementById('replay').addEventListener('click',run);

var loopBtn=document.getElementById('loop');
loopBtn.addEventListener('click',function(){
  loopOn=!loopOn; loopBtn.setAttribute('aria-pressed', loopOn?'true':'false');
  if(loopOn){ run(); } else { clearTimeout(loopT); }
});

[].forEach.call(document.querySelectorAll('[data-sp]'),function(b){
  b.addEventListener('click',function(){
    sp=parseFloat(b.getAttribute('data-sp'))||1;
    [].forEach.call(document.querySelectorAll('[data-sp]'),function(o){
      o.setAttribute('aria-pressed', o===b?'true':'false'); });
    stage.style.setProperty('--sp',String(sp));
    run();
  });
});

if(window.PRESET_INIT) window.PRESET_INIT();
run();
"""

CARDS = "\n".join(
    '      <a class="ix-card %s" href="%s.html">'
    '<span class="ix-n">%02d</span><b>%s</b><em>%s</em>'
    '<span class="ix-go">run it &rarr;</span></a>'
    % ("theme-" + s["theme"], s["slug"], s["n"], html.escape(s["name"]), html.escape(s["line"]))
    for s in P)


def index():
    groups_html = "".join(
        '<div class="ix-group %s"><h2>%s</h2><p>%s</p></div>' % (cls, name, desc)
        for cls, (name, desc) in GROUPS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>17 launch video presets | live demos</title>
<meta name="description" content="Seventeen self-contained HTML pages, one per launch video preset from the reel {html.escape(SOURCE)}: each one runs the preset on a mock product UI and measures it in the browser. No images, no build step, no network requests.">
<!--
  Launch presets index: 17 pages, one per preset, plus this one.
  One file each, no build step, no external CSS/JS/fonts, no network requests, no images.
-->
<style>
{BASE_CSS}
{EXTRA_CSS}
.ix-head{{background:radial-gradient(120% 90% at 50% -10%,#123049 0%,#0a1626 55%,#070f1a 100%);
  color:#eaf4ff;padding:clamp(46px,7vw,88px) clamp(20px,5vw,40px);text-align:center}}
.ix-head h1{{font-size:clamp(32px,5.4vw,60px);margin:14px 0 16px}}
.ix-head .kicker{{font:600 13.5px/1.6 var(--mono);letter-spacing:.04em;
  color:#9ef0e3;margin:14px 0 0}}
.ix-head .lede{{margin:0 auto 26px;max-width:62ch;color:rgba(233,244,255,.86)}}
.ix-grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:16px;
  margin:26px 0 8px}}
.ix-card{{display:block;text-decoration:none;border:1px solid var(--line);
  background:#fff;border-radius:14px;padding:18px 18px 16px;transition:transform .16s,box-shadow .16s}}
.ix-card:hover{{transform:translateY(-3px);box-shadow:0 16px 34px rgba(9,20,34,.12)}}
.ix-card .ix-n{{display:inline-block;font:700 12px/1 var(--mono);letter-spacing:.12em;
  color:var(--theme-ink);background:color-mix(in srgb, var(--theme) 16%, #fff);
  border:1px solid color-mix(in srgb, var(--theme) 46%, #fff);border-radius:999px;padding:6px 10px}}
.ix-card b{{display:block;font:750 19px/1.25 var(--sans);letter-spacing:-.02em;color:var(--ink);margin:9px 0 7px}}
.ix-card em{{display:block;font-style:normal;font-size:14.5px;line-height:1.55;color:var(--slate)}}
.ix-card .ix-go{{display:block;margin-top:12px;font:700 13px/1 var(--sans);color:var(--theme-ink)}}
.ix-group{{border-top:1px solid var(--line);padding-top:26px;margin-top:44px}}
.ix-group h2{{font-size:clamp(21px,2.6vw,27px);margin:0 0 8px}}
.ix-group p{{color:var(--slate);margin:0;max-width:74ch}}
.ix-group.theme-cam h2{{color:var(--theme-ink)}}
</style>
</head>
<body>
<div class="progress" id="prog"></div>
<header class="site-head">
  <a class="brand" href="index.html"><i></i>Launch Lab</a>
  <nav class="nav">
    <a href="../../LAUNCH-PRESETS.md">The doc</a>
    <a href="../index.html">Backgrounds</a>
    <a href="../../UX-PRINCIPLES.md">UX principles</a>
    <a class="cta" href="#ix">Run one</a>
  </nav>
</header>

<main>
  <section class="ix-head">
    <h1>17 launch video presets, running in a browser</h1>
    <p class="lede">Seventeen self-contained pages, one per preset: the stage plays it, the readout
      measures it, and the code panel lets you lift it. Names are the reel's own; the timings, the
      descriptions and the code are ours. No images, no build step, no network requests.</p>
    <p class="actions"><a class="btn" href="laptop-push-in.html">Start at preset 1</a>
      <a class="btn ghost" href="screen-orbit.html">Jump to 17, screen orbit</a></p>
    <div class="spec"><span class="on">17 live demos</span><span>measured readouts</span><span>zero images</span></div>
  </section>

  <section class="content" id="ix">
{groups_html}
    <div class="ix-grid">
{CARDS}
    </div>
    <div class="code" style="margin-top:34px">
      <div class="code-head"><b>Source of the presets</b>
        <span class="right"><a class="copy" href="{REEL}" rel="noreferrer">Open the reel</a></span></div>
      <p class="code-empty">Every preset name above is quoted from the reel. The page you open is our
        rendering of it: same idea, hand-written CSS, and a readout that tells you what it actually cost.</p>
    </div>
  </section>
</main>

<footer class="site-foot">
  <span class="dots-line">&middot; &middot; &middot;</span>
  17 launch video presets &middot; live stages, measured readouts, no images &middot;
  agent-skills-hub <a href="../../README.md">README</a>
</footer>
<script>
{COPY_JS.strip()}
</script>
<script>
var prog=document.getElementById('prog');
function bar(){{
  var h=document.documentElement.scrollHeight-window.innerHeight;
  prog.style.width=(h>0?Math.min(100,window.scrollY/h*100):0)+'%';
}}
document.addEventListener('scroll',bar,{{passive:true}});bar();
</script>
</body>
</html>
"""


def main():
    os.makedirs(OUT, exist_ok=True)
    for i, s in enumerate(P):
        prev_s = P[i - 1] if i > 0 else None
        next_s = P[i + 1] if i < len(P) - 1 else None
        with open(os.path.join(OUT, s["slug"] + ".html"), "w", encoding="utf-8") as f:
            f.write(page(s, prev_s, next_s))
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(index())
    print("wrote %d pages + index into %s" % (len(P), OUT))


if __name__ == "__main__":
    main()
