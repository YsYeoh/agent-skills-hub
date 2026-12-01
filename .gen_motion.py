#!/usr/bin/env python3
"""Generate examples/motion/*.html: one live demo per motion effect from
the reel "20 Motion Design Effects You Should Know (In under 20 seconds)"
by Charles Liu (@charles.unemployed).

Run from the repo root:  python3 .gen_motion.py
Output: examples/motion/index.html + 20 pages, e.g. examples/motion/zoom-through.html

Rules inherited from .gen_examples.py: one HTML file per page, no build step, no
external CSS/JS/fonts, no network requests, no images of any kind. Every page is
a real running effect: the stage plays it, the readout measures it.
"""
import os
import html
import importlib.util

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "examples", "motion")

_spec = importlib.util.spec_from_file_location("genx", os.path.join(ROOT, ".gen_examples.py"))
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
BASE_CSS = _mod.BASE_CSS
EXTRA_CSS = _mod.EXTRA_CSS
COPY_JS = _mod.COPY_JS
signals = _mod.signals

REEL = "https://www.instagram.com/reel/DgYO7KYRrdQ/"
SOURCE = "20 motion design effects you should know (Charles Liu)"

# ------------------------------------------------------------------ shared CSS

MOTION_CSS = r"""
/* ---- theme grouping, shown as a chip in the aside ---- */
.theme-trans{--theme:#17b8a6;--theme-ink:#0a6b60}
.theme-arrive{--theme:#f5a524;--theme-ink:#8a5a06}
.theme-surface{--theme:#1d4ed8;--theme-ink:#1d4ed8}
.theme-data{--theme:#e11d48;--theme-ink:#a00e34}

/* ---- hero ---- */
.hero{position:relative;min-height:min(78vh,700px);display:grid;place-items:center;
  overflow:hidden;isolation:isolate;text-align:center;
  background:radial-gradient(120% 90% at 50% -10%,#123049 0%,#0a1626 55%,#070f1a 100%);
  color:#eaf4ff}
.hero .num-ghost{position:absolute;right:-1vw;top:50%;transform:translateY(-52%);
  font:800 clamp(170px,30vw,380px)/1 var(--sans);letter-spacing:-.06em;
  color:transparent;-webkit-text-stroke:2px rgba(233,244,255,.09);z-index:0;
  pointer-events:none;user-select:none}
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
  background:#e9f8f3;color:#0a5f56;border:1px solid #a9dfd2}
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

/* ---- group accents carried into the prose ---- */
.content{--theme:#17b8a6;--theme-ink:#0a6b60}
.content.theme-arrive{--theme:#f5a524;--theme-ink:#8a5a06}
.content.theme-surface{--theme:#1d4ed8;--theme-ink:#1d4ed8}
.content.theme-data{--theme:#e11d48;--theme-ink:#a00e34}
.feats li{color:var(--theme-ink);
  background:color-mix(in srgb, var(--theme) 12%, #fff);
  border-color:color-mix(in srgb, var(--theme) 36%, #fff)}
.note{border-left-color:color-mix(in srgb, var(--theme) 55%, #fff)}

/* ---- mock product UI, shared by every effect ---- */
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
.mk-card{border:1px solid #e6eaf1;border-radius:10px;padding:12px;background:#fbfcfe}
.mk-card .bar+.bar{margin-top:8px}
"""

MK_CARDS = "".join('<div class="mk-card"><span class="bar w%d"></span><span class="bar w%d"></span></div>'
                   % (w1, w2) for w1, w2 in ((70, 40), (55, 80), (65, 50)))


def cards(n):
    return MK_CARDS * n


# ---------------------------------------------------------------- the effects
# Names are the reel's own, verbatim. Every description is mine.

P = [
{
 "slug": "zoom-through", "n": 1, "name": "Zoom through", "theme": "trans", "group": "transition",
 "line": "The front screen rips past the camera and the page behind it is already the page you land on.",
 "recipe": "scale 1 to 6.4 with an accelerating curve, opacity out at 55%, back layer 1.14 to 1",
 "built": "Two screens, one stage. The front one scales on a curve that starts slow and finishes "
          "violent (`cubic-bezier(.7,0,.84,0)`) so it reads as the camera moving rather than a div "
          "growing, and the layer underneath settles from 1.14 down to 1 at the same time, which is "
          "what sells the landing.",
 "where": "The first two seconds of a launch video, or the moment you open a project from a grid, "
          "where a cut would break continuity but a fade would waste the moment.",
 "duration": "1.5s", "easing": "cubic-bezier(.7,0,.84,0) out, cubic-bezier(.16,1,.3,1) in",
 "elements": "front screen, screen behind it",
 "stat4": ("Peak scale", "0.00x"),
 "markup": """
      <div class="zv">
        <div class="zv-b"><div class="scr"><div class="win-bar"><i></i><i></i><i></i><u>project &middot; open</u></div>
          <div class="win-body"><b class="mk-h">Meridian, case study</b><span class="bar w70"></span>
            <div class="zv-grid">""" + cards(3) + """</div></div></div></div>
        <div class="zv-f"><div class="scr"><div class="win-bar"><i></i><i></i><i></i><u>library</u></div>
          <div class="win-body"><b class="mk-h">All projects</b><span class="bar w50"></span>
            <div class="zv-grid">""" + cards(6) + """</div></div></div></div>
      </div>""",
 "css": """
.zv{position:relative;width:min(760px,100%);height:clamp(250px,44vh,380px)}
.zv-b,.zv-f{position:absolute;inset:0}
.zv-f{transform-origin:50% 46%}
.zv-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:14px}
.play .zv-f{animation:zvOut calc(1.5s * var(--sp)) cubic-bezier(.7,0,.84,0) both}
@keyframes zvOut{
  0%{transform:scale(1);opacity:1}
  55%{opacity:1}
  100%{transform:scale(6.4);opacity:0}}
.play .zv-b{animation:zvIn calc(1.5s * var(--sp)) cubic-bezier(.16,1,.3,1) both}
@keyframes zvIn{
  0%{transform:scale(1.14);opacity:.2}
  62%{opacity:1}
  100%{transform:scale(1);opacity:1}}
@media (max-width:640px){.zv-grid{grid-template-columns:repeat(2,1fr)}}""",
 "js": r"""
var zvF=document.querySelector('.zv-f'), zPeak=0, zT0=0;
function zSample(t){
  if(!zvF) return;
  if(!zT0) zT0=t;
  var m=getComputedStyle(zvF).transform;
  if(m&&m!=='none'&&typeof DOMMatrixReadOnly!=='undefined'){
    var a=new DOMMatrixReadOnly(m).a;
    if(a>zPeak){ zPeak=a; setStat('stat4', a.toFixed(2)+'x','good'); }
  }
  if(t-zT0 < 1500*(typeof sp==='number'?sp:1)+400) requestAnimationFrame(zSample);
}
window.PRESET_INIT=function(){ zPeak=0; zT0=0; requestAnimationFrame(zSample); };
window.PRESET_REPLAY=function(){ zPeak=0; zT0=0; requestAnimationFrame(zSample); };""",
 "done_at": 1700,
},
{
 "slug": "liquid-transition", "n": 3, "name": "Liquid transition", "theme": "trans", "group": "transition",
 "line": "The next screen pours in behind a rounded lip that bulges ahead of the wipe instead of cutting.",
 "recipe": "clip-path circle 0% to 160%, four stops, lip morphing border-radius 1.6s",
 "built": "The reveal is a `clip-path: circle()` grown across four stops rather than two, so the "
          "edge travels at a changing speed and reads as liquid. Underneath it a coloured lip runs the "
          "same journey with a `border-radius` that keeps changing shape, which is what stops the edge "
          "from looking like a ruled line.",
 "where": "Switching between two products, two tabs or two data sets, where a hard cut loses the "
          "thread and a fade makes both screens look washed out for half a second.",
 "duration": "1.6s", "easing": "cubic-bezier(.3,.9,.3,1)",
 "elements": "incoming screen, accent lip",
 "stat4": ("Peak radius", "0%"),
 "markup": """
      <div class="lq">
        <div class="lq-a"><div class="scr"><div class="win-bar"><i></i><i></i><i></i><u>product &middot; atlas</u></div>
          <div class="win-body"><b class="mk-h">Atlas</b><span class="bar w60"></span><span class="bar w40"></span></div></div></div>
        <div class="lq-lip" aria-hidden="true"></div>
        <div class="lq-b"><div class="scr"><div class="win-bar"><i></i><i></i><i></i><u>product &middot; beacon</u></div>
          <div class="win-body"><b class="mk-h">Beacon</b><span class="bar w70"></span><span class="bar w50"></span></div></div></div>
      </div>""",
 "css": """
.lq{position:relative;width:min(760px,100%);height:clamp(250px,44vh,380px)}
.lq-a,.lq-b,.lq-lip{position:absolute;inset:0}
.lq-b{clip-path:circle(0% at 22% 64%)}
.lq-lip{inset:auto;left:22%;top:64%;width:170px;height:170px;margin:-85px 0 0 -85px;
  background:var(--theme);opacity:.55;z-index:1}
.play .lq-b{animation:lqWipe calc(1.6s * var(--sp)) cubic-bezier(.3,.9,.3,1) both}
@keyframes lqWipe{
  0%{clip-path:circle(0% at 22% 64%)}
  35%{clip-path:circle(40% at 42% 56%)}
  70%{clip-path:circle(92% at 66% 44%)}
  100%{clip-path:circle(160% at 82% 34%)}}
.play .lq-lip{animation:lqLip calc(1.6s * var(--sp)) cubic-bezier(.3,.9,.3,1) both}
@keyframes lqLip{
  0%{left:22%;top:64%;transform:scale(.1);border-radius:50% 50% 50% 50%}
  35%{left:42%;top:56%;transform:scale(.9);
      border-radius:62% 38% 54% 46% / 44% 58% 42% 56%}
  70%{left:66%;top:44%;transform:scale(1.25);
      border-radius:38% 62% 44% 56% / 60% 40% 60% 40%}
  100%{left:82%;top:34%;transform:scale(1.5);border-radius:50%}}""",
 "js": r"""
var lqEl=document.querySelector('.lq-b'), lqPeak=0, lqT0=0;
function lqSample(t){
  if(!lqEl) return;
  if(!lqT0) lqT0=t;
  var cp=getComputedStyle(lqEl).clipPath||'';
  var m=cp.match(/circle\(([\d.]+)%/);
  if(m){
    var v=parseFloat(m[1]);
    if(v>lqPeak){ lqPeak=v; setStat('stat4', Math.round(v)+'%','good'); }
  }
  if(t-lqT0 < 1600*(typeof sp==='number'?sp:1)+400) requestAnimationFrame(lqSample);
}
window.PRESET_INIT=function(){ lqPeak=0; lqT0=0; requestAnimationFrame(lqSample); };
window.PRESET_REPLAY=function(){ lqPeak=0; lqT0=0; requestAnimationFrame(lqSample); };""",
 "done_at": 1800,
},
{
 "slug": "mask-transition", "n": 6, "name": "Mask transition", "theme": "trans", "group": "transition",
 "line": "The card you clicked grows out of its own frame until it is the page, so nothing gets replaced.",
 "recipe": "inset(30% 33% round 14px) to inset(0 0 round 0), inner content 1.12 to 1",
 "built": "One element holds both states: the project page is already there, clipped to the size of "
          "the card it sits in. Opening it is a single `clip-path: inset()` tween, and because the "
          "content scales down while the frame grows, the eye tracks one object instead of two.",
 "where": "Opening a project, an image or a row from a table, anywhere the list and the detail are "
          "the same content seen closer.",
 "duration": "1.4s", "easing": "cubic-bezier(.2,.9,.2,1)",
 "elements": "frame, inner content, gallery behind",
 "stat4": ("Frame opened", "0%"),
 "markup": """
      <div class="mg">
        <div class="mg-grid" aria-hidden="true">""" + cards(6) + """</div>
        <div class="mg-hero"><div class="scr"><div class="win-bar"><i></i><i></i><i></i><u>project &middot; full view</u></div>
          <div class="win-body"><b class="mk-h">Meridian</b><span class="bar w70"></span>
            <div class="mg-inner">""" + cards(3) + """</div></div></div></div>
      </div>""",
 "css": """
.mg{position:relative;width:min(760px,100%);height:clamp(250px,44vh,380px)}
.mg-grid{position:absolute;inset:0;display:grid;grid-template-columns:repeat(3,1fr);
  gap:12px;grid-auto-rows:min-content;align-content:start}
.mg-inner{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:14px}
.mg-hero{position:absolute;inset:0;clip-path:inset(30% 33% 30% 33% round 14px)}
.mg-hero .win-body{transform:scale(1.12);transform-origin:50% 42%}
.play .mg-hero{animation:mgOpen calc(1.4s * var(--sp)) cubic-bezier(.2,.9,.2,1) both}
@keyframes mgOpen{to{clip-path:inset(0% 0% 0% 0% round 0px)}}
.play .mg-hero .win-body{animation:mgInner calc(1.4s * var(--sp)) cubic-bezier(.2,.9,.2,1) both}
@keyframes mgInner{to{transform:scale(1)}}
.play .mg-grid{animation:mgFade calc(1.4s * var(--sp)) ease-out both}
@keyframes mgFade{to{opacity:.25}}
@media (max-width:640px){.mg-grid{grid-template-columns:repeat(2,1fr)}}""",
 "js": r"""
var mgEl=document.querySelector('.mg-hero'), mgT0=0, mgOpen=0;
function mgSample(t){
  if(!mgEl) return;
  if(!mgT0) mgT0=t;
  var cp=getComputedStyle(mgEl).clipPath||'';
  var m=cp.match(/inset\(([\d.]+)%/);
  if(m){
    var v=100-parseFloat(m[1]);
    mgOpen=v;
    setStat('stat4', Math.round(v)+'%','good');
  }
  if(t-mgT0 < 1400*(typeof sp==='number'?sp:1)+400) requestAnimationFrame(mgSample);
}
window.PRESET_INIT=function(){ mgT0=0; requestAnimationFrame(mgSample); };
window.PRESET_REPLAY=function(){ mgT0=0; mgOpen=0; requestAnimationFrame(mgSample); };""",
 "done_at": 1600,
},
{
 "slug": "shape-transition", "n": 12, "name": "Shape transition", "theme": "trans", "group": "transition",
 "line": "The spinner does not disappear: it turns into the first block of the content it was hiding.",
 "recipe": "square to star to circle to square, 8 matched points, 540deg turn, then blocks reveal",
 "built": "The morph interpolates between three polygons with the same eight points, which is the "
          "whole trick: unmatched point counts snap instead of flowing. The spinner then scales to "
          "nothing on the exact frame the first content block starts arriving, so there is never a "
          "moment where the screen holds both a loader and its result.",
 "where": "The gap between pressing submit and seeing the result, where an honest spinner says "
          "\"wait\" and this says \"the thing you asked for is being built\".",
 "duration": "1.2s morph, then 0.5s reveal", "easing": "cubic-bezier(.5,0,.5,1)",
 "elements": "loader shape, four content blocks",
 "stat4": ("Blocks shown", "0 / 4"),
 "markup": """
      <div class="st">
        <div class="st-spin" aria-hidden="true"></div>
        <div class="st-body">
          <div class="st-b"><b class="mk-h">Your report is ready</b><span class="bar w70"></span></div>
          <div class="st-b"><span class="bar w80"></span><span class="bar w50"></span></div>
          <div class="st-b"><span class="bar w60"></span><span class="bar w40"></span></div>
          <div class="st-b"><span class="mk-btn">Open the report</span></div>
        </div>
      </div>""",
 "css": """
.st{width:min(560px,100%)}
.st-spin{width:58px;height:58px;margin:0 auto 20px;background:var(--theme);
  clip-path:polygon(0% 0%,50% 0%,100% 0%,100% 50%,100% 100%,50% 100%,0% 100%,0% 50%)}
.st-body{display:grid;gap:12px}
.st-b{border:1px solid #e6eaf1;border-radius:12px;padding:15px 16px;background:#fbfcfe;opacity:1}
.play .st-spin{animation:stMorph calc(1.2s * var(--sp)) cubic-bezier(.5,0,.5,1) both}
@keyframes stMorph{
  0%{clip-path:polygon(0% 0%,50% 0%,100% 0%,100% 50%,100% 100%,50% 100%,0% 100%,0% 50%);
     border-radius:8px;transform:rotate(0) scale(1);opacity:1}
  32%{clip-path:polygon(50% 0%,64% 36%,100% 50%,64% 64%,50% 100%,36% 64%,0% 50%,36% 36%);
     border-radius:22px;transform:rotate(180deg) scale(1.06);opacity:1}
  64%{clip-path:polygon(50% 0%,85% 15%,100% 50%,85% 85%,50% 100%,15% 85%,0% 50%,15% 15%);
     border-radius:50%;transform:rotate(400deg) scale(.9);opacity:1}
  100%{clip-path:polygon(50% 0%,85% 15%,100% 50%,85% 85%,50% 100%,15% 85%,0% 50%,15% 15%);
     border-radius:50%;transform:rotate(540deg) scale(0);opacity:0}}
.play .st-b{animation:stIn calc(.5s * var(--sp)) ease-out both;
  animation-delay:calc(1s * var(--sp) + var(--i,0) * .11s * var(--sp))}
.st-b{--i:0}
.st-b:nth-child(2){--i:1}.st-b:nth-child(3){--i:2}.st-b:nth-child(4){--i:3}
@keyframes stIn{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}""",
 "js": r"""
var stB=document.querySelectorAll('.st-b');
function stCount(){
  var shown=0;
  for(var i=0;i<stB.length;i++){
    if(parseFloat(getComputedStyle(stB[i]).opacity)>.9) shown++;
  }
  setStat('stat4', shown+' / '+stB.length, shown===stB.length?'good':'');
}
var stT=null;
function stWatch(){ stCount(); stT=setTimeout(stWatch,200); }
window.PRESET_INIT=function(){ stCount(); };
window.PRESET_REPLAY=function(){ clearTimeout(stT); stCount(); stWatch(); };""",
 "done_at": 2400,
},
{
 "slug": "glitch", "n": 10, "name": "Glitch", "theme": "trans", "group": "transition",
 "line": "The channels tear apart for a beat, so the headline arrives like a signal breaking up.",
 "recipe": "two multiplied colour copies offset in steps(2), 0.5s, three passes",
 "built": "Two pseudo-elements repeat the same word in cyan and red with `mix-blend-mode: multiply`, "
          "so where they overlap the text is black again and only the offset shows as fringe. The "
          "offsets run on `steps()` easing, which is what makes it digital rather than a wobble: "
          "the channels jump, they never glide.",
 "where": "A headline for a brand that wants to read as raw or technical. One element, one moment; "
          "a whole page of this is unreadable and the reel's rule about decoration applies twice over.",
 "duration": "0.5s x 3", "easing": "steps(2, end)",
 "elements": "colour channels, tear band",
 "stat4": ("Peak offset", "0 px"),
 "markup": """
      <div class="scr"><div class="win-bar"><i></i><i></i><i></i><u>drop &middot; 001</u></div>
        <div class="win-body">
          <div class="gl" data-text="SIGNAL">SIGNAL</div>
          <span class="bar w70"></span><span class="bar w40"></span>
        </div></div>""",
 "css": """
.gl{position:relative;isolation:isolate;font:800 clamp(38px,7vw,76px)/1 var(--sans);
  letter-spacing:-.04em;color:#0b1220;margin:0 0 16px}
.gl::before,.gl::after{content:attr(data-text);position:absolute;left:0;top:0;width:100%}
.gl::before{color:#00e0ff;mix-blend-mode:multiply}
.gl::after{color:#ff2d55;mix-blend-mode:multiply}
.play .gl::before{animation:glA calc(.5s * var(--sp)) steps(2,end) 3 both}
@keyframes glA{
  0%{transform:translate(0,0)}
  20%{transform:translate(-7px,2px)}
  45%{transform:translate(5px,-3px)}
  70%{transform:translate(-3px,1px)}
  100%{transform:translate(0,0)}}
.play .gl::after{animation:glB calc(.5s * var(--sp)) steps(2,end) 3 both;
  animation-delay:calc(.05s * var(--sp))}
@keyframes glB{
  0%{transform:translate(0,0)}
  20%{transform:translate(6px,-2px)}
  45%{transform:translate(-5px,3px)}
  70%{transform:translate(4px,-1px)}
  100%{transform:translate(0,0)}}
.play .gl{animation:glTear calc(.5s * var(--sp)) steps(3,end) 3 both}
@keyframes glTear{
  0%{clip-path:inset(0 0 0 0)}
  30%{clip-path:inset(18% 0 24% 0)}
  55%{clip-path:inset(0 0 0 0)}
  80%{clip-path:inset(42% 0 6% 0)}
  100%{clip-path:inset(0 0 0 0)}}""",
 "js": r"""
var glEl=document.querySelector('.gl'), glPeak=0, glT0=0;
function glSample(t){
  if(!glEl) return;
  if(!glT0) glT0=t;
  var m=getComputedStyle(glEl,'::before').transform;
  if(m&&m!=='none'&&m!=='matrix(1, 0, 0, 1, 0, 0)'&&typeof DOMMatrixReadOnly!=='undefined'){
    var x=Math.abs(new DOMMatrixReadOnly(m).e);
    if(x>glPeak){ glPeak=x; setStat('stat4', Math.round(x)+' px','good'); }
  }
  if(t-glT0 < 500*(typeof sp==='number'?sp:1)*3+500) requestAnimationFrame(glSample);
}
window.PRESET_INIT=function(){ glPeak=0; glT0=0; requestAnimationFrame(glSample); };
window.PRESET_REPLAY=function(){ glPeak=0; glT0=0; requestAnimationFrame(glSample); };""",
 "done_at": 2100,
},
{
 "slug": "pop-in", "n": 2, "name": "Pop-in", "theme": "arrive", "group": "arrival",
 "line": "Messages arrive one at a time, each growing out of the corner it came from.",
 "recipe": "scale .62 to 1, 46ms-apart stagger at 160ms, cubic-bezier(.34,1.5,.6,1)",
 "built": "The overshoot is in the curve, not in a second animation, so a bubble cannot settle before "
          "it has finished bouncing. Every bubble keeps `transform-origin` at its own sending corner, "
          "which is why they grow from where they belong instead of inflating in the middle.",
 "where": "Live chat, activity feeds and anything appending rows. The point is that the list is still "
          "being written, so each new item has to look like it just arrived rather than like it was "
          "always there.",
 "duration": "0.46s each, 160ms apart", "easing": "cubic-bezier(.34,1.5,.6,1)",
 "elements": "four message bubbles",
 "stat4": ("Peak scale", "0.00x"),
 "markup": """
      <div class="scr"><div class="win-bar"><i></i><i></i><i></i><u>inbox</u></div>
        <div class="win-body"><div class="pop">
          <div class="msg m1"><span class="who">Rina</span>Shipping the fix now.</div>
          <div class="msg m2 me"><span class="who">You</span>Got it, I will re-test.</div>
          <div class="msg m3"><span class="who">Rina</span>Deploy finished, build 418.</div>
          <div class="msg m4 me"><span class="who">You</span>Passing here too.</div>
        </div></div></div>""",
 "css": """
.pop{display:grid;gap:12px;width:min(520px,100%);margin:0 auto}
.msg{position:relative;border:1px solid #e3e8f0;border-radius:14px 14px 14px 4px;
  background:#fbfcfe;padding:13px 16px;font-size:15.5px;color:#0b1220;
  transform-origin:0% 100%}
.msg.me{justify-self:end;border-radius:14px 14px 4px 14px;background:#eef6ff;
  border-color:#d6e6f8;transform-origin:100% 100%}
.msg .who{display:block;font:600 11.5px/1.4 var(--mono);letter-spacing:.08em;
  text-transform:uppercase;color:#5b6478;margin-bottom:5px}
.play .msg{animation:popIn calc(.46s * var(--sp)) cubic-bezier(.34,1.5,.6,1) both;
  animation-delay:calc(.1s * var(--sp) + var(--i,0) * .16s * var(--sp))}
.msg{--i:0}
.msg.m2{--i:1}.msg.m3{--i:2}.msg.m4{--i:3}
@keyframes popIn{
  0%{opacity:0;transform:scale(.62) translateY(10px)}
  60%{opacity:1}
  100%{opacity:1;transform:scale(1) translateY(0)}}""",
 "js": r"""
var popEl=document.querySelector('.msg'), pPeak=0, pT0=0;
function popSample(t){
  if(!popEl) return;
  if(!pT0) pT0=t;
  var m=getComputedStyle(popEl).transform;
  if(m&&m!=='none'&&m!=='matrix(1, 0, 0, 1, 0, 0)'&&typeof DOMMatrixReadOnly!=='undefined'){
    var d=new DOMMatrixReadOnly(m), s=Math.sqrt(d.a*d.a+d.b*d.b);
    if(s>pPeak){ pPeak=s; setStat('stat4', s.toFixed(2)+'x','good'); }
  }
  if(t-pT0 < 700*(typeof sp==='number'?sp:1)+700) requestAnimationFrame(popSample);
}
window.PRESET_INIT=function(){ pPeak=0; pT0=0; requestAnimationFrame(popSample); };
window.PRESET_REPLAY=function(){ pPeak=0; pT0=0; requestAnimationFrame(popSample); };""",
 "done_at": 1500,
},
{
 "slug": "count-up", "n": 4, "name": "Count-up", "theme": "data", "group": "data",
 "line": "The figure runs up to its value, so you watch the number arrive instead of reading it.",
 "recipe": "0 to target over 1.4s, ease-out, three cells 90ms apart",
 "built": "The counter is one `requestAnimationFrame` loop writing `textContent`, with an ease-out on "
          "the value rather than on the DOM, so the last digits land slowly where the eye is already "
          "committed. The cells themselves only animate a small arrival: the number is the motion, and "
          "a cell that also slides would be doing the same job twice.",
 "where": "Any dashboard, pricing block or end-of-year recap where a static number is a fact and a "
          "counting number is an achievement.",
 "duration": "1.4s per cell, 90ms apart", "easing": "ease-out on the value",
 "elements": "three figures, three cells",
 "stat4": ("Counted", "0 / 3"),
 "markup": """
      <div class="scr"><div class="win-bar"><i></i><i></i><i></i><u>overview</u></div>
        <div class="win-body"><b class="mk-h">This week</b>
          <div class="cu-row">
            <div class="cu"><b class="cu-n" data-to="12840">0</b><span>Sessions</span></div>
            <div class="cu"><b class="cu-n" data-to="4.9" data-dec="1" data-suffix="%">0</b><span>Signup rate</span></div>
            <div class="cu"><b class="cu-n" data-to="312">0</b><span>New seats</span></div>
          </div></div></div>""",
 "css": """
.cu-row{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:6px}
.cu{border:1px solid #e6eaf1;border-radius:12px;padding:16px 14px;background:#fbfcfe;min-width:0}
.cu-n{display:block;font:800 clamp(20px,3vw,30px)/1.1 var(--mono);letter-spacing:-.03em;
  color:var(--theme-ink);overflow-wrap:anywhere}
.cu span{display:block;font-size:14.5px;color:#5b6478;margin-top:6px}
.play .cu{animation:cuIn calc(.5s * var(--sp)) ease-out both;
  animation-delay:calc(var(--i,0) * .09s * var(--sp))}
.cu{--i:0}
.cu:nth-child(2){--i:1}.cu:nth-child(3){--i:2}
@keyframes cuIn{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
@media (max-width:560px){.cu-row{grid-template-columns:1fr}}""",
 "js": r"""
var cuNodes=document.querySelectorAll('.cu-n'), cuDone=0, cuRAF=0;
function cuRun(){
  cancelAnimationFrame(cuRAF);
  cuDone=0;
  var start=performance.now(), dur=1400*(typeof sp==='number'?sp:1);
  cuNodes.forEach(function(el){
    var to=parseFloat(el.getAttribute('data-to'))||0;
    var dec=parseInt(el.getAttribute('data-dec')||'0',10);
    var suf=el.getAttribute('data-suffix')||'';
    el.setAttribute('data-live','1');
  });
  function frame(now){
    var t=Math.min(1,(now-start)/dur);
    var e=1-Math.pow(1-t,3);           /* ease-out cubic */
    var counted=0;
    cuNodes.forEach(function(el){
      var to=parseFloat(el.getAttribute('data-to'))||0;
      var dec=parseInt(el.getAttribute('data-dec')||'0',10);
      var suf=el.getAttribute('data-suffix')||'';
      var v=to*e;
      var out=dec?v.toFixed(dec):Math.round(v).toLocaleString('en-US');
      el.textContent=out+suf;
      if(t>=1) counted++;
    });
    if(t>=1){ cuDone=counted; setStat('stat4', cuDone+' / '+cuNodes.length,'good'); }
    else { setStat('stat4', counted+' / '+cuNodes.length); }
    if(t<1) cuRAF=requestAnimationFrame(frame);
  }
  cuRAF=requestAnimationFrame(frame);
}
window.PRESET_INIT=function(){ cuRun(); };
window.PRESET_REPLAY=function(){ cuRun(); };""",
 "done_at": 2200,
},
{
 "slug": "particles", "n": 5, "name": "Particles", "theme": "surface", "group": "surface",
 "line": "A drifting field of points gives the section a surface without a single image file.",
 "recipe": "160 points, constant drift, pointer repulsion, canvas 2D at device pixel ratio",
 "built": "One canvas, one loop: every point carries its own velocity, wraps at the edge instead of "
          "bouncing, and is pushed away from the pointer inside a small radius. It is drawn at the "
          "device pixel ratio so the dots stay crisp on a phone, and the loop reads the frame interval "
          "so the readout reports the frame rate your machine is actually getting.",
 "where": "Behind a hero or an empty section where a flat colour looks unfinished but a photograph "
          "would fight the headline. The reel files it under backgrounds, and it is the one item on "
          "this list that never responds to anything you do to it.",
 "duration": "runs continuously", "easing": "linear drift, pointer repulsion at 90px",
 "elements": "160 canvas points",
 "stat4": ("Frame rate", "0 fps"),
 "markup": """
      <div class="pc-wrap">
        <canvas class="pc" id="pcv" aria-label="A drifting field of points"></canvas>
        <div class="pc-card"><b class="mk-h">Field notes</b><span class="bar w70"></span>
          <span class="bar w40"></span></div>
      </div>""",
 "css": """
.pc-wrap{position:relative;width:min(760px,100%);height:clamp(250px,46vh,380px);
  border:1px solid #dfe4ec;border-radius:16px;overflow:hidden;background:#f7f9fc}
.pc{position:absolute;inset:0;width:100%;height:100%;display:block}
.pc-card{position:absolute;left:clamp(14px,3vw,26px);bottom:clamp(14px,3vw,26px);
  width:min(300px,72%);background:#fff;border:1px solid #e3e8f0;border-radius:12px;
  padding:16px 18px}
.pc-card .bar+.bar{margin-top:9px}""",
 "js": r"""
var cv=document.getElementById('pcv'), ctx=cv?cv.getContext('2d'):null, pts=[], pRAF=0;
var pFps=0, pFrames=0, pLast=0, pStart=0, pPointer={x:-999,y:-999};
function pcSize(){
  if(!cv) return;
  var dpr=Math.min(2,window.devicePixelRatio||1);
  var r=cv.getBoundingClientRect();
  cv.width=Math.max(1,Math.round(r.width*dpr));
  cv.height=Math.max(1,Math.round(r.height*dpr));
  ctx.setTransform(dpr,0,0,dpr,0,0);
}
function pcSeed(){
  pts=[];
  var r=cv.getBoundingClientRect();
  for(var i=0;i<160;i++){
    pts.push({x:Math.random()*r.width, y:Math.random()*r.height,
              vx:(Math.random()-.5)*.42, vy:(Math.random()-.5)*.42,
              s:Math.random()<.22?2.6:1.6, a:.3+Math.random()*.5});
  }
}
function pcDraw(now){
  if(!ctx) return;
  var r=cv.getBoundingClientRect();
  var dt=pLast?Math.min(64,now-pLast):16;
  pLast=now;
  pFrames++;
  if(!pStart) pStart=now;
  if(now-pStart>700){
    pFps=Math.round(pFrames/((now-pStart)/1000));
    setStat('stat4', pFps+' fps', pFps>50?'good':'mid');
  }
  ctx.clearRect(0,0,r.width,r.height);
  for(var i=0;i<pts.length;i++){
    var p=pts[i];
    p.x+=p.vx*(dt/16); p.y+=p.vy*(dt/16);
    var dx=p.x-pPointer.x, dy=p.y-pPointer.y, d2=dx*dx+dy*dy;
    if(d2<8100 && d2>1){ var d=Math.sqrt(d2), f=(90-d)/90*1.6; p.x+=dx/d*f; p.y+=dy/d*f; }
    if(p.x<-4) p.x=r.width+4; if(p.x>r.width+4) p.x=-4;
    if(p.y<-4) p.y=r.height+4; if(p.y>r.height+4) p.y=-4;
    ctx.globalAlpha=p.a;
    ctx.fillStyle='#0b1f33';
    ctx.beginPath(); ctx.arc(p.x,p.y,p.s,0,6.283); ctx.fill();
  }
  ctx.globalAlpha=1;
  pRAF=requestAnimationFrame(pcDraw);
}
function pcStart(){
  cancelAnimationFrame(pRAF);
  if(!cv) return;
  pcSize(); pcSeed();
  pLast=0; pStart=0; pFrames=0;
  pRAF=requestAnimationFrame(pcDraw);
}
window.PRESET_INIT=function(){ pcStart(); };
window.PRESET_REPLAY=function(){ pcStart(); };
if(cv){
  cv.addEventListener('pointermove',function(e){
    var r=cv.getBoundingClientRect();
    pPointer.x=e.clientX-r.left; pPointer.y=e.clientY-r.top;
  });
  cv.addEventListener('pointerleave',function(){ pPointer.x=-999; pPointer.y=-999; });
  window.addEventListener('resize',function(){ pcSize(); });
}""",
 "done_at": 2600,
},
{
 "slug": "kinetic-type", "n": 7, "name": "Kinetic typography", "theme": "data", "group": "data",
 "line": "The headline arrives word by word, each one lifted out of the line it belongs to.",
 "recipe": "5 words, 90ms apart, 0.62s each, alternating rise and drop out of a clipped box",
 "built": "Each word sits in a wrapper with `overflow: hidden`, so the motion is a reveal rather than "
          "a move: the word is never anywhere it should not be seen. Odd words rise from below and even "
          "words drop in from above, which is the difference between a headline assembling itself and "
          "a headline fading in.",
 "where": "A single headline, once, at the top of a page. It is item seven of twenty and the reel "
          "files it under big headlines: set it on body copy and nothing can be read while it runs.",
 "duration": "0.62s each, 90ms apart", "easing": "cubic-bezier(.2,.9,.25,1)",
 "elements": "five words",
 "stat4": ("Travel per word", "0 px"),
 "markup": """
      <div class="kt-scr">
        <div class="kt"><span class="w"><i>Motion</i></span> <span class="w d"><i>that</i></span>
          <span class="w"><i>argues</i></span> <span class="w d"><i>its</i></span>
          <span class="w"><i>own</i></span> <span class="w d"><i>case</i></span></div>
        <span class="bar w60"></span><span class="bar w40"></span>
      </div>""",
 "css": """
.kt-scr{width:min(680px,100%);border:1px solid #dfe4ec;border-radius:16px;background:#fff;
  padding:clamp(24px,4vw,44px);box-shadow:0 24px 60px rgba(9,20,34,.14)}
.kt{font:800 clamp(30px,5.2vw,54px)/1.14 var(--sans);letter-spacing:-.035em;
  color:#0b1220;margin:0 0 18px;max-width:14ch}
.kt .w{display:inline-block;overflow:hidden;vertical-align:bottom;
  padding:0 .04em .08em;margin-bottom:-.08em}
.kt .w i{display:inline-block;font-style:normal}
.kt .w:not(.d) i{transform:translateY(112%)}
.kt .w.d i{transform:translateY(-112%)}
.play .kt .w i{animation:ktUp calc(.62s * var(--sp)) cubic-bezier(.2,.9,.25,1) both;
  animation-delay:calc(var(--i,0) * .09s * var(--sp))}
.kt .w{--i:0}
.kt .w:nth-child(1){--i:0}.kt .w:nth-child(2){--i:1}.kt .w:nth-child(3){--i:2}
.kt .w:nth-child(4){--i:3}.kt .w:nth-child(5){--i:4}.kt .w:nth-child(6){--i:5}
@keyframes ktUp{to{transform:translateY(0)}}""",
 "js": r"""
var ktW=document.querySelector('.kt .w i'), kPeak=0, kT0=0;
function ktSample(t){
  if(!ktW) return;
  if(!kT0) kT0=t;
  var m=getComputedStyle(ktW).transform;
  if(m&&m!=='none'&&typeof DOMMatrixReadOnly!=='undefined'){
    var y=Math.abs(new DOMMatrixReadOnly(m).f);
    if(y>kPeak){ kPeak=y; setStat('stat4', Math.round(y)+' px','good'); }
  }
  if(t-kT0 < 620*(typeof sp==='number'?sp:1)+700) requestAnimationFrame(ktSample);
}
window.PRESET_INIT=function(){ kPeak=0; kT0=0; requestAnimationFrame(ktSample); };
window.PRESET_REPLAY=function(){ kPeak=0; kT0=0; requestAnimationFrame(ktSample); };""",
 "done_at": 1700,
},
{
 "slug": "shape-morph", "n": 8, "name": "Shape morph", "theme": "arrive", "group": "arrival",
 "line": "One shape flows into the next without a cut, so a swap reads as a change, not a reload.",
 "recipe": "square to star to circle to square, 8 matched points, 3s, 180deg of rotation",
 "built": "Three polygons with identical point counts, interpolated by the browser. Match the counts "
          "and the shape flows; mismatch them and the browser snaps halfway through. The rotation runs "
          "underneath the morph so the shape is never sitting still enough for you to notice where one "
          "form ends and the next begins.",
 "where": "Swapping an icon, a state or a filter: anywhere two glyphs stand for two states of the same "
          "object and you want the visitor to keep hold of it through the change.",
 "duration": "3s loop of three morphs", "easing": "cubic-bezier(.5,0,.5,1)",
 "elements": "one shape, 8-point polygons",
 "stat4": ("Peak rotation", "0 deg"),
 "markup": """
      <div class="sm-scr">
        <div class="sm-stage"><div class="sm" aria-hidden="true"></div></div>
        <div class="sm-side">
          <span class="sm-k">source</span><b>Grid view</b>
          <span class="sm-k">becomes</span><b>List view</b>
          <span class="sm-k">same data, new shape</span>
        </div>
      </div>""",
 "css": """
.sm-scr{display:grid;grid-template-columns:1fr 1fr;gap:clamp(16px,3vw,28px);align-items:center;
  width:min(640px,100%);border:1px solid #dfe4ec;border-radius:16px;background:#fff;
  padding:clamp(18px,3vw,30px);box-shadow:0 24px 60px rgba(9,20,34,.14)}
.sm-stage{display:grid;place-items:center;min-height:190px}
.sm{width:150px;height:150px;background:var(--theme);
  clip-path:polygon(0% 0%,50% 0%,100% 0%,100% 50%,100% 100%,50% 100%,0% 100%,0% 50%)}
.play .sm{animation:smMorph calc(3s * var(--sp)) cubic-bezier(.5,0,.5,1) both}
@keyframes smMorph{
  0%{clip-path:polygon(0% 0%,50% 0%,100% 0%,100% 50%,100% 100%,50% 100%,0% 100%,0% 50%);
     transform:rotate(0);border-radius:6px}
  30%{clip-path:polygon(50% 0%,64% 36%,100% 50%,64% 64%,50% 100%,36% 64%,0% 50%,36% 36%);
     transform:rotate(60deg);border-radius:24px}
  65%{clip-path:polygon(50% 0%,85% 15%,100% 50%,85% 85%,50% 100%,15% 85%,0% 50%,15% 15%);
     transform:rotate(130deg);border-radius:50%}
  100%{clip-path:polygon(0% 0%,50% 0%,100% 0%,100% 50%,100% 100%,50% 100%,0% 100%,0% 50%);
     transform:rotate(180deg);border-radius:6px}}
.sm-side{display:grid;gap:4px}
.sm-k{font:600 11.5px/1.5 var(--mono);letter-spacing:.1em;text-transform:uppercase;
  color:#5b6478;margin-top:10px}
.sm-side b{font:700 17px/1.35 var(--sans);color:#0b1220}
@media (max-width:560px){.sm-scr{grid-template-columns:1fr}}""",
 "js": r"""
var smEl=document.querySelector('.sm'), sPeak=0, sT0=0;
function smSample(t){
  if(!smEl) return;
  if(!sT0) sT0=t;
  var m=getComputedStyle(smEl).transform;
  if(m&&m!=='none'&&m!=='matrix(1, 0, 0, 1, 0, 0)'&&typeof DOMMatrixReadOnly!=='undefined'){
    var d=new DOMMatrixReadOnly(m);
    var deg=Math.abs(Math.atan2(d.b,d.a)*180/Math.PI);
    if(deg>sPeak){ sPeak=deg; setStat('stat4', Math.round(deg)+' deg','good'); }
  }
  if(t-sT0 < 3000*(typeof sp==='number'?sp:1)+400) requestAnimationFrame(smSample);
}
window.PRESET_INIT=function(){ sPeak=0; sT0=0; requestAnimationFrame(smSample); };
window.PRESET_REPLAY=function(){ sPeak=0; sT0=0; requestAnimationFrame(smSample); };""",
 "done_at": 3300,
},
{
 "slug": "parallax", "n": 9, "name": "Parallax", "theme": "surface", "group": "surface",
 "line": "Three layers at three speeds: depth is just disagreement between them.",
 "recipe": "pointer offset multiplied by 0.18 / 0.55 / 1, clamped, spring-free linear follow",
 "built": "Nothing here is 3D: each layer is a flat div whose translate is the pointer offset times a "
          "depth factor, and the illusion is entirely in the ratios being different. The demo sweeps a "
          "virtual pointer on load so you can see it work before you touch it, and your own pointer "
          "takes over the moment you do.",
 "where": "A hero with something to look at. The reel calls it faking 3D depth, which is the honest "
          "description: it is cheaper than a scene and it never breaks the layout.",
 "duration": "follows the pointer", "easing": "linear follow, clamped to +/-34px",
 "elements": "three layers",
 "stat4": ("Peak depth", "0 px"),
 "markup": """
      <div class="px" id="pxStage">
        <div class="px-l px-back" data-depth=".18" aria-hidden="true"></div>
        <div class="px-l px-mid" data-depth=".55">""" + cards(3) + """</div>
        <div class="px-l px-front" data-depth="1">
          <div class="px-card"><b class="mk-h">Depth without 3D</b>
            <span class="bar w70"></span><span class="bar w40"></span></div>
        </div>
      </div>""",
 "css": """
.px{position:relative;width:min(720px,100%);height:clamp(250px,44vh,370px);
  border:1px solid #dfe4ec;border-radius:16px;overflow:hidden;background:#f7f9fc;
  perspective:900px}
.px-l{position:absolute;will-change:transform}
.px-back{inset:-8%;background:
  radial-gradient(circle at 20% 30%, rgba(29,78,216,.18), transparent 44%),
  radial-gradient(circle at 78% 66%, rgba(23,184,166,.18), transparent 48%),
  radial-gradient(circle at 52% 12%, rgba(245,165,36,.12), transparent 40%)}
.px-mid{left:6%;right:6%;top:14%;display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.px-front{left:8%;right:8%;bottom:9%}
.px-card{background:#fff;border:1px solid #e3e8f0;border-radius:12px;padding:16px 18px;
  max-width:340px;box-shadow:0 18px 40px rgba(9,20,34,.14)}
.px-card .bar+.bar{margin-top:9px}
@media (max-width:640px){.px-mid{grid-template-columns:repeat(2,1fr)}}""",
 "js": r"""
var pxStage=document.getElementById('pxStage'), pxLayers=pxStage?pxStage.querySelectorAll('.px-l'):[];
var pxMax=0, pxOwn=false, pxRAF=0, pxT0=0;
function pxApply(ox,oy){
  for(var i=0;i<pxLayers.length;i++){
    var d=parseFloat(pxLayers[i].getAttribute('data-depth'))||0;
    var x=Math.max(-34,Math.min(34,ox*d)), y=Math.max(-22,Math.min(22,oy*d));
    pxLayers[i].style.transform='translate3d('+x.toFixed(2)+'px,'+y.toFixed(2)+'px,0)';
    var reach=Math.sqrt(x*x+y*y);
    if(reach>pxMax){ pxMax=reach; setStat('stat4', Math.round(pxMax)+' px','good'); }
  }
}
function pxSweep(now){
  if(pxOwn){ return; }
  if(!pxT0) pxT0=now;
  var t=(now-pxT0)/2400;
  var ox=Math.sin(t*Math.PI*2)*34, oy=Math.cos(t*Math.PI*1.4)*22;
  pxApply(ox,oy);
  if(t<1) pxRAF=requestAnimationFrame(pxSweep);
}
window.PRESET_INIT=function(){
  pxOwn=false; pxMax=0; pxT0=0; cancelAnimationFrame(pxRAF); pxRAF=requestAnimationFrame(pxSweep);
};
window.PRESET_REPLAY=function(){
  pxOwn=false; pxMax=0; pxT0=0; cancelAnimationFrame(pxRAF); pxRAF=requestAnimationFrame(pxSweep);
};
if(pxStage){
  pxStage.addEventListener('pointermove',function(e){
    var r=pxStage.getBoundingClientRect();
    pxOwn=true; cancelAnimationFrame(pxRAF);
    pxApply((e.clientX-r.left-r.width/2)/r.width*68,
            (e.clientY-r.top-r.height/2)/r.height*44);
  });
  pxStage.addEventListener('pointerleave',function(){
    pxOwn=false; pxT0=0; pxRAF=requestAnimationFrame(pxSweep);
  });
}""",
 "done_at": 2700,
},
{
 "slug": "burst", "n": 11, "name": "Burst", "theme": "arrive", "group": "arrival",
 "line": "The tap pays you back: sparks fire from the exact point you pressed.",
 "recipe": "15 sparks on a 24deg fan, 700ms each, 0.05s delay per spark, cubic-bezier(.2,.8,.3,1)",
 "built": "Every spark is one div rotated to its own angle, so the fan needs no JavaScript at all: "
          "the angle lives in `--a`, and the keyframe just runs along it. The script's only job is to "
          "restart the animation on each press and count your taps, which is what the readout reports.",
 "where": "The one moment you want to reward: a send, a like, a completed step. It is a confirmation "
          "with a flourish, so the button still has to say what happened afterwards.",
 "duration": "0.7s per fire", "easing": "cubic-bezier(.2,.8,.3,1)",
 "elements": "15 sparks, button press",
 "stat4": ("Taps counted", "0"),
 "markup": """
      <div class="bu" id="bu">
        <button class="mk-btn bu-btn" type="button" id="buBtn">Tap to fire</button>
        <div class="bu-fan" aria-hidden="true">
          <i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i>
          <i></i><i></i><i></i><i></i><i></i><i></i><i></i>
        </div>
      </div>""",
 "css": """
.bu{position:relative;display:grid;place-items:center;min-height:230px;width:min(560px,100%)}
.bu-btn{position:relative;z-index:3}
.bu-fan{position:absolute;left:50%;top:50%;width:0;height:0;z-index:2}
.bu-fan i{position:absolute;left:0;top:0;width:11px;height:11px;margin:-5.5px 0 0 -5.5px;
  border-radius:50%;background:var(--theme);opacity:0;
  transform:rotate(var(--a,0deg)) translateX(10px)}
.bu-fan i:nth-child(1){--a:0deg}.bu-fan i:nth-child(2){--a:24deg}
.bu-fan i:nth-child(3){--a:48deg}.bu-fan i:nth-child(4){--a:72deg}
.bu-fan i:nth-child(5){--a:96deg}.bu-fan i:nth-child(6){--a:120deg}
.bu-fan i:nth-child(7){--a:144deg}.bu-fan i:nth-child(8){--a:168deg}
.bu-fan i:nth-child(9){--a:192deg}.bu-fan i:nth-child(10){--a:216deg}
.bu-fan i:nth-child(11){--a:240deg}.bu-fan i:nth-child(12){--a:264deg}
.bu-fan i:nth-child(13){--a:288deg}.bu-fan i:nth-child(14){--a:312deg}
.bu-fan i:nth-child(15){--a:336deg}
.bu.fire .bu-fan i{animation:buFire calc(.7s * var(--sp)) cubic-bezier(.2,.8,.3,1) both;
  animation-delay:calc(var(--k,0) * .05s * var(--sp))}
.bu-fan i{--k:0}
.bu-fan i:nth-child(odd){--k:1}
.bu-fan i:nth-child(3n){--k:2}
.bu-fan i:nth-child(4n){--k:3}
.bu-fan i:nth-child(5n){--k:4}
@keyframes buFire{
  0%{opacity:1;transform:rotate(var(--a)) translateX(14px) scale(1)}
  100%{opacity:0;transform:rotate(var(--a)) translateX(190px) scale(.3)}}
.bu.fire .bu-btn{animation:buPress calc(.26s * var(--sp)) ease-out both}
@keyframes buPress{40%{transform:scale(.94)}100%{transform:scale(1)}}""",
 "js": r"""
var bu=document.getElementById('bu'), buBtn=document.getElementById('buBtn'), buTaps=0;
function buFire(){
  if(!bu) return;
  bu.classList.remove('fire');
  void bu.offsetWidth;               /* restart the animation */
  bu.classList.add('fire');
  setStat('stat4', String(buTaps), buTaps?'good':'');
}
window.PRESET_REPLAY=function(){ buTaps=1; buFire(); };   /* the auto-run counts as one press */
if(buBtn){
  buBtn.addEventListener('pointerdown',function(){ buTaps++; buFire(); });
}""",
 "done_at": 1600,
},
{
 "slug": "typewriter", "n": 13, "name": "Typewriter", "theme": "data", "group": "data",
 "line": "Text writes itself at the speed a person could have typed it, so the answer looks live.",
 "recipe": "thinking dots for 700ms, then 42 characters a second, caret blinking on a 530ms cycle",
 "built": "One `setInterval` appending a character at a time and writing `textContent`, with the "
          "thinking phase rendered as three CSS dots so the pause is part of the design rather than a "
          "stall. The readout reports the rate the loop actually achieved, measured between the first "
          "and last character, not the rate it was asked for.",
 "where": "AI replies and terminal output, where a wall of text arriving at once looks cached and a "
          "cursor makes it look like someone is working.",
 "duration": "700ms thinking, then ~1.9s of typing", "easing": "linear at 42 characters a second",
 "elements": "text, caret, three thinking dots",
 "stat4": ("Typing speed", "0 cps"),
 "markup": """
      <div class="scr"><div class="win-bar"><i></i><i></i><i></i><u>assistant</u></div>
        <div class="win-body">
          <div class="tw think" id="twThink"><i></i><i></i><i></i></div>
          <div class="tw tw-msg" id="twMsg"><span id="twText"></span><span class="tw-caret"></span></div>
          <div class="tw tw-you">Summarise the ticket.</div>
        </div></div>""",
 "css": """
.tw{width:min(560px,100%);margin:0 0 14px}
.tw.think{display:flex;gap:7px;align-items:center;height:24px;opacity:1}
.tw.think i{width:9px;height:9px;border-radius:50%;background:#c3ccd9;display:block;
  animation:twDot calc(1.1s * var(--sp)) ease-in-out infinite}
.tw.think i:nth-child(2){animation-delay:.16s}
.tw.think i:nth-child(3){animation-delay:.32s}
@keyframes twDot{0%,60%,100%{transform:translateY(0);opacity:.5}30%{transform:translateY(-6px);opacity:1}}
.tw.think.off{display:none}
.tw-msg{border:1px solid #e3e8f0;border-radius:14px 14px 14px 4px;background:#fbfcfe;
  padding:15px 17px;font:500 16px/1.6 var(--sans);color:#0b1220;min-height:58px}
.tw-you{margin-left:auto;text-align:right;border:1px solid #d6e6f8;border-radius:14px 14px 4px 14px;
  background:#eef6ff;padding:12px 16px;font-size:15.5px;color:#0b1220;width:fit-content}
.tw-caret{display:inline-block;width:9px;height:19px;margin-left:2px;vertical-align:-3px;
  background:var(--theme-ink);animation:twBlink calc(.53s * var(--sp)) steps(1,end) infinite}
.tw-msg.done .tw-caret{display:none}
@keyframes twBlink{50%{opacity:0}}""",
 "js": r"""
var twText=document.getElementById('twText'), twThink=document.getElementById('twThink'),
    twMsg=document.getElementById('twMsg');
var TW_MSG='Reading the spec now: two blockers, one of them is a typo in the domain field.';
var twTimer=null, twTimeout=null, twStart=0;
function twRun(){
  if(!twText) return;
  /* cancel both the pending start and any running loop. The interval is created
     inside the timeout, so clearing only at call time leaves two loops alive. */
  clearTimeout(twTimeout); clearInterval(twTimer);
  twText.textContent='';
  if(twMsg) twMsg.classList.remove('done');
  if(twThink) twThink.classList.remove('off');
  twTimeout=setTimeout(function(){
    if(twThink) twThink.classList.add('off');
    var i=0; twStart=0;
    var id=setInterval(function(){
      i++;
      twText.textContent=TW_MSG.slice(0,i);
      if(i===1) twStart=performance.now();
      if(i>=TW_MSG.length){
        clearInterval(id);                 /* clear this loop, not a shared handle */
        var cps=TW_MSG.length/((performance.now()-twStart)/1000);
        setStat('stat4', Math.round(cps)+' cps','good');
        if(twMsg) twMsg.classList.add('done');
      } else {
        var live=TW_MSG.slice(1,i).length/((performance.now()-twStart)/1000);
        setStat('stat4', Math.round(live)+' cps');
      }
    }, 1000/42);
    twTimer=id;
  }, 700);
}
window.PRESET_INIT=function(){ twRun(); };
window.PRESET_REPLAY=function(){ twRun(); };""",
 "done_at": 3400,
},
{
 "slug": "motion-trail", "n": 14, "name": "Motion trail", "theme": "arrive", "group": "arrival",
 "line": "A fast thing drags its own history behind it, which is what makes it read as speed.",
 "recipe": "one dot, six ghosts, 60ms of delay each, two passes, ease-in-out",
 "built": "The trail is six copies running the same keyframes 60ms apart, so it can never disagree "
          "with the lead: they are the same animation in the past. Position animates on `left`, which "
          "is what lets the readout sample real pixels per second from `offsetLeft` instead of "
          "quoting a duration at you.",
 "where": "Anything that should feel quick: a progress indicator, a cursor, a row being filed. It is "
          "cheap, it survives on a phone, and unlike a blur it stays legible.",
 "duration": "1s per pass, two passes", "easing": "cubic-bezier(.65,0,.35,1)",
 "elements": "lead dot + six ghosts",
 "stat4": ("Peak speed", "0 px/s"),
 "markup": """
      <div class="mt">
        <span class="mt-tag">delivery</span>
        <i class="dot"></i><i class="dot g"></i><i class="dot g"></i><i class="dot g"></i>
        <i class="dot g"></i><i class="dot g"></i><i class="dot g"></i>
        <span class="mt-foot">order &rarr; packed &rarr; shipped</span>
      </div>""",
 "css": """
.mt{position:relative;width:min(720px,100%);height:170px;border:1px solid #dfe4ec;
  border-radius:16px;background:#f7f9fc;overflow:hidden;padding:16px}
.mt .dot{position:absolute;top:44%;left:0;width:26px;height:26px;margin-top:-13px;
  border-radius:50%;background:var(--theme);display:block}
.mt .g{opacity:.14}
.mt .g:nth-of-type(3){opacity:.2}.mt .g:nth-of-type(2){opacity:.28}
.play .mt .dot{animation:mtRun calc(1s * var(--sp)) cubic-bezier(.65,0,.35,1) 2 both;
  animation-delay:calc(var(--i,0) * .06s * var(--sp))}
.mt .dot{--i:0}
.mt .dot:nth-of-type(2){--i:1}.mt .dot:nth-of-type(3){--i:2}
.mt .dot:nth-of-type(4){--i:3}.mt .dot:nth-of-type(5){--i:4}
.mt .dot:nth-of-type(6){--i:5}.mt .dot:nth-of-type(7){--i:6}
@keyframes mtRun{
  0%{left:0}
  50%{left:calc(100% - 26px)}
  100%{left:0}}
.mt-tag{position:absolute;top:16px;left:18px;font:600 11.5px/1 var(--mono);letter-spacing:.1em;
  text-transform:uppercase;color:#5b6478}
.mt-foot{position:absolute;left:18px;bottom:16px;font-size:14.5px;color:#5b6478}""",
 "js": r"""
var mtLead=document.querySelector('.mt .dot'), mtPeak=0, mtT0=0, mtLastX=0, mtLastT=0;
function mtSample(t){
  if(!mtLead) return;
  if(!mtT0){ mtT0=t; mtLastT=t; mtLastX=mtLead.offsetLeft; }
  var x=mtLead.offsetLeft, dt=t-mtLastT;
  if(dt>=16){
    var v=Math.abs(x-mtLastX)/(dt/1000);
    if(v>mtPeak){ mtPeak=v; setStat('stat4', Math.round(mtPeak)+' px/s','good'); }
    mtLastX=x; mtLastT=t;
  }
  if(t-mtT0 < 2000*(typeof sp==='number'?sp:1)+500) requestAnimationFrame(mtSample);
}
window.PRESET_INIT=function(){ mtPeak=0; mtT0=0; requestAnimationFrame(mtSample); };
window.PRESET_REPLAY=function(){ mtPeak=0; mtT0=0; mtLastX=0; mtLastT=0; requestAnimationFrame(mtSample); };""",
 "done_at": 2400,
},
{
 "slug": "flip", "n": 15, "name": "Flip", "theme": "data", "group": "data",
 "line": "Two faces of one card: it turns instead of loading, so the content set feels twice as big.",
 "recipe": "rotateY 0 to 360deg with a hold at 180, 2s, backface-visibility hidden",
 "built": "One `preserve-3d` container, two faces, both `backface-hidden` and the back one pre-rotated "
          "180 degrees. The hold in the middle of the keyframe is the part that matters: a flip that "
          "passes straight through gives you no time to read the face you turned to.",
 "where": "Details behind a summary: pricing behind a feature, the back of a ticket, a metric beside "
          "its definition. The reel files it as saving space, and that is exactly the trade: the "
          "second face costs no layout at all.",
 "duration": "2s including the hold", "easing": "cubic-bezier(.45,0,.35,1)",
 "elements": "two faces of one card",
 "stat4": ("Peak rotation", "0 deg"),
 "markup": """
      <div class="fl">
        <div class="fl-in">
          <div class="fl-face front">
            <span class="fl-k">plan</span><b class="mk-h">Team</b>
            <span class="bar w70"></span><span class="bar w50"></span>
            <span class="fl-note">front: what it costs you</span>
          </div>
          <div class="fl-face back">
            <span class="fl-k">includes</span><b class="mk-h">Everything in Solo</b>
            <span class="bar w70" style="background:#1e3550"></span>
            <span class="bar w50" style="background:#1e3550"></span>
            <span class="fl-note">back: what you get</span>
          </div>
        </div>
      </div>""",
 "css": """
.fl{width:min(460px,100%);height:270px;perspective:1200px}
.fl-in{position:relative;width:100%;height:100%;transform-style:preserve-3d}
.play .fl-in{animation:flTurn calc(2s * var(--sp)) cubic-bezier(.45,0,.35,1) both}
@keyframes flTurn{
  0%{transform:rotateY(0)}
  45%{transform:rotateY(180deg)}
  58%{transform:rotateY(180deg)}
  100%{transform:rotateY(360deg)}}
.fl-face{position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden;
  border:1px solid #dfe4ec;border-radius:16px;background:#fff;padding:clamp(20px,3vw,30px);
  box-shadow:0 24px 60px rgba(9,20,34,.16)}
.fl-face.back{transform:rotateY(180deg);background:var(--navy);border-color:var(--navy);
  color:#eaf4ff}
.fl-face.back .mk-h{color:#eaf4ff}
.fl-k{display:block;font:600 11.5px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;
  color:#5b6478;margin-bottom:10px}
.fl-face.back .fl-k{color:#9db6cc}
.fl-face .bar+.bar{margin-top:10px}
.fl-note{position:absolute;left:clamp(20px,3vw,30px);bottom:clamp(18px,3vw,26px);
  font-size:14.5px;color:#5b6478}
.fl-face.back .fl-note{color:#9db6cc}""",
 "js": r"""
var flEl=document.querySelector('.fl-in'), fPeak=0, fT0=0, fPrev=null, fAcc=0;
function flSample(t){
  if(!flEl) return;
  if(!fT0) fT0=t;
  var m=getComputedStyle(flEl).transform;
  if(m&&m!=='none'&&typeof DOMMatrixReadOnly!=='undefined'){
    var d=new DOMMatrixReadOnly(m);
    var a=Math.atan2(d.b,d.a)*180/Math.PI;   /* 0..180 only: unwrap to count the full turn */
    if(fPrev===null){ fPrev=a; }
    else{
      var dl=a-fPrev;
      while(dl>180) dl-=360;
      while(dl<-180) dl+=360;
      fAcc+=Math.abs(dl); fPrev=a;
    }
    if(fAcc>fPeak){ fPeak=fAcc; setStat('stat4', Math.round(fAcc)+' deg','good'); }
  }
  if(t-fT0 < 2000*(typeof sp==='number'?sp:1)+500) requestAnimationFrame(flSample);
}
window.PRESET_INIT=function(){ fPeak=0; fT0=0; fPrev=null; fAcc=0; requestAnimationFrame(flSample); };
window.PRESET_REPLAY=function(){ fPeak=0; fT0=0; fPrev=null; fAcc=0; requestAnimationFrame(flSample); };""",
 "done_at": 2400,
},
{
 "slug": "liquid-motion", "n": 16, "name": "Liquid motion", "theme": "surface", "group": "surface",
 "line": "The fill does not fade in, it pours: the hover state arrives like liquid finding the corners.",
 "recipe": "three blobs in a blur-plus-contrast goo group, 550ms rise, auto-cycled every 1.7s",
 "built": "The merge is the standard goo trick: blur the group, then push the contrast so the blurred "
          "edges snap back to hard shapes, and overlapping circles fuse instead of overlapping. The "
          "label sits outside the goo layer, because text put through that filter stops being text.",
 "where": "Hover states on cards and buttons, where a plain background-colour transition is the "
          "default and this is the same gesture with mass in it.",
 "duration": "0.55s rise, cycling every 1.7s", "easing": "cubic-bezier(.3,.9,.3,1)",
 "elements": "three blobs, three loading dots",
 "stat4": ("Peak rise", "0 px"),
 "markup": """
      <div class="lm" id="lm">
        <div class="lm-goo" aria-hidden="true"><i class="b1"></i><i class="b2"></i><i class="b3"></i></div>
        <span class="lm-label">Hover this tile</span>
        <span class="lm-dots" aria-hidden="true"><i></i><i></i><i></i></span>
      </div>""",
 "css": """
.lm{position:relative;width:300px;height:170px;border:1px solid #dfe4ec;border-radius:16px;
  background:#fff;overflow:hidden;isolation:isolate;padding:16px}
.lm-goo{position:absolute;inset:0;background:#fff;filter:blur(9px) contrast(22)}
.lm-goo i{position:absolute;left:50%;bottom:-78px;width:86px;height:86px;margin-left:-43px;
  border-radius:50%;background:var(--navy);
  transition:transform .55s cubic-bezier(.3,.9,.3,1)}
.lm.hot .b1,.lm:hover .b1{transform:translateY(-64px)}
.lm.hot .b2,.lm:hover .b2{transform:translateY(-96px) scale(1.28)}
.lm.hot .b3,.lm:hover .b3{transform:translateY(-52px) scale(.82)}
.lm-label{position:absolute;left:0;right:0;top:18px;text-align:center;z-index:3;
  font:700 15.5px/1 var(--sans);color:var(--navy);transition:color .3s}
.lm.hot .lm-label,.lm:hover .lm-label{color:#eaf4ff}
.lm-dots{position:absolute;left:0;right:0;bottom:16px;display:flex;gap:6px;
  justify-content:center;z-index:3}
.lm-dots i{width:7px;height:7px;border-radius:50%;background:#c3ccd9;display:block;
  animation:lmDot calc(1.1s * var(--sp)) ease-in-out infinite}
.lm-dots i:nth-child(2){animation-delay:.16s}
.lm-dots i:nth-child(3){animation-delay:.32s}
@keyframes lmDot{0%,60%,100%{transform:translateY(0);opacity:.5}30%{transform:translateY(-5px);opacity:1}}""",
 "js": r"""
var lm=document.getElementById('lm'), lmT=null, lmCycle=0, lmPeak=0, lmT0=0;
function lmSample(t){
  if(!lm) return;
  if(!lmT0) lmT0=t;
  var m=getComputedStyle(lm.querySelector('.b2')).transform;
  if(m&&m!=='none'&&m!=='matrix(1, 0, 0, 1, 0, 0)'&&typeof DOMMatrixReadOnly!=='undefined'){
    var y=Math.abs(new DOMMatrixReadOnly(m).f);
    if(y>lmPeak){ lmPeak=y; setStat('stat4', Math.round(y)+' px','good'); }
  }
  if(t-lmT0 < 4200) requestAnimationFrame(lmSample);
}
function lmAuto(){
  if(!lm) return;
  lmCycle++;
  lm.classList.toggle('hot', lmCycle%2===1);
  lmT=setTimeout(lmAuto,1700);
}
window.PRESET_INIT=function(){ lmPeak=0; lmT0=0; requestAnimationFrame(lmSample); clearTimeout(lmT); lmAuto(); };
window.PRESET_REPLAY=function(){ lmPeak=0; lmT0=0; lmCycle=0; clearTimeout(lmT);
  lm.classList.remove('hot'); requestAnimationFrame(lmSample); lmAuto(); };""",
 "done_at": 4400,
},
{
 "slug": "line-draw", "n": 17, "name": "Line draw", "theme": "data", "group": "data",
 "line": "The chart draws itself, so the trend is narrated instead of presented.",
 "recipe": "path walked by arc length over 2s, head dot riding the front, area fill following",
 "built": "The line is not a stroke being stretched, it is the path walked point by point in the "
          "canvas, which keeps the head dot exactly on the end of what has been drawn so far and lets "
          "the filled area follow the same progress. Everything else on the card is normal DOM text, "
          "because numbers drawn into a canvas are images of numbers.",
 "where": "Any figure where the direction matters more than the value: growth, drop-off, a trend "
          "against a target. One chart, once, at the moment the number is introduced.",
 "duration": "2s draw", "easing": "ease-in-out along the path",
 "elements": "polyline, area fill, head dot",
 "stat4": ("Drawn", "0%"),
 "markup": """
      <div class="ld">
        <div class="ld-head"><b class="mk-h">Weekly active</b>
          <span class="ld-chip">+41% over seven weeks</span></div>
        <div class="ld-plot"><canvas id="ldc" aria-label="A line chart drawing itself"></canvas></div>
        <div class="ld-axis"><span>wk 1</span><span>wk 4</span><span>wk 7</span></div>
      </div>""",
 "css": """
.ld{width:min(660px,100%);border:1px solid #dfe4ec;border-radius:16px;background:#fff;
  padding:clamp(18px,3vw,26px);box-shadow:0 24px 60px rgba(9,20,34,.14)}
.ld-head{display:flex;gap:14px;align-items:baseline;justify-content:space-between;
  flex-wrap:wrap;margin-bottom:6px}
.ld-head .mk-h{margin:0}
.ld-chip{font:600 12.5px/1 var(--mono);letter-spacing:.05em;color:var(--theme-ink);
  background:color-mix(in srgb, var(--theme) 14%, #fff);
  border:1px solid color-mix(in srgb, var(--theme) 40%, #fff);
  border-radius:999px;padding:7px 11px}
.ld-plot{position:relative;height:clamp(180px,30vh,250px);margin-top:8px}
.ld-plot canvas{position:absolute;inset:0;width:100%;height:100%;display:block}
.ld-axis{display:flex;justify-content:space-between;font:600 12px/1 var(--mono);
  letter-spacing:.06em;text-transform:uppercase;color:#5b6478;padding-top:10px;
  border-top:1px solid #eef1f6}
.play .ld{animation:ldIn calc(.5s * var(--sp)) ease-out both}
@keyframes ldIn{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}""",
 "js": r"""
var ldc=document.getElementById('ldc'), lctx=ldc?ldc.getContext('2d'):null;
var LD_DATA=[9,14,12,21,26,24,38];
var ldRAF=0;
function ldSize(){
  if(!ldc) return null;
  var dpr=Math.min(2,window.devicePixelRatio||1);
  var r=ldc.getBoundingClientRect();
  ldc.width=Math.max(1,Math.round(r.width*dpr));
  ldc.height=Math.max(1,Math.round(r.height*dpr));
  lctx.setTransform(dpr,0,0,dpr,0,0);
  return r;
}
function ldPoints(r){
  var padL=8, padR=10, padT=18, padB=16;
  var w=r.width-padL-padR, h=r.height-padT-padB;
  var max=Math.max.apply(null,LD_DATA), min=Math.min.apply(null,LD_DATA);
  var span=(max-min)||1, pts=[];
  for(var i=0;i<LD_DATA.length;i++){
    pts.push({x:padL+w*(i/(LD_DATA.length-1)),
              y:padT+h-(LD_DATA[i]-min)/span*h*0.86});
  }
  return pts;
}
function ldFrame(now){
  if(!lctx) return;
  var r=ldSize(); if(!r) return;
  var pts=ldPoints(r);
  var total=0, segs=[];
  for(var i=1;i<pts.length;i++){
    var d=Math.hypot(pts[i].x-pts[i-1].x, pts[i].y-pts[i-1].y);
    segs.push(d); total+=d;
  }
  var t=Math.min(1,(now-ldT0)/2000);
  var e=t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
  var want=total*e, walked=0, head=pts[0], done=[pts[0]];
  for(var k=0;k<segs.length;k++){
    if(walked+segs[k]<=want){ walked+=segs[k]; done.push(pts[k+1]); head=pts[k+1]; }
    else{
      var f=(want-walked)/(segs[k]||1);
      head={x:pts[k].x+(pts[k+1].x-pts[k].x)*f, y:pts[k].y+(pts[k+1].y-pts[k].y)*f};
      done.push(head); break;
    }
  }
  lctx.clearRect(0,0,r.width,r.height);
  /* grid */
  lctx.strokeStyle='#eef1f6'; lctx.lineWidth=1;
  for(var g=1;g<4;g++){
    var gy=Math.round(r.height*(g/4))+.5;
    lctx.beginPath(); lctx.moveTo(8,gy); lctx.lineTo(r.width-10,gy); lctx.stroke();
  }
  /* area under the drawn part */
  lctx.beginPath();
  lctx.moveTo(done[0].x, r.height-8);
  for(var a=0;a<done.length;a++) lctx.lineTo(done[a].x, done[a].y);
  lctx.lineTo(head.x, r.height-8);
  lctx.closePath();
  lctx.fillStyle='rgba(29,78,216,.10)';
  lctx.fill();
  /* the line */
  lctx.beginPath();
  lctx.moveTo(done[0].x, done[0].y);
  for(var b=1;b<done.length;b++) lctx.lineTo(done[b].x, done[b].y);
  lctx.strokeStyle='#1d4ed8'; lctx.lineWidth=3; lctx.lineJoin='round'; lctx.lineCap='round';
  lctx.stroke();
  /* head */
  lctx.beginPath(); lctx.arc(head.x, head.y, 6, 0, 6.283);
  lctx.fillStyle='#1d4ed8'; lctx.fill();
  lctx.beginPath(); lctx.arc(head.x, head.y, 2.4, 0, 6.283);
  lctx.fillStyle='#fff'; lctx.fill();
  setStat('stat4', Math.round(e*100)+'%', e>=1?'good':'');
  if(t<1) ldRAF=requestAnimationFrame(ldFrame);
}
var ldT0=0;
function ldStart(){ cancelAnimationFrame(ldRAF); ldT0=performance.now(); ldRAF=requestAnimationFrame(ldFrame); }
window.PRESET_INIT=function(){ ldStart(); };
window.PRESET_REPLAY=function(){ ldStart(); };
if(ldc){ window.addEventListener('resize',function(){ if(ldT0) ldFrame(performance.now()); }); }""",
 "done_at": 2700,
},
{
 "slug": "overshoot", "n": 18, "name": "Overshoot", "theme": "arrive", "group": "arrival",
 "line": "It goes a little past where it belongs, then settles: the mistake is what makes it feel human.",
 "recipe": "travel to 14px past the slot at 70%, then back, 1.2s total",
 "built": "The overshoot is one extra stop in the keyframe, not a second animation, so the settle "
          "cannot start before the overrun ends. The readout does the honest version of this: it "
          "samples the live transform, keeps the furthest position, and reports how far past the "
          "resting point it actually got.",
 "where": "Anything landing in a specific place: a card dropping into a grid, a counter locking, a "
          "check landing on a row. Used once per screen, it reads as confidence; used on every "
          "element, it reads as jelly.",
 "duration": "1.2s", "easing": "cubic-bezier(.2,.9,.25,1) with a 14px overrun",
 "elements": "one card, three slots",
 "stat4": ("Overshoot", "0 px"),
 "markup": """
      <div class="ov">
        <span class="ov-tag">sprint board</span>
        <div class="ov-slot">
          <div class="cell"><span class="bar w70"></span><span class="bar w40"></span></div>
          <div class="cell"><span class="bar w60"></span><span class="bar w50"></span></div>
          <div class="cell target"><b>Drag here</b></div>
        </div>
        <div class="ov-card"><b>Pricing page</b><span>3 tasks</span></div>
      </div>""",
 "css": """
.ov{position:relative;width:min(680px,100%);padding-top:34px}
.ov-tag{position:absolute;top:0;left:0;font:600 11.5px/1 var(--mono);letter-spacing:.1em;
  text-transform:uppercase;color:#5b6478}
.ov-slot{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.ov-slot .cell{height:104px;border:1px dashed #cfd6e0;border-radius:12px;background:#f7f9fc;
  padding:14px}
.ov-slot .target{display:grid;place-items:center;border-style:solid;background:#fff}
.ov-slot .target b{font:600 13.5px/1 var(--sans);color:#5b6478}
.ov-card{position:absolute;left:0;top:34px;width:calc((100% - 24px)/3);height:104px;
  border:1px solid var(--navy);border-radius:12px;background:var(--navy);color:#eaf4ff;
  padding:14px;opacity:0;display:grid;align-content:space-between}
.ov-card b{font:700 15px/1.3 var(--sans)}
.ov-card span{font:600 12.5px/1 var(--mono);letter-spacing:.05em;color:#9db6cc}
.play .ov-card{animation:ovGo calc(1.2s * var(--sp)) cubic-bezier(.2,.9,.25,1) both}
@keyframes ovGo{
  0%{transform:translateX(-130%);opacity:0}
  16%{opacity:1}
  66%{transform:translateX(calc(200% + 38px));opacity:1}
  100%{transform:translateX(calc(200% + 24px));opacity:1}}
@media (max-width:560px){.ov-slot{grid-template-columns:1fr;height:auto}
  .ov-card{position:static;width:100%;height:auto;transform:none;margin-top:12px}
  .play .ov-card{animation-name:ovGoSmall}}
@keyframes ovGoSmall{0%{opacity:0;transform:translateY(-24px)}
  66%{opacity:1;transform:translateY(14px)}100%{opacity:1;transform:none}}""",
 "js": r"""
var ovEl=document.querySelector('.ov-card'), oPeak=0, oRest=0, oT0=0;
function ovSample(t){
  if(!ovEl) return;
  if(!oT0) oT0=t;
  var m=getComputedStyle(ovEl).transform;
  if(m&&m!=='none'&&m!=='none'&&typeof DOMMatrixReadOnly!=='undefined'){
    var x=new DOMMatrixReadOnly(m).e;
    if(x>oPeak) oPeak=x;
    oRest=x;
  }
  var over=Math.max(0, Math.round(oPeak-oRest));
  setStat('stat4', over+' px', over>0?'good':'');
  if(t-oT0 < 1200*(typeof sp==='number'?sp:1)+600) requestAnimationFrame(ovSample);
}
window.PRESET_INIT=function(){ oPeak=0; oRest=0; oT0=0; requestAnimationFrame(ovSample); };
window.PRESET_REPLAY=function(){ oPeak=0; oRest=0; oT0=0; requestAnimationFrame(ovSample); };""",
 "done_at": 1700,
},
{
 "slug": "light-sweep", "n": 19, "name": "Light sweep", "theme": "surface", "group": "surface",
 "line": "One highlight crosses the surface: cheap, and it reads as polished.",
 "recipe": "a 38% sheen skewed -18deg travelling -60% to 420%, 1.1s, two passes",
 "built": "A pseudo-element with a gradient that is transparent at both edges, so the highlight has "
          "no start or end you can catch. It is skewed rather than rotated, which keeps the angle "
          "constant as it crosses, and it runs twice so the card gets a second look without looping "
          "forever.",
 "where": "The one element you want to look expensive: a price card, a primary button, a product "
          "tile. The reel calls it feeling premium, and the reason it works is scarcity, so it is "
          "the effect most often ruined by running it on loop.",
 "duration": "1.1s per pass, two passes", "easing": "cubic-bezier(.4,0,.2,1)",
 "elements": "one sheen across a card",
 "stat4": ("Sweep travel", "0 px"),
 "markup": """
      <div class="ls-wrap">
        <div class="ls">
          <span class="ls-k">recommended</span>
          <b class="mk-h">Team plan</b>
          <span class="bar w70"></span><span class="bar w50"></span>
          <span class="mk-btn ls-btn">Choose Team</span>
        </div>
        <div class="ls-idle">
          <span class="ls-k">also available</span>
          <b class="mk-h">Solo plan</b>
          <span class="bar w60"></span>
        </div>
      </div>""",
 "css": """
.ls-wrap{display:grid;grid-template-columns:1.25fr 1fr;gap:14px;width:min(640px,100%)}
.ls,.ls-idle{position:relative;overflow:hidden;border-radius:16px;padding:clamp(20px,3vw,28px);
  min-height:220px;display:grid;align-content:start}
.ls{background:var(--navy);border:1px solid var(--navy);color:#eaf4ff}
.ls .mk-h{color:#eaf4ff}
.ls .bar{background:#1e3550}
.ls-idle{background:#fff;border:1px solid #dfe4ec}
.ls-k{display:block;font:600 11.5px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;
  color:#9db6cc;margin-bottom:12px}
.ls-idle .ls-k{color:#5b6478}
.ls .bar+.bar,.ls-idle .bar+.bar{margin-top:10px}
.ls-btn{margin-top:20px;justify-self:start;background:var(--amber);border-color:var(--amber);
  color:#221700}
.ls::after{content:"";position:absolute;top:-30%;bottom:-30%;left:-45%;width:40%;
  background:linear-gradient(100deg,rgba(255,255,255,0) 0%,rgba(255,255,255,.62) 50%,
    rgba(255,255,255,0) 100%);
  transform:skewX(-18deg) translateX(-70%);pointer-events:none}
.play .ls::after{animation:lsSweep calc(1.1s * var(--sp)) cubic-bezier(.4,0,.2,1) 2 both}
@keyframes lsSweep{
  0%{transform:skewX(-18deg) translateX(-70%)}
  100%{transform:skewX(-18deg) translateX(430%)}}
@media (max-width:560px){.ls-wrap{grid-template-columns:1fr}}""",
 "js": r"""
var lsEl=document.querySelector('.ls'), lsPeak=0, lsT0=0;
function lsSample(t){
  if(!lsEl) return;
  if(!lsT0) lsT0=t;
  var m=getComputedStyle(lsEl,'::after').transform;
  if(m&&m!=='none'&&typeof DOMMatrixReadOnly!=='undefined'){
    var x=Math.abs(new DOMMatrixReadOnly(m).e);
    if(x>lsPeak){ lsPeak=x; setStat('stat4', Math.round(x)+' px','good'); }
  }
  if(t-lsT0 < 1100*(typeof sp==='number'?sp:1)*2+500) requestAnimationFrame(lsSample);
}
window.PRESET_INIT=function(){ lsPeak=0; lsT0=0; requestAnimationFrame(lsSample); };
window.PRESET_REPLAY=function(){ lsPeak=0; lsT0=0; requestAnimationFrame(lsSample); };""",
 "done_at": 3000,
},
{
 "slug": "impact-shake", "n": 20, "name": "Impact shake", "theme": "surface", "group": "surface",
 "line": "The hit lands, then the shock runs down through everything below it.",
 "recipe": "16px swing decaying over 0.62s, rows below shaking 90ms later at a third of the size",
 "built": "The decay is baked into the keyframe stops rather than played by a loop, so the amplitude "
          "falls off exactly once and stops. The two rows underneath get the same animation later and "
          "smaller, which is the follow-through: the hit happened at the top and the rest of the "
          "stack felt it.",
 "where": "Deleting something, a failed send, a score landing. It is the last item on the reel's "
          "list and its reason is the shortest of the twenty: it gives a moment weight.",
 "duration": "0.62s, rows 90ms behind", "easing": "cubic-bezier(.36,.07,.19,.97)",
 "elements": "main card, two rows below",
 "stat4": ("Peak shake", "0 px"),
 "markup": """
      <div class="im">
        <div class="im-main"><b class="mk-h">Delete project?</b>
          <span class="mk-sub">This removes 42 files and cannot be undone.</span>
          <span class="mk-btn im-btn">Delete</span></div>
        <div class="im-row"><span class="bar w70"></span><span class="bar w40"></span></div>
        <div class="im-row"><span class="bar w60"></span><span class="bar w50"></span></div>
      </div>""",
 "css": """
.im{width:min(560px,100%);display:grid;gap:12px}
.im-main{border:1px solid #dfe4ec;border-radius:14px;background:#fff;padding:22px;
  box-shadow:0 20px 46px rgba(9,20,34,.14);transform:translateX(0)}
.im-main .mk-btn{margin-top:14px;background:#e11d48;border-color:#e11d48}
.im-row{border:1px solid #e6eaf1;border-radius:12px;background:#fbfcfe;padding:16px 18px}
.im-row .bar+.bar{margin-top:9px}
.play .im-main{animation:imHit calc(.62s * var(--sp)) cubic-bezier(.36,.07,.19,.97) 2 both}
@keyframes imHit{
  0%{transform:translateX(0) rotate(0)}
  12%{transform:translateX(-16px) rotate(-.7deg)}
  26%{transform:translateX(13px) rotate(.6deg)}
  40%{transform:translateX(-9px) rotate(-.4deg)}
  54%{transform:translateX(6px) rotate(.3deg)}
  68%{transform:translateX(-4px) rotate(-.2deg)}
  82%{transform:translateX(2px) rotate(.1deg)}
  100%{transform:translateX(0) rotate(0)}}
.play .im-row{animation:imHit calc(.62s * var(--sp)) cubic-bezier(.36,.07,.19,.97) 2 both;
  animation-delay:calc(.09s * var(--sp))}
.play .im-row:nth-child(3){animation-delay:calc(.16s * var(--sp))}""",
 "js": r"""
var imEl=document.querySelector('.im-main'), iPeak=0, iT0=0;
function imSample(t){
  if(!imEl) return;
  if(!iT0) iT0=t;
  var m=getComputedStyle(imEl).transform;
  if(m&&m!=='none'&&m!=='matrix(1, 0, 0, 1, 0, 0)'&&typeof DOMMatrixReadOnly!=='undefined'){
    var x=Math.abs(new DOMMatrixReadOnly(m).e);
    if(x>iPeak){ iPeak=x; setStat('stat4', Math.round(x)+' px','good'); }
  }
  if(t-iT0 < 620*(typeof sp==='number'?sp:1)*2+500) requestAnimationFrame(imSample);
}
window.PRESET_INIT=function(){ iPeak=0; iT0=0; requestAnimationFrame(imSample); };
window.PRESET_REPLAY=function(){ iPeak=0; iT0=0; requestAnimationFrame(imSample); };""",
 "done_at": 2000,
},
]

P.sort(key=lambda s: s["n"])

GROUPS = {
 "trans": ("Transitions", "Getting from one screen to the next without a cut: zoom through, liquid "
                           "transition, mask transition, shape transition, glitch. Five of the twenty."),
 "arrive": ("Arrival", "Things coming in: pop-in, shape morph, burst, motion trail, overshoot. "
                        "Five of the twenty."),
 "surface": ("Surface & feel", "The texture of movement: particles, parallax, liquid motion, light "
                               "sweep, impact shake. Five of the twenty."),
 "data": ("Data & type", "Numbers and words arriving: count-up, kinetic typography, typewriter, "
                          "flip, line draw. Five of the twenty."),
}

NOEM = "the count is CSS custom-property tokens in the displayed source, not prose"  # kept for reference

# Pages where impeccable reports em-dash-overuse but the waiver would fire nothing,
# so carrying it there would only swallow a future real finding. The other five
# (burst, kinetic-type, motion-trail, pop-in, shape-transition) show `--i` custom
# property tokens in their displayed source and do need it. Kept in step with
# `npx impeccable detect examples/motion --report-unused-ignores`.
NO_EM_WAIVER = {"count-up", "flip", "glitch", "impact-shake", "light-sweep", "line-draw",
                "liquid-motion", "liquid-transition", "mask-transition", "overshoot",
                "parallax", "particles", "shape-morph", "typewriter", "zoom-through"}

# ------------------------------------------------------------------- page shell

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
  var wait=Math.max(s.end*1000, window.PRESET_DONE_AT||0) + 120;
  wait=Math.min(wait, 9500);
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


def page(s, prev_s, next_s):
    waivers = list(s.get("disable", []))
    if s["slug"] not in NO_EM_WAIVER:
        waivers.append(("em-dash-overuse", NOEM))
    dis = "".join("<!-- impeccable-disable %s: %s -->\n" % (rule, why) for rule, why in waivers)
    cls = "theme-" + s["theme"]
    n = s["n"]
    sigs = signals({"css": s["css"], "script": s.get("js") or ""})
    feats = "".join("<li>%s</li>" % html.escape(x) for x in sigs) or "<li>hand-written CSS</li>"
    prev_link = ('<a href="%s.html" class="prev"><small>Previous</small><strong>%s</strong></a>'
                 % (prev_s["slug"], html.escape(prev_s["name"]))) if prev_s else \
                '<a href="index.html" class="prev"><small>Back</small><strong>All 20 effects</strong></a>'
    next_link = ('<a href="%s.html" class="next"><small>Next</small><strong>%s</strong></a>'
                 % (next_s["slug"], html.escape(next_s["name"]))) if next_s else \
                '<a href="index.html" class="next"><small>Back</small><strong>All 20 effects</strong></a>'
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
<title>{html.escape(s['name'])} | Motion effect {n} of 20</title>
<meta name="description" content="A live demo of {html.escape(s['name'].lower())}, effect {n} of 20 from the reel {html.escape(SOURCE)}: {html.escape(s['line'])} Pure CSS and vanilla JavaScript, no images, no build step.">
<!--
  {s['name']}  ·  motion effect {n}/20
  One file, no build step, no external CSS/JS/fonts, no network requests, no images.
  Open it directly: open {s['slug']}.html
  Effect names are the reel's own; descriptions, timings and code are ours. See MOTION-EFFECTS.md
-->
{dis}<style>
{BASE_CSS}
{EXTRA_CSS}
{MOTION_CSS}
/* ---- {s['name']} ---- */
{s['css'].strip()}
</style>
</head>
<body>
<div class="progress" id="prog"></div>
<header class="site-head">
  <a class="brand" href="index.html"><i></i>Motion Kit</a>
  <nav class="nav">
    <a href="index.html">All 20</a>
    <a href="../../MOTION-EFFECTS.md">The doc</a>
    <a href="#code">Copy the code</a>
    <a class="cta" href="#stage">Run the effect</a>
  </nav>
</header>

<main>
  <section class="hero {cls}">
    <span class="num-ghost" aria-hidden="true">{n:02d}</span>
    <div class="hero-inner">
      <h1>{html.escape(s['name'])}</h1>
      <p class="lede">{html.escape(s['line'])}</p>
      <p class="actions"><a class="btn" href="#stage">Run the effect</a><a class="btn ghost" href="#code">Copy the code</a></p>
      <div class="spec"><span class="on">{html.escape(s['group'])}</span><span>measured readout</span><span>no images</span></div>
      <p class="attr">effect {n:02d} of 20 &middot; name from the reel &middot; Charles Liu</p>
    </div>
  </section>

  <section class="rig {cls}" id="stage">
    <div class="rig-inner">
      <div class="rig-head">
        <h2><i></i>The effect, running</h2>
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
        <span class="pill-tag">Effect {n} / 20</span>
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

  <section class="content {cls}">
    <div class="split">
      <div class="aside">
        <h2>{html.escape(s['name'])}</h2>
        <p class="meta">Effect <b>{n:02d} of 20</b> &middot; {html.escape(GROUPS[s['theme']][0])}</p>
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
          the longest delay in the rule set, and the effect's own measurement.</p>

        <h3>How it is built</h3>
        <ul class="feats">{feats}</ul>
        <p>The resting state is the state you want, so the effect only ever adds a transform or a clip.
          That is why the page still reads correctly with JavaScript off or with motion disabled.</p>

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
  Effect {n} of 20 &middot; motion design &middot; live stage, measured readout, no images &middot;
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
<title>20 motion design effects | live demos</title>
<meta name="description" content="Twenty self-contained HTML pages, one per motion design effect from the reel {html.escape(SOURCE)}: each one runs the effect and measures it in the browser. No images, no build step, no network requests.">
<!--
  Motion effects index: 20 pages, one per effect, plus this one.
  One file each, no build step, no external CSS/JS/fonts, no network requests, no images.
-->
<style>
{BASE_CSS}
{EXTRA_CSS}
{MOTION_CSS}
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
.ix-group.theme-trans h2{{color:var(--theme-ink)}}
.ix-group.theme-arrive h2{{color:var(--theme-ink)}}
.ix-group.theme-surface h2{{color:var(--theme-ink)}}
.ix-group.theme-data h2{{color:var(--theme-ink)}}
</style>
</head>
<body>
<div class="progress" id="prog"></div>
<header class="site-head">
  <a class="brand" href="index.html"><i></i>Motion Kit</a>
  <nav class="nav">
    <a href="../../MOTION-EFFECTS.md">The doc</a>
    <a href="../index.html">Backgrounds</a>
    <a href="../ux/index.html">UX rigs</a>
    <a class="cta" href="#ix">Run one</a>
  </nav>
</header>

<main>
  <section class="ix-head">
    <h1>20 motion design effects, running in a browser</h1>
    <p class="lede">Twenty self-contained pages, one per effect: the stage plays it, the readout
      measures it, and the code panel lets you lift it. Names are the reel's own; the timings, the
      descriptions and the code are ours. No images, no build step, no network requests.</p>
    <p class="actions"><a class="btn" href="zoom-through.html">Start at effect 1</a>
      <a class="btn ghost" href="impact-shake.html">Jump to 20, impact shake</a></p>
    <div class="spec"><span class="on">20 live demos</span><span>measured readouts</span><span>zero images</span></div>
  </section>

  <section class="content" id="ix">
{groups_html}
    <div class="ix-grid">
{CARDS}
    </div>
    <div class="code" style="margin-top:34px">
      <div class="code-head"><b>Source of the effects</b>
        <span class="right"><a class="copy" href="{REEL}" rel="noreferrer">Open the reel</a></span></div>
      <p class="code-empty">Every effect name above is quoted from the reel. The page you open is our
        rendering of it: same idea, hand-written CSS, and a readout that tells you what it actually cost.</p>
    </div>
  </section>
</main>

<footer class="site-foot">
  <span class="dots-line">&middot; &middot; &middot;</span>
  20 motion design effects &middot; live stages, measured readouts, no images &middot;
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


MOTION_README = """# Motion design effect examples

20 self-contained HTML files: one per effect in
[`MOTION-EFFECTS.md`](../../MOTION-EFFECTS.md), each running the effect on a mock product UI.

```sh
open examples/motion/index.html      # macOS
xdg-open examples/motion/index.html  # Linux
```

No server needed. Double-click any file, or start at [`index.html`](index.html), which lists all
twenty in their reel order with their one-line descriptions.

## What a page gives you

- **The stage.** The effect plays on load, and `Replay`, `Loop` and `0.5x / 1x / 2x` control it.
  The interactive ones answer you: tap to fire the burst, push the pointer through the particle
  field, sweep the parallax layers, hover the liquid tile.
- **A measured readout.** Four numbers under the stage, read from the browser: elapsed run time,
  animated node count, the longest delay in the rule set, and the effect's own figure (peak scale,
  peak speed in px/s, typing speed in characters a second, overshoot in pixels, frame rate).
- **The recipe.** Timing, easing, what animates, and the one line that tells you how to rebuild it.
- **Copy panels.** The CSS and, where the effect needs it, the vanilla script.

Zero image tags, zero `url(http...)`, zero data URIs, zero external requests. Everything the page
draws is CSS or a short script you can read in view-source. Canvas is used twice (particles and
line draw), and both draw from numbers in the script rather than from a picture.

## Regenerating

The pages come from `.gen_motion.py` in the repo root. Edit an effect there, then run:

```sh
python3 .gen_motion.py
```

This README is written by that script too, so regenerating cannot wipe it.

## Checking them

These pages are part of the same Impeccable pass as the rest of `examples/`:

```sh
npx impeccable detect examples/ --report-unused-ignores
```

## The four groups

**Transitions** (teal) get you from one screen to the next: zoom through, liquid transition,
mask transition, shape transition, glitch. **Arrival** (amber) is things coming in: pop-in,
shape morph, burst, motion trail, overshoot. **Surface & feel** (blue) is the texture of
movement: particles, parallax, liquid motion, light sweep, impact shake. **Data & type** (rose)
is numbers and words arriving: count-up, kinetic typography, typewriter, flip, line draw.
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
    with open(os.path.join(OUT, "README.md"), "w", encoding="utf-8") as f:
        f.write(MOTION_README)
    print("wrote %d pages + index + README into %s" % (len(P), OUT))


if __name__ == "__main__":
    main()
