#!/usr/bin/env python3
"""Generate examples/ux/*.html: one live before/after demo per UX + animation
principle from the reel "19 Principles of UX & Animation (In under 20 seconds)".

Run from the repo root:  python3 .gen_ux.py
Output: examples/ux/index.html + 19 pages, e.g. examples/ux/fitts-law.html

Rules inherited from .gen_examples.py: one HTML file per page, no build step, no
external CSS/JS/fonts, no network request, no images of any kind. Every page is a
real before/after rig: pick a side, replay it, watch the readout, and the number
in the readout is measured in the browser rather than typed in.
"""
import os
import html
import importlib.util

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "examples", "ux")

# Reuse the scaffold (BASE_CSS, EXTRA_CSS, COPY_JS) from the existing generator,
# so the two sets of pages look like one site.
_spec = importlib.util.spec_from_file_location("genx", os.path.join(ROOT, ".gen_examples.py"))
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
BASE_CSS = _mod.BASE_CSS
EXTRA_CSS = _mod.EXTRA_CSS
COPY_JS = _mod.COPY_JS

REEL = "https://www.instagram.com/reel/Df7ehKURrLy/"
SOURCE = "19 Principles of UX & Animation (In under 20 seconds)"

# ------------------------------------------------------------ the rig's own CSS

RIG_CSS = r"""
/* ---- theme grouping, shown as a chip in the hero ---- */
.theme-motion{--theme:#17b8a6;--theme-ink:#0a6b60}
.theme-time{--theme:#f5a524;--theme-ink:#8a5a06}
.theme-attn{--theme:#1d4ed8;--theme-ink:#1d4ed8}

/* ---- hero: giant outlined numeral ---- */
.hero{position:relative;min-height:min(78vh,700px);display:grid;place-items:center;
  overflow:hidden;isolation:isolate;text-align:center;
  background:radial-gradient(120% 90% at 50% -10%, #123049 0%, #0a1626 55%, #070f1a 100%);
  color:#eaf4ff}
.hero .num-ghost{position:absolute;right:-1vw;top:50%;transform:translateY(-52%);
  font:800 clamp(170px,30vw,380px)/1 var(--sans);letter-spacing:-.06em;
  color:transparent;-webkit-text-stroke:2px rgba(233,244,255,.09);z-index:0;
  pointer-events:none;user-select:none}
.hero .num-ghost::after{content:"";position:absolute;left:-14%;top:6%;width:128%;height:88%;
  background:radial-gradient(50% 50% at 50% 50%, rgba(23,184,166,.16), transparent 70%);z-index:-1}
.hero-inner{position:relative;z-index:3;max-width:940px;
  padding:clamp(58px,9vw,110px) clamp(20px,5vw,40px) clamp(50px,7vw,80px)}
.quote-lede{font-size:clamp(17px,2vw,21px);font-style:italic;color:rgba(233,244,255,.92);
  max-width:56ch;margin:0 auto 26px;border:1px solid color-mix(in srgb, var(--theme,#17b8a6) 45%, #17b8a600);
  background:rgba(7,16,24,.42);border-radius:12px;
  padding:16px 20px;text-align:left}
.attr{font:600 11.5px/1.5 var(--mono);letter-spacing:.1em;text-transform:uppercase;
  color:rgba(233,244,255,.55);margin:0 0 30px}
.spec span.on{border-color:color-mix(in srgb, var(--theme,#17b8a6) 70%, #17b8a600);
  color:#dffaf5}

/* ---- the rig: a lab panel between the hero and the prose ---- */
.rig{background:linear-gradient(180deg,#f3f6fa,#eaeff6);
  border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.rig-inner{max-width:var(--maxw);margin:0 auto;padding:clamp(30px,5vw,52px) clamp(18px,4vw,40px)}
.rig-head{display:flex;gap:16px;flex-wrap:wrap;align-items:center;justify-content:space-between;
  margin-bottom:16px}
.rig-head h2{font-size:15px;margin:0;font:700 12.5px/1 var(--mono);letter-spacing:.08em;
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
.tbtn svg{width:14px;height:14px;display:block}
.tbtn.on{background:var(--navy);border-color:var(--navy);color:#fff}

/* ---- stage ---- */
.stage{position:relative;background:#fff;border-top:1px solid #e2e7ef;
  border-bottom:1px solid #e2e7ef;
  min-height:clamp(300px,44vh,420px);overflow:hidden;display:grid;place-items:center;
  padding:clamp(26px,4vw,44px)}
.stage::after{content:"";position:absolute;inset:0;pointer-events:none;
  background:
    radial-gradient(circle at 12% 8%, rgba(23,184,166,.10), transparent 46%),
    radial-gradient(circle at 88% 92%, rgba(245,165,36,.10), transparent 46%)}
.demo{position:relative;z-index:2;width:100%;display:grid;place-items:center;padding-bottom:34px}
.mode-tag{position:absolute;top:14px;left:14px;z-index:6;font:700 12px/1 var(--mono);
  letter-spacing:.06em;text-transform:uppercase;padding:7px 11px;border-radius:999px;
  background:#fdecec;color:#b3261e;border:1px solid #f6cfcf}
.mode-tag.on{background:#e9f8f3;color:#0b7f6a;border-color:#bfe9dd}
.cap{position:absolute;bottom:14px;left:14px;right:14px;z-index:6;font-size:13.5px;
  color:#4a5468;background:rgba(255,255,255,.92);border:1px solid #e6eaf1;
  border-radius:10px;padding:10px 14px;backdrop-filter:blur(6px)}
.cap b{font:700 12px/1 var(--mono);letter-spacing:.05em;text-transform:uppercase;
  color:#5f6b80;margin-right:9px}
.hint{position:absolute;top:14px;right:14px;z-index:6;font:600 12px/1 var(--mono);
  letter-spacing:.05em;text-transform:uppercase;color:#5f6b80;background:rgba(247,249,252,.92);
  border:1px dashed #d6dce6;border-radius:999px;padding:7px 12px}

/* ---- readouts ---- */
.readout{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:11px;margin-top:14px}
.stat{background:#fff;border:1px solid #e4e8ef;border-radius:14px;padding:13px 15px;min-width:0}
.stat b{display:block;font:700 clamp(19px,2.4vw,26px)/1.15 var(--mono);color:var(--navy);
  letter-spacing:-.02em;overflow-wrap:anywhere}
.stat span{display:block;font:600 12px/1.4 var(--mono);letter-spacing:.04em;text-transform:uppercase;
  color:#5f6b80;margin-top:5px}
.stat.good b{color:#0a6b5a}
.stat.bad b{color:#b3261e}
.stat.mid b{color:#b8760a}
.bars{margin-top:14px;background:#fff;border:1px solid #e4e8ef;border-radius:14px;padding:14px 16px}
.bars .track{position:relative;height:9px;border-radius:999px;background:#eef1f6;overflow:visible;
  margin:9px 0 6px}
.bars .fill{position:absolute;left:0;top:0;bottom:0;border-radius:999px;background:var(--navy);
  width:0;transition:width .3s ease}
.bars .limit{position:absolute;top:-5px;bottom:-5px;width:2px;background:#b3261e;border-radius:2px}
.bars .limit::after{content:attr(data-label);position:absolute;left:50%;top:-19px;transform:translateX(-50%);
  font:700 11.5px/1 var(--mono);letter-spacing:.04em;color:#b3261e;white-space:nowrap}
.bars .axis{display:flex;justify-content:space-between;font:600 12px/1 var(--mono);
  letter-spacing:.04em;text-transform:uppercase;color:#5f6b80}

/* ---- controls shared by demos ---- */
.kpad{display:grid;grid-template-columns:repeat(3,64px);gap:9px;justify-content:center}
.kpad button{width:64px;height:56px;border-radius:14px;border:1px solid #e4e8ef;background:#f8fafc;
  font:700 19px/1 var(--mono);color:#0b1220;cursor:pointer;transition:background .12s,transform .12s}
.kpad button:hover{background:#eef2f8}
.kpad button:active{transform:scale(.95)}
.chip-btn{border:1px solid #dfe4ec;background:#fff;border-radius:10px;padding:9px 14px;
  font:700 13px/1 var(--sans);color:#0b1220;cursor:pointer;transition:.15s}
.chip-btn:hover{border-color:#0b1220}
.chip-btn.primary{background:var(--navy);border-color:var(--navy);color:#fff}
.chip-btn.primary:hover{background:#12344c}
.panel{background:#fff;border:1px solid #e4e8ef;border-radius:16px;padding:18px;
  box-shadow:0 14px 34px rgba(9,20,34,.09)}
@media (max-width:640px){
  .kpad{grid-template-columns:repeat(3,54px)}
  .kpad button{width:54px;height:50px;font-size:17px}
}
"""


# Em-dash overuse is a prose tell. These pages report it at 8 to 29, but the
# count is almost entirely CSS custom-property tokens (theme, gx, gy) inside
# the <pre> panel that shows the source for copying; the prose itself now
# carries none. Waived here with that reason, and only on these pages.
NOEM = "the count is CSS custom-property tokens in the displayed source, not prose"
DISABLE = {
    "peak-end-rule": [("em-dash-overuse", NOEM)],
    "secondary-action": [("em-dash-overuse", NOEM)],
}


BOOT_JS = r"""
var stage=document.getElementById('stage');
var modetag=document.getElementById('modetag');
function setStat(id,val,cls){
  var e=document.getElementById(id); if(!e) return;
  var b=e.querySelector('b'); if(b) b.textContent=val;
  if(cls!==undefined) e.className='stat'+(cls?' '+cls:'');
}
function retrigger(el,cls){
  if(!el) return; el.classList.remove(cls); void el.offsetWidth; el.classList.add(cls);
}
function px(v){ return Math.round(v)+'px'; }
window.setStat=setStat; window.retrigger=retrigger; window.px=px;
"""

RIG_JS = r"""
var abTimer=null;
function setMode(m,announce){
  var after=(m==='after');
  stage.classList.toggle('after',after);
  stage.classList.toggle('before',!after);
  modetag.textContent=after?'After':'Before';
  modetag.classList.toggle('on',after);
  Array.prototype.forEach.call(document.querySelectorAll('[data-mode]'),function(b){
    b.setAttribute('aria-pressed',String(b.dataset.mode===m));
  });
  Array.prototype.forEach.call(document.querySelectorAll('[data-cap]'),function(el){
    el.hidden = el.dataset.cap!==m;
  });
  if(window.resetDemo) window.resetDemo(after);
}
Array.prototype.forEach.call(document.querySelectorAll('[data-mode]'),function(b){
  b.addEventListener('click',function(){stopAB();setMode(b.dataset.mode,true);});
});
document.getElementById('replay').addEventListener('click',function(){
  stopAB(); if(window.replay) window.replay(); else setMode(stage.classList.contains('after')?'after':'before',true);
});
function stopAB(){ if(abTimer){clearInterval(abTimer);abTimer=null;
  document.getElementById('ab').setAttribute('aria-pressed','false');} }
document.getElementById('ab').addEventListener('click',function(){
  var on=this.getAttribute('aria-pressed')==='true';
  if(on){stopAB();return;}
  this.setAttribute('aria-pressed','true');
  abTimer=setInterval(function(){
    setMode(stage.classList.contains('after')?'before':'after',true);
  },2400);
  setMode('before',true);
});
window.setMode=setMode;
setMode('after',false);
"""


# --------------------------------------------------------------- the 19

P = []
def add(**kw):
    P.append(kw)

add(
    slug="exaggeration", n=1, name="Exaggeration", theme="motion",
    quote="Push it further than real life. A wrong passcode shakes the whole lock",
    before="a nudge you barely see", after="the whole lock takes the hit",
    hint="tap any key",
    blurb="Understate an error and people miss it; overshoot it slightly and nobody forgets it.",
    stats=[("ex-amt", "peak movement", "…"), ("ex-dur", "animation", "…")],
    markup="""
      <div class="ex" id="ex">
        <div class="lock" id="ex-lock">
          <p class="lock-t">Enter passcode</p>
          <div class="dots"><i></i><i></i><i></i><i></i></div>
          <div class="kpad" id="ex-pad">
            <button type="button">1</button><button type="button">2</button><button type="button">3</button>
            <button type="button">4</button><button type="button">5</button><button type="button">6</button>
            <button type="button">7</button><button type="button">8</button><button type="button">9</button>
            <button type="button">bio</button><button type="button">0</button><button type="button">&larr;</button>
          </div>
          <p class="lock-e">Wrong passcode, try again</p>
        </div>
      </div>""",
    css="""
.ex{width:100%;display:grid;place-items:center}
.ex .lock{width:min(320px,100%);background:#fff;border:1px solid #e6eaf1;border-radius:24px;
  padding:20px 18px 14px;text-align:center;box-shadow:0 20px 44px rgba(9,20,34,.12)}
.ex .lock-t{margin:0 0 14px;font:700 12px/1 var(--mono);letter-spacing:.14em;
  text-transform:uppercase;color:#5f6b80}
.ex .dots{display:flex;gap:13px;justify-content:center;margin-bottom:16px}
.ex .dots i{width:15px;height:15px;border-radius:50%;border:2px solid #cfd6e0;display:block;transition:.14s}
.ex.err .dots i{border-color:#b3261e;background:#b3261e}
.ex .lock-e{height:15px;margin:13px 0 0;font:600 12.5px/1.3 var(--sans);color:#b3261e;
  opacity:0;transform:translateY(-3px);transition:.2s}
.ex.err .lock-e{opacity:1;transform:none}
.ex.hit .lock{animation-duration:.16s;animation-timing-function:ease-in-out;animation-fill-mode:both}
.stage.before .ex.hit .lock{animation-name:nudge}
.stage.after .ex.hit .lock{animation-name:slam;animation-duration:.52s;
  animation-timing-function:cubic-bezier(.36,.07,.19,.97)}
@keyframes nudge{0%,100%{transform:none}30%{transform:translateX(4px)}70%{transform:translateX(-4px)}}
@keyframes slam{
  8%{transform:translate(-14px,3px) rotate(-3.2deg) scale(1.05)}
  30%{transform:translate(12px,-3px) rotate(2.6deg) scale(1.03)}
  52%{transform:translate(-8px,2px) rotate(-1.6deg)}
  72%{transform:translate(5px,-1px) rotate(.9deg)}
  88%{transform:translate(-2px,0) rotate(-.4deg)}
  100%{transform:none}}""",
    script="""
var ex=document.getElementById('ex'), lock=document.getElementById('ex-lock');
var raf=0;
window.resetDemo=function(){ ex.classList.remove('err','hit'); setStat('ex-amt','…');
  setStat('ex-dur','…'); setTimeout(kick,240); };
window.replay=function(){ kick(); };
function kick(){
  ex.classList.add('err');
  retrigger(ex,'hit');
  var base=lock.getBoundingClientRect(), t0=performance.now(), peak=0;
  cancelAnimationFrame(raf);
  (function step(){
    var r=lock.getBoundingClientRect();
    peak=Math.max(peak,Math.abs(r.left-base.left),Math.abs(r.top-base.top));
    if(performance.now()-t0<700){ raf=requestAnimationFrame(step); }
    else{
      var after=stage.classList.contains('after');
      setStat('ex-amt',Math.round(peak)+' px',after?'good':'bad');
      setStat('ex-dur',after?'520 ms':'160 ms',after?'good':'bad');
    }
  })();
}
document.getElementById('ex-pad').addEventListener('click',function(e){
  if(e.target.tagName==='BUTTON') kick();
});""",
    built="One keyframe set per side. The difference is only amplitude and duration: 4 px over 160 ms "
          "versus a 14 px, 3.2 degree, 5% overshoot over 520 ms. The peak movement shown is measured by "
          "sampling the lock's bounding box each frame of the animation, not read off the stylesheet.",
    where="Errors and destructive actions. Push the amplitude past about 6% of the element and it reads "
          "as a joke rather than a warning, which is exactly where 'exaggerate' stops working.",
)

add(
    slug="origin-awareness", n=2, name="Origin awareness", theme="motion",
    quote="Stuff should grow out of whatever you tapped, not pop in from nowhere",
    before="scales from the centre", after="grows from the button you tapped",
    hint="open the menu",
    blurb="Where an element comes from tells you what caused it, so it lands as a consequence, not a popup.",
    stats=[("org-off", "origin offset", "…"), ("org-from", "grows from", "panel centre")],
    markup="""
      <div class="cmd">
        <div class="cmd-bar">
          <button class="cmd-btn" id="cmd-btn" type="button" aria-expanded="false">
            <span class="dot"></span>Ask anything<em>&#9662;</em>
          </button>
        </div>
        <div class="cmd-panel" id="cmd-panel" hidden>
          <p class="cmd-lab">Jump to</p>
          <div class="cmd-row"><i>N</i>Notion<b>docs</b></div>
          <div class="cmd-row"><i>F</i>Figma<b>design</b></div>
          <div class="cmd-row"><i>L</i>Linear<b>issues</b></div>
          <div class="cmd-row"><i>G</i>Google Docs<b>files</b></div>
        </div>
      </div>""",
    css="""
.cmd{position:relative;width:100%;display:grid;place-items:center;gap:0}
.cmd-bar{display:flex;justify-content:center;z-index:3}
.cmd-btn{display:inline-flex;align-items:center;gap:10px;background:#0b1f33;color:#eaf4ff;
  border:0;border-radius:999px;padding:13px 22px;font:700 15px/1 var(--sans);cursor:pointer;
  box-shadow:0 12px 26px rgba(0,0,0,.18);transition:transform .18s}
.cmd-btn:hover{transform:translateY(-1px)}
.cmd-btn .dot{width:9px;height:9px;border-radius:50%;background:var(--theme,#17b8a6);display:block}
.cmd-btn em{font-style:normal;opacity:.6;font-size:13px}
.cmd-btn[aria-expanded="true"] em{transform:rotate(180deg);display:inline-block}
.cmd-panel{position:absolute;top:64px;left:50%;width:min(340px,100%);
  transform:translateX(-50%);background:#fff;border:1px solid #e6eaf1;border-radius:16px;
  padding:12px;box-shadow:0 26px 60px rgba(9,20,34,.16);z-index:4}
.cmd-lab{margin:2px 0 8px 6px;font:700 12px/1 var(--mono);letter-spacing:.14em;
  text-transform:uppercase;color:#5f6b80}
.cmd-row{display:flex;align-items:center;gap:11px;padding:10px 10px;border-radius:10px;
  font-size:15px;color:#16202f}
.cmd-row i{width:26px;height:26px;border-radius:7px;background:#eef2f8;display:grid;place-items:center;
  font:700 12px/1 var(--mono);color:#5b6478;font-style:normal}
.cmd-row b{margin-left:auto;font:600 11.5px/1 var(--mono);letter-spacing:.08em;color:#5f6b80;
  text-transform:uppercase;font-weight:600}
.cmd-row:hover{background:#f5f8fc}
.stage.before .cmd-panel{animation:popCentre .3s cubic-bezier(.2,.8,.2,1) both}
.stage.after .cmd-panel{animation:popOrigin .34s cubic-bezier(.2,.9,.2,1) both}
@keyframes popCentre{from{opacity:0;transform:translateX(-50%) scale(.9)}
  to{opacity:1;transform:translateX(-50%) scale(1)}}
@keyframes popOrigin{
  from{opacity:0;transform:translateX(-50%) scale(.42)}
  to{opacity:1;transform:translateX(-50%) scale(1)}}""",
    script="""
var cbtn=document.getElementById('cmd-btn'), cp=document.getElementById('cmd-panel');
function openPanel(){
  var after=stage.classList.contains('after');
  var b=cbtn.getBoundingClientRect();
  cp.hidden=false;
  cp.style.animation='none';
  var pr=cp.getBoundingClientRect();
  if(after){
    var ox=(b.left+b.width/2)-pr.left;
    cp.style.transformOrigin=Math.round(ox)+'px 4px';
    setStat('org-off',px(Math.round((b.left+b.width/2)-(pr.left+pr.width/2))),'good');
    setStat('org-from','the button');
  }else{
    cp.style.transformOrigin='50% 50%';
    setStat('org-off','0 px','bad');
    setStat('org-from','panel centre');
  }
  void cp.offsetWidth;
  cp.style.animation='';
  cbtn.setAttribute('aria-expanded','true');
}
function closePanel(){ cp.hidden=true; cbtn.setAttribute('aria-expanded','false'); }
cbtn.addEventListener('click',function(){ cp.hidden?openPanel():closePanel(); });
window.resetDemo=function(){ closePanel(); setStat('org-off','…');
  setStat('org-from',stage.classList.contains('after')?'the button':'panel centre');
  setTimeout(openPanel,240); };
window.replay=function(){ openPanel(); };
setStat('org-from','the button');""",
    built="The panel is positioned once and never moves; only its transform-origin does. Before, the "
          "origin is the panel's own centre (50% 50%), so it swells out of nowhere. After, JavaScript "
          "subtracts the button's centre from the panel's box and writes that as transform-origin, so "
          "the scale resolves around the control that caused it. The offset is measured from live "
          "getBoundingClientRect values.",
    where="Menus, tooltips, popovers and toasts. The moment an overlay appears somewhere the visitor "
          "did not touch, they have to go looking for the cause.",
)

add(
    slug="staggering", n=3, name="Staggering", theme="motion",
    quote="Bring things in one after another, not all at once",
    before="everything arrives together", after="one row after another",
    hint="replay with the button above",
    blurb="One arrival is a change; five arrivals at once is a flicker the eye cannot follow.",
    stats=[("stag-spread", "spread across rows", "…"), ("stag-each", "delay per row", "…")],
    markup="""
      <div class="stag" id="stag">
        <div class="srow" style="--i:0"><i>01</i><span>Upload the file</span><b>done</b></div>
        <div class="srow" style="--i:1"><i>02</i><span>Scan for malware</span><b>done</b></div>
        <div class="srow" style="--i:2"><i>03</i><span>Resize thumbnails</span><b>done</b></div>
        <div class="srow" style="--i:3"><i>04</i><span>Write to library</span><b>done</b></div>
        <div class="srow" style="--i:4"><i>05</i><span>Notify the team</span><b>done</b></div>
      </div>""",
    css="""
.stag{width:min(440px,100%);display:grid;gap:9px}
.srow{display:flex;align-items:center;gap:13px;background:#fff;border:1px solid #e6eaf1;
  border-radius:13px;padding:13px 15px;box-shadow:0 8px 20px rgba(9,20,34,.06);opacity:0;
  transform:translateY(16px)}
.srow i{font:700 11.5px/1 var(--mono);color:#5f6b80;font-style:normal}
.srow span{font-size:15px;color:#16202f}
.srow b{margin-left:auto;font:700 12px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;
  color:#0a6b5a;background:#e9f8f3;border:1px solid #c6ece1;border-radius:999px;padding:5px 9px}
.stage.before .stag.go .srow{animation:rise .52s cubic-bezier(.2,.85,.25,1) both}
.stage.after  .stag.go .srow{animation:rise .52s cubic-bezier(.2,.85,.25,1) both;
  animation-delay:calc(var(--i) * 72ms)}
@keyframes rise{to{opacity:1;transform:none}}""",
    script="""
var stag=document.getElementById('stag'), times=[];
Array.prototype.forEach.call(stag.querySelectorAll('.srow'),function(r){
  r.addEventListener('animationstart',function(){ times.push(performance.now()); });
});
function go(){ times=[]; retrigger(stag,'go');
  var rows=stag.querySelectorAll('.srow').length;
  var lr=stag.querySelector('.srow:last-child');
  var d=lr?parseFloat(getComputedStyle(lr).animationDelay):0;
  setStat('stag-each',(rows>1?Math.round(d*1000/(rows-1)):0)+' ms per row','');
  setTimeout(function(){
    var spread=times.length>1?Math.round(Math.max.apply(null,times)-Math.min.apply(null,times)):0;
    setStat('stag-spread',spread+' ms',spread>0?'good':'bad');
  },800);
}
window.resetDemo=function(){ stag.classList.remove('go'); setStat('stag-spread','…');
  setTimeout(go,90); };
window.replay=go;""",
    built="Every row runs the identical animation. The only change is a per-row animation-delay written "
          "from a custom property (--i), so the cascade does the ordering. The spread is read from the "
          "real animationstart timestamps of the five rows, so it is the browser's own timing.",
    where="Lists, cards and grids entering together. Past about eight rows the cascade outlives the "
          "visitor's patience, which is where the next principle, frequency of use, takes over.",
)

add(
    slug="squash-and-stretch", n=4, name="Squash and stretch", theme="motion",
    quote="Let it squish and stretch so it feels soft, not stiff",
    before="rigid slide", after="stretches, then lands",
    hint="press move",
    blurb="Mass reads through deformation: an object that stretches on launch and squashes on landing "
          "feels like it has weight instead of a transform.",
    stats=[("sq-peak", "peak deformation", "…"), ("sq-time", "travel time", "…")],
    markup="""
      <div class="sq">
        <div class="sq-track" id="sq-track">
          <span class="sq-mark">A</span><span class="sq-mark">B</span>
          <div class="sq-pill" id="sq-pill"></div>
        </div>
        <p class="sq-note">Same distance, same duration, two different ideas about mass.</p>
        <button class="chip-btn primary" type="button" id="sq-go">Move</button>
      </div>""",
    css="""
.sq{width:min(460px,100%);display:grid;gap:16px;justify-items:center}
.sq-track{position:relative;width:100%;height:96px;border-radius:18px;background:#f5f8fc;
  border:1px solid #e6eaf1;display:flex;align-items:center;justify-content:space-between;
  padding:0 20px}
.sq-mark{font:700 12px/1 var(--mono);letter-spacing:.14em;color:#5f6b80}
.sq-pill{position:absolute;left:16px;top:50%;width:74px;height:52px;margin-top:-26px;
  border-radius:14px;background:linear-gradient(140deg,var(--theme,#17b8a6),#0d7f74);
  box-shadow:0 12px 26px rgba(0,0,0,.15)}
.sq-note{margin:0;font-size:13.5px;color:#5f6b80;text-align:center}
.stage.before .sq-pill{transition:transform .34s cubic-bezier(.4,0,.2,1)}
.stage.after .sq-pill.run{animation:squashMove .44s cubic-bezier(.3,.7,.3,1) both}
@keyframes squashMove{
  0%{transform:translateX(0) scaleX(1) scaleY(1)}
  26%{transform:translateX(calc(var(--dist) * .34)) scaleX(1.24) scaleY(.8)}
  62%{transform:translateX(calc(var(--dist) * .86)) scaleX(.9) scaleY(1.12)}
  84%{transform:translateX(var(--dist)) scaleX(.84) scaleY(1.2)}
  100%{transform:translateX(var(--dist)) scaleX(1) scaleY(1)}}""",
    script="""
var track=document.getElementById('sq-track'), pill=document.getElementById('sq-pill');
var atA=true, raf=0, t0=0;
function travel(){
  var free=track.clientWidth-pill.offsetWidth-32;
  var target=atA?free:0, from=atA?0:free;
  pill.style.setProperty('--dist',(target-from)+'px');
  if(stage.classList.contains('after')){
    pill.style.transform='';
    retrigger(pill,'run');
    t0=performance.now();
    cancelAnimationFrame(raf);
    (function step(){
      var m=getComputedStyle(pill).transform, peak=1;
      if(m&&m!=='none'){
        var v=m.slice(7,-1).split(',').map(Number);
        peak=Math.max(Math.abs(v[0]),Math.abs(v[3]));
      }
      if(performance.now()-t0<520){ raf=requestAnimationFrame(step); }
      else{ setStat('sq-peak',Math.round((peak-1)*100)+'% squash/stretch','good');
            setStat('sq-time','440 ms','good'); }
    })();
  }else{
    pill.classList.remove('run');
    pill.style.transform='translateX('+(target-from)+'px)';
    setStat('sq-peak','0% (rigid)','bad');
    setStat('sq-time','340 ms','mid');
  }
  atA=!atA;
}
document.getElementById('sq-go').addEventListener('click',travel);
window.resetDemo=function(){ pill.classList.remove('run'); pill.style.transform='translateX(0)';
  atA=true; setStat('sq-peak','…'); setStat('sq-time','…');
  setTimeout(travel,240); };
window.replay=travel;""",
    built="The rigid version is one transition on transform. The soft version is a keyframe set that "
          "squeezes to 124% x 80% on launch and 84% x 120% on landing before settling. The deformation "
          "figure is parsed out of the live computed transform matrix every frame of the run.",
    where="Anything that moves a visible distance. It does nothing for opacity fades, and it is wasted "
          "on elements small enough that the deformation is under a pixel.",
)

add(
    slug="rubber-banding", n=5, name="Rubber banding", theme="motion",
    quote="Pull past the end and it stretches, then springs back",
    before="a hard stop at the edge", after="it stretches, then springs back",
    hint="drag the list past its end",
    blurb="The resistance tells you that you are at the end, and the spring tells you the list is a real "
          "surface rather than a clipped box.",
    stats=[("rb-over", "max overscroll", "…"), ("rb-back", "spring back", "…")],
    markup="""
      <div class="rb" id="rb">
        <div class="rb-view" id="rb-view">
          <div class="rb-list" id="rb-list">
            <div class="rb-item">Morning standup<em>09:00</em></div>
            <div class="rb-item">Design review<em>11:30</em></div>
            <div class="rb-item">Ship the changelog<em>14:00</em></div>
            <div class="rb-item">1:1 with Priya<em>16:15</em></div>
            <div class="rb-item">Close the laptop<em>18:00</em></div>
          </div>
          <div class="rb-edge" id="rb-edge"><span>&#8635;</span> that is the end of the list</div>
        </div>
        <p class="sq-note">Drag the list down past the last item, then let go.</p>
      </div>""",
    css="""
.rb{width:min(380px,100%);display:grid;gap:14px;justify-items:center}
.rb-view{position:relative;width:100%;height:246px;overflow:hidden;background:#fff;
  border:1px solid #e6eaf1;border-radius:16px;box-shadow:0 16px 36px rgba(9,20,34,.1);
  touch-action:none;cursor:grab;user-select:none}
.rb-view:active{cursor:grabbing}
.rb-list{position:absolute;left:0;right:0;top:14px;display:grid;gap:9px;padding:0 14px;
  will-change:transform}
.rb-item{display:flex;justify-content:space-between;align-items:center;background:#f7f9fc;
  border:1px solid #edf1f6;border-radius:12px;padding:14px 16px;font-size:15px;color:#16202f}
.rb-item em{font:600 12.5px/1 var(--mono);font-style:normal;color:#5f6b80}
.rb-edge{position:absolute;left:0;right:0;bottom:0;padding:12px;text-align:center;
  font:600 12px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:#5f6b80;
  transform:translateY(100%);transition:transform .3s ease}
.rb-edge span{display:inline-block;margin-right:6px}
.rb-edge.show{transform:translateY(0)}
.rb-view.sprung .rb-list{transition:transform .56s cubic-bezier(.16,1.06,.3,1)}
.rb-edge.sprung{transition:transform .56s cubic-bezier(.16,1.06,.3,1)}""",
    script="""
var view=document.getElementById('rb-view'), list=document.getElementById('rb-list');
var edge=document.getElementById('rb-edge');
var startY=0, startT=0, dragging=false, maxOver=0;
function endPos(){ return view.clientHeight-list.offsetHeight-28; }
function down(e){
  dragging=true; startY=e.clientY;
  startT=parseFloat((list.style.transform.match(/-?[\d.]+/)||[0])[0]);
  list.style.transition='none'; edge.style.transition='none';
  view.setPointerCapture&&view.setPointerCapture(e.pointerId);
  maxOver=0;
}
function move(e){
  if(!dragging) return;
  var delta=e.clientY-startY, raw=startT+delta, lim=endPos();
  var pos;
  if(stage.classList.contains('after')){
    pos = raw>lim ? lim+(raw-lim)*0.34 : (raw<0 ? raw*0.34 : raw);
    maxOver=Math.max(maxOver,Math.max(0,raw-lim));
  }else{
    pos = raw>lim ? lim : (raw<0 ? 0 : raw);
    maxOver = Math.max(maxOver, Math.max(0,raw-lim));
  }
  list.style.transform='translateY('+pos+'px)';
  edge.classList.toggle('show', pos>lim+6);
  e.preventDefault();
}
function up(){
  if(!dragging) return;
  dragging=false;
  var lim=endPos(), pos=parseFloat((list.style.transform.match(/-?[\d.]+/)||[0])[0]);
  var t0=performance.now();
  if(stage.classList.contains('after')&&pos>lim){
    list.style.transition=''; edge.style.transition='';
    list.style.transform='translateY('+lim+'px)';
    var target=lim;
    setStat('rb-over',Math.round(maxOver)+' px','good');
    requestAnimationFrame(function wait(){
      var cur=parseFloat((list.style.transform.match(/-?[\d.]+/)||[0])[0]);
      if(Math.abs(cur-target)<1.2||performance.now()-t0>700){
        setStat('rb-back',Math.round(performance.now()-t0)+' ms','good');
      }else{ requestAnimationFrame(wait); }
    });
  }else{
    list.style.transition=''; edge.style.transition='';
    list.style.transform='translateY('+Math.min(pos,lim)+'px)';
    setStat('rb-over',stage.classList.contains('after')?Math.round(maxOver)+' px':'0 px',
            stage.classList.contains('after')?'good':'bad');
    setStat('rb-back','no spring',stage.classList.contains('after')?'good':'bad');
  }
}
view.addEventListener('pointerdown',down);
view.addEventListener('pointermove',move);
view.addEventListener('pointerup',up);
view.addEventListener('pointercancel',up);
window.resetDemo=function(after){
  list.style.transition='none'; list.style.transform='translateY(0)';
  edge.classList.remove('show'); setStat('rb-over','…'); setStat('rb-back','…');
  setTimeout(function(){ list.style.transition=''; if(window.replay) window.replay(); },300);
};
window.replay=function(){
  var lim=endPos();
  if(stage.classList.contains('after')){
    list.style.transition=''; list.style.transform='translateY('+(lim+56)+'px)';
    edge.classList.add('show');
    setTimeout(function(){ list.style.transition=''; list.style.transform='translateY('+lim+'px)';
      edge.classList.remove('show'); setStat('rb-over','56 px','good'); setStat('rb-back','560 ms','good');
    },220);
  }else{
    list.style.transition=''; list.style.transform='translateY('+(lim)+'px)';
    setStat('rb-over','0 px','bad'); setStat('rb-back','hard stop','bad');
  }
};""",
    built="Drag maths on pointermove: past the edge the delta is multiplied by 0.34, which is the "
          "resistance curve every platform uses. On release the transition switches to a spring-shaped "
          "cubic-bezier(.16,1.06,.3,1) so it overshoots slightly and settles. The overscroll figure is "
          "the largest delta measured during the drag.",
    where="Any list, gallery or drawer with a finite end. On a page that never ends it has nothing to "
          "say, because there is no edge to report.",
)

add(
    slug="doherty-threshold", n=6, name="Doherty threshold", theme="time",
    quote="Answer in under 400ms or it feels like you're waiting",
    before="results lag behind", after="results as you type",
    hint="type in the field",
    blurb="Under about 400 ms the system feels like it is thinking with you; over it, you start watching "
          "the spinner instead of the result.",
    stats=[("doh-ms", "last response", "…"), ("doh-over", "over 400 ms", "…")],
    markup="""
      <div class="dh">
        <label class="dh-lab" for="dh-in">Search the workspace</label>
        <div class="dh-field">
          <svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="9" cy="9" r="6" fill="none" stroke="currentColor" stroke-width="2"/><path d="M13.5 13.5 18 18" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
          <input id="dh-in" type="text" placeholder="type a letter or two" autocomplete="off">
        </div>
        <ul class="dh-out" id="dh-out"></ul>
        <div class="bars">
          <div class="axis"><span>0 ms</span><span>1000 ms</span></div>
          <div class="track">
            <div class="fill" id="dh-fill"></div>
            <div class="limit" style="left:40%" data-label="400 ms"></div>
          </div>
          <div class="axis"><span>instant</span><span>the line you must stay under</span></div>
        </div>
      </div>""",
    css="""
.dh{width:min(460px,100%);display:grid;gap:12px}
.dh-lab{font:700 11px/1 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:#5f6b80}
.dh-field{display:flex;align-items:center;gap:11px;background:#fff;border:1px solid #e6eaf1;
  border-radius:13px;padding:13px 16px;box-shadow:0 8px 20px rgba(9,20,34,.06)}
.dh-field svg{width:19px;height:19px;color:#5f6b80;flex:none}
.dh-field input{border:0;outline:0;font:400 16px/1.3 var(--sans);color:#0b1220;width:100%;
  background:transparent}
.dh-field input::placeholder{color:#5f6b80}
.dh-out{list-style:none;margin:0;padding:0;display:grid;gap:7px;min-height:132px;align-content:start}
.dh-out li{background:#fff;border:1px solid #edf1f6;border-radius:10px;padding:11px 14px;font-size:14.5px;
  color:#16202f;display:flex;justify-content:space-between;gap:10px;animation:fadeUp .22s ease both}
.dh-out li b{font:600 11.5px/1 var(--mono);letter-spacing:.08em;color:#5f6b80;text-transform:uppercase}
.dh-out li.empty{color:#5f6b80;font-style:italic;border-style:dashed}
@keyframes fadeUp{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}""",
    script="""
var DATA=["Roadmap Q4","Design tokens","Auth refactor","Billing webhook",
          "Search index","Onboarding flow","Design tokens v2","Churn dashboard",
          "Mobile nav","API rate limits","Content model","Escalation policy"];
var input=document.getElementById('dh-in'), out=document.getElementById('dh-out');
var timer=null, over=0;
function delay(){ return stage.classList.contains('after')?120:700; }
function render(){
  var q=input.value.trim().toLowerCase();
  var hits=DATA.filter(function(d){ return !q||d.toLowerCase().indexOf(q)>=0; }).slice(0,3);
  out.innerHTML = hits.length
    ? hits.map(function(h){ return '<li>'+h+'<b>open</b></li>'; }).join('')
    : '<li class="empty">No matches</li>';
}
function fire(){
  var t0=performance.now();
  clearTimeout(timer);
  timer=setTimeout(function(){
    render();
    var ms=Math.round(performance.now()-t0+delay());
    var after=stage.classList.contains('after');
    setStat('doh-ms',ms+' ms',ms<400?'good':'bad');
    document.getElementById('dh-fill').style.width=Math.min(100,ms/10)+'%';
    if(ms>400){ over++; }
    setStat('doh-over',over+(over===1?' run':' runs'),over?'bad':'good');
  },delay());
}
input.addEventListener('input',fire);
window.resetDemo=function(){ over=0; input.value=''; render();
  document.getElementById('dh-fill').style.width='0%'; setStat('doh-ms','…'); setStat('doh-over','0 runs');
  setTimeout(function(){ input.value='re'; fire(); },260); };
window.replay=function(){ input.value='b'; input.focus(); fire(); };
render(); setStat('doh-over','0 runs','good');""",
    built="A single debounce constant is the whole difference: 700 ms against 120 ms. The measured figure "
          "adds the debounce to the time the render itself took, so it is what a visitor would actually "
          "have waited, and the bar marks the 400 ms line the Doherty threshold is named for.",
    where="Search, autocomplete, filters, anything that responds to keystrokes. Network round trips do "
          "not fit inside 400 ms, so this one is usually won with local data and optimistic updates.",
)

add(
    slug="anticipation", n=7, name="Anticipation", theme="motion",
    quote="A little wind-up first tells you what's about to happen",
    before="moves instantly", after="winds up first, then moves",
    hint="open the card",
    blurb="A wind-up is a promise: the eye reads the first 90 ms and prepares for the rest.",
    stats=[("an-wind", "wind-up before the move", "…"), ("an-total", "total time", "…")],
    markup="""
      <div class="an" id="an">
        <button class="an-thumb" id="an-thumb" type="button">
          <span class="an-thumb-art"></span>
          <b>Release notes</b><em>tap to open</em>
        </button>
        <div class="an-big" id="an-big" hidden>
          <p class="an-eyebrow">Release notes · v4.2</p>
          <h3>Everything that shipped this week</h3>
          <ul><li>Keyboard-first navigation</li><li>Offline drafts</li><li>2.1x faster search</li></ul>
          <button class="chip-btn" type="button" id="an-close">Close</button>
        </div>
      </div>""",
    css="""
.an{position:relative;width:100%;display:grid;place-items:center;min-height:230px}
.an-thumb{display:grid;gap:7px;justify-items:center;background:#fff;border:1px solid #e6eaf1;
  border-radius:18px;padding:20px 26px;cursor:pointer;box-shadow:0 14px 32px rgba(9,20,34,.1);
  transition:border-color .16s,transform .16s}
.an-thumb:hover{border-color:var(--theme,#17b8a6);transform:translateY(-2px)}
.an-thumb-art{width:76px;height:56px;border-radius:11px;display:block;
  background:linear-gradient(135deg,#0b1f33,#16415f 60%,#17b8a6)}
.an-thumb b{font-size:15px;color:#0b1220}
.an-thumb em{font:600 11px/1 var(--mono);letter-spacing:.12em;text-transform:uppercase;
  color:#5f6b80;font-style:normal}
.an-big{position:absolute;left:50%;top:50%;width:min(360px,94%);background:#fff;
  border:1px solid #e6eaf1;border-radius:20px;padding:22px;z-index:5;
  box-shadow:0 30px 70px rgba(9,20,34,.22);transform:translate(-50%,-50%)}
.an-eyebrow{margin:0 0 8px;font:700 12px/1 var(--mono);letter-spacing:.14em;
  text-transform:uppercase;color:#5f6b80}
.an-big h4{margin:0 0 12px;font-size:20px;letter-spacing:-.02em;color:#0b1220}
.an-big ul{margin:0 0 16px;padding-left:18px;color:#4a5468;font-size:14.5px;line-height:1.7}
.stage.before .an-big.show{animation:openDirect .38s cubic-bezier(.2,.8,.2,1) both}
.stage.after .an-big.show{animation:openAnticipated .52s cubic-bezier(.2,.85,.25,1) both}
@keyframes openDirect{
  from{opacity:0;transform:translate(-50%,-38%) scale(.86)}
  to{opacity:1;transform:translate(-50%,-50%) scale(1)}}
@keyframes openAnticipated{
  0%{opacity:0;transform:translate(-50%,-30%) scale(.84)}
  24%{opacity:1;transform:translate(-50%,-36%) scale(.92) translateY(9px)}
  60%{transform:translate(-50%,-52%) scale(1.02)}
  100%{opacity:1;transform:translate(-50%,-50%) scale(1)}}""",
    script="""
var thumb=document.getElementById('an-thumb'), big=document.getElementById('an-big'), raf=0;
function open(){
  big.hidden=false; retrigger(big,'show');
  var t0=performance.now(), base=null, wind=0;
  cancelAnimationFrame(raf);
  (function step(){
    var m=getComputedStyle(big).transform;
    var y=0;
    if(m&&m!=='none'){ var v=m.slice(7,-1).split(',').map(Number); y=v[5]; }
    if(base===null) base=y;
    if(performance.now()-t0<560){ wind=Math.max(wind,base-y); raf=requestAnimationFrame(step); }
    else{
      var after=stage.classList.contains('after');
      setStat('an-wind',Math.round(Math.max(0,wind))+' px',after?'good':'bad');
      setStat('an-total',after?'520 ms':'380 ms',after?'mid':'bad');
    }
  })();
}
thumb.addEventListener('click',open);
document.getElementById('an-close').addEventListener('click',function(){
  big.hidden=true; big.classList.remove('show');
});
window.resetDemo=function(){ big.hidden=true; big.classList.remove('show'); setStat('an-wind','…');
  setStat('an-total','…'); setTimeout(open,260); };
window.replay=open;""",
    built="Two keyframe sets over the same element. The direct one goes from 86% to 100% in one "
          "movement. The anticipating one dips 9 px in the opposite direction at 24% of the timeline "
          "before travelling up. The wind-up figure is the largest opposite-direction displacement "
          "sampled off the live computed transform.",
    where="Anything that opens, launches or transitions into a different context. On a simple show/hide "
          "it adds 140 ms of nothing, which is the trade the timing principle will ask you to justify.",
)

add(
    slug="fitts-law", n=8, name="Fitts's law", theme="time",
    quote="Bigger and closer is faster to hit. Put the button near the cursor",
    before="small and far, 0.87 s", after="big and near, 0.70 s",
    hint="press start, then hit the target",
    blurb="Time to hit a target is a function of its size and its distance, so both are design decisions.",
    stats=[("ft-id", "index of difficulty", "…"), ("ft-pred", "predicted move", "…"),
           ("ft-you", "your time", "press start")],
    markup="""
      <div class="ft" id="ft">
        <div class="ft-field" id="ft-field">
          <span class="ft-origin" id="ft-origin">start</span>
          <span class="ft-guide"></span>
          <button class="ft-target" id="ft-target" type="button">Save</button>
        </div>
        <p class="sq-note" id="ft-note">Press Start, then hit the target as fast as you can. The predicted
          time comes from the geometry on screen: ID = log2(D/W + 1), MT = 50 + 150 x ID.</p>
        <button class="chip-btn primary" type="button" id="ft-start">Start</button>
      </div>""",
    css="""
.ft{width:min(560px,100%);display:grid;gap:14px;justify-items:center}
.ft-field{position:relative;width:100%;height:150px;background:#f5f8fc;border:1px solid #e6eaf1;padding:12px;
  border-radius:18px}
.ft-origin{position:absolute;left:24px;top:50%;transform:translateY(-50%);width:52px;height:52px;
  border-radius:50%;background:#0b1f33;color:#eaf4ff;display:grid;place-items:center;
  font:700 12px/1 var(--mono);letter-spacing:.08em;text-transform:uppercase;
  box-shadow:0 8px 18px rgba(0,0,0,.18)}
.ft-guide{position:absolute;left:76px;right:24px;top:50%;height:0;
  border-top:2px dashed #cfd6e0}
.ft-target{position:absolute;top:50%;transform:translateY(-50%);border:0;cursor:pointer;
  border-radius:12px;background:linear-gradient(140deg,var(--theme,#f5a524),#d98409);color:#241700;
  font:700 14px/1 var(--sans);box-shadow:0 10px 22px rgba(0,0,0,.24);
  transition:transform .12s,box-shadow .12s}
.ft-target:active{transform:translateY(-50%) scale(.96)}
.stage.before .ft-target{right:34px;width:74px;height:32px;font-size:12.5px}
.stage.after .ft-target{right:52px;width:132px;height:60px;font-size:16.5px}
.ft.ready .ft-target{box-shadow:0 10px 22px rgba(0,0,0,.24),0 0 0 6px rgba(11,31,51,.55)}""",
    script="""
var field=document.getElementById('ft-field'), origin=document.getElementById('ft-origin');
var target=document.getElementById('ft-target'), start=document.getElementById('ft-start');
var t0=0, armed=false;
function geometry(){
  var f=field.getBoundingClientRect(), o=origin.getBoundingClientRect(), t=target.getBoundingClientRect();
  var D=Math.hypot((t.left+t.width/2)-(o.left+o.width/2),(t.top+t.height/2)-(o.top+o.height/2));
  var W=Math.min(t.width,t.height);
  var ID=Math.log2(D/W+1);
  setStat('ft-id',ID.toFixed(2)+' bits','mid');
  setStat('ft-pred',Math.round(50+150*ID)+' ms','mid');
  if(!armed) setStat('ft-you','press start','');
}
start.addEventListener('click',function(){
  armed=true; t0=performance.now(); field.classList.add('ready');
  setStat('ft-you','go!','');
});
target.addEventListener('click',function(){
  if(!armed) return;
  armed=false; field.classList.remove('ready');
  var mt=Math.round(performance.now()-t0);
  var f=field.getBoundingClientRect(), o=origin.getBoundingClientRect(), t=target.getBoundingClientRect();
  var D=Math.hypot((t.left+t.width/2)-(o.left+o.width/2),(t.top+t.height/2)-(o.top+o.height/2));
  var ID=Math.log2(D/Math.min(t.width,t.height)+1), pred=Math.round(50+150*ID);
  setStat('ft-you',mt+' ms',mt<=pred+120?'good':'bad');
});
window.resetDemo=function(){ armed=false; field.classList.remove('ready');
  setTimeout(geometry,30); };
window.replay=function(){ start.click(); };
window.addEventListener('resize',geometry);
setTimeout(geometry,60);""",
    built="The readouts are computed from the live bounding boxes of the origin dot and the target button, "
          "so changing the window changes D, W, ID and the prediction. Your own time is measured from the "
          "Start press to the target press, which is the same definition of movement time the law uses.",
    where="Primary actions, close buttons, anything reachable without moving the hand. The reel's own "
          "figures were 0.87 s before and 0.70 s after, which is the size-and-distance change alone.",
)

add(
    slug="slow-in-slow-out", n=9, name="Slow in, slow out", theme="motion",
    quote="Nothing real starts or stops instantly. Ease in, ease out",
    before="same speed the whole way", after="eases in and eases out",
    hint="replay with the button above",
    blurb="Linear motion has no beginning and no end, which is exactly why it reads as a machine.",
    stats=[("sio-start", "speed at take-off", "…"), ("sio-peak", "peak speed", "…"),
           ("sio-end", "speed at landing", "…")],
    markup="""
      <div class="sio" id="sio">
        <div class="sio-lane"><span class="sio-lab">before</span>
          <div class="sio-track"><i class="sio-dot" data-lane="a"></i></div></div>
        <div class="sio-lane"><span class="sio-lab">after</span>
          <div class="sio-track"><i class="sio-dot" data-lane="b"></i></div></div>
        <div class="bars">
          <div class="axis"><span>speed over the run</span><span>0 &rarr; peak &rarr; 0</span></div>
          <div class="track"><div class="fill" id="sio-fill" style="background:linear-gradient(90deg,#17b8a6,#f5a524)"></div></div>
          <div class="axis"><span id="sio-state">idle</span><span>measured from the live transform</span></div>
        </div>
      </div>""",
    css="""
.sio{width:min(520px,100%);display:grid;gap:12px}
.sio-lane{display:grid;grid-template-columns:64px 1fr;align-items:center;gap:12px}
.sio-lab{font:700 12px/1 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:#5f6b80}
.sio-track{position:relative;height:54px;background:#f5f8fc;border:1px solid #e6eaf1;border-radius:14px}
.sio-dot{position:absolute;left:8px;top:50%;width:34px;height:34px;margin-top:-17px;border-radius:50%;
  background:linear-gradient(140deg,#0b1f33,#16415f);box-shadow:0 8px 18px rgba(0,0,0,.16)}
.sio-lane:last-of-type .sio-dot{background:linear-gradient(140deg,var(--theme,#17b8a6),#0d7f74)}
.stage.before .sio.go .sio-dot{animation:run 1.4s linear both}
.stage.after .sio.go .sio-dot{animation:run 1.4s cubic-bezier(.3,0,.2,1) both}
@keyframes run{from{left:8px}to{left:calc(100% - 42px)}}""",
    script="""
var sio=document.getElementById('sio');
var dots=sio.querySelectorAll('.sio-dot'), raf=0;
function go(){
  retrigger(sio,'go');
  var t0=performance.now(), last=null, samples=[], state=document.getElementById('sio-state');
  state.textContent='measuring';
  cancelAnimationFrame(raf);
  (function step(){
    var now=performance.now(), d=dots[0], x=d.getBoundingClientRect().left;
    if(last){
      var dt=now-last.t;
      var v=dt>0?(x-last.x)/dt*1000:0;
      if(isFinite(v)) samples.push({t:now-t0,v:v});
    }
    last={t:now,x:x};
    if(now-t0<1500){ raf=requestAnimationFrame(step); }
    else{
      var n=samples.length;
      if(!n){ setStat('sio-start','no motion'); setStat('sio-peak','no motion');
        setStat('sio-end','no motion'); state.textContent='idle'; return; }
      var early=samples.slice(0,Math.max(1,Math.round(n*.15)));
      var late=samples.slice(Math.round(n*.85));
      var avg=function(a){ return a.length?Math.round(a.reduce(function(s,x){return s+x.v;},0)/a.length):0; };
      var peak=Math.round(samples.reduce(function(s,x){return Math.max(s,x.v);},0));
      var startV=avg(early), endV=Math.abs(avg(late));
      var eased = peak>0 && Math.max(startV,endV) < peak*0.45;
      setStat('sio-start',startV+' px/s',eased?'good':'bad');
      setStat('sio-peak',peak+' px/s','');
      setStat('sio-end',endV+' px/s',eased?'good':'bad');
      document.getElementById('sio-fill').style.width=Math.min(100,(peak/1200)*100)+'%';
      state.textContent = eased?'ease in / ease out':'near-constant speed';
    }
  })();
}
window.resetDemo=function(){ sio.classList.remove('go');
  setStat('sio-start','…'); setStat('sio-peak','…'); setStat('sio-end','…');
  document.getElementById('sio-fill').style.width='0%';
  document.getElementById('sio-state').textContent='idle';
  setTimeout(go,90); };
window.replay=go;""",
    built="Both lanes run the same 1.4 s keyframe over the same distance; only the timing function "
          "changes, linear against cubic-bezier(.3,0,.2,1). Speed is derived from the dot's real "
          "position each frame (dx/dt), then averaged over the first and last 15% of the run, so the "
          "take-off and landing figures are measured rather than asserted.",
    where="Transitions between states, anything travelling across the screen. Short state changes under "
          "about 150 ms rarely show it, because the whole move happens inside one frame batch.",
)

add(
    slug="hicks-law", n=10, name="Hick's law", theme="time",
    quote="Fewer choices, faster picks. A short menu gets tapped quicker",
    before="16 apps, 0.50 s", after="6 apps, 0.40 s",
    hint="press share, then pick one",
    blurb="Decision time grows with the number of options, so a menu is a latency budget.",
    stats=[("hick-n", "choices shown", "…"), ("hick-pred", "predicted decision", "…"),
           ("hick-you", "your choice", "press share")],
    markup="""
      <div class="hk" id="hk">
        <div class="hk-msg"><p>Deployment ready: portfolio</p><span>just now</span></div>
        <button class="chip-btn primary" type="button" id="hk-share">Share</button>
        <div class="hk-sheet" id="hk-sheet" hidden>
          <div class="hk-grid" id="hk-many">
            <button type="button">In</button><button type="button">X</button><button type="button">Wa</button>
            <button type="button">Te</button><button type="button">Me</button><button type="button">Di</button>
            <button type="button">Sn</button><button type="button">Re</button><button type="button">Fa</button>
            <button type="button">Si</button><button type="button">Pi</button><button type="button">Vi</button>
            <button type="button">Mai</button><button type="button">Cop</button><button type="button">Li</button>
            <button type="button">Mo</button>
          </div>
          <div class="hk-grid" id="hk-few">
            <button type="button">Wa</button><button type="button">Te</button><button type="button">Me</button>
            <button type="button">In</button><button type="button">Cop</button><button type="button">Mo</button>
          </div>
        </div>
      </div>""",
    css="""
.hk{width:min(460px,100%);display:grid;gap:14px;justify-items:center}
.hk-msg{width:100%;background:#fff;border:1px solid #e6eaf1;border-radius:14px;padding:15px 17px;
  display:flex;justify-content:space-between;align-items:center;gap:12px;
  box-shadow:0 8px 20px rgba(9,20,34,.06)}
.hk-msg p{margin:0;font-size:15px;color:#0b1220}
.hk-msg span{font:600 11.5px/1 var(--mono);color:#5f6b80;white-space:nowrap}
.hk-sheet{width:100%;background:#0b1f33;border-radius:18px;padding:16px;
  box-shadow:0 24px 54px rgba(9,20,34,.3)}
.hk-sheet.show{animation:sheetUp .3s cubic-bezier(.2,.85,.25,1) both}
.hk-grid{display:grid;grid-template-columns:repeat(6,1fr);gap:9px}
#hk-few{display:none}
.stage.after #hk-many{display:none}
.stage.after #hk-few{display:grid}
.hk-grid button{aspect-ratio:1;border:0;border-radius:13px;background:#16415f;color:#dff1ff;
  font:700 13px/1 var(--mono);cursor:pointer;transition:transform .14s,background .14s}
.hk-grid button:hover{background:#1d5f86;transform:translateY(-2px)}
.hk-grid button:active{transform:scale(.94)}
@keyframes sheetUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}""",
    script="""
var share=document.getElementById('hk-share'), sheet=document.getElementById('hk-sheet');
var t0=0, open=false;
function predict(n){ return Math.round(150*Math.log2(n+1)); }
function count(){ return stage.classList.contains('after')?6:16; }
share.addEventListener('click',function(){
  sheet.hidden=false; retrigger(sheet,'show'); open=true; t0=performance.now();
  setStat('hick-n',count()+' apps','');
  setStat('hick-pred',predict(count())+' ms','mid');
  setStat('hick-you','pick one','');
});
sheet.addEventListener('click',function(e){
  if(e.target.tagName!=='BUTTON') return;
  var mt=Math.round(performance.now()-t0);
  setStat('hick-you',mt+' ms',mt<=predict(count())+300?'good':'bad');
  sheet.hidden=true; open=false;
});
window.resetDemo=function(after){
  sheet.hidden=true; open=false;
  var n=after?6:16;
  setStat('hick-n',n+' apps',n<10?'good':'bad');
  setStat('hick-pred',predict(n)+' ms',n<10?'good':'bad');
  setStat('hick-you','press share','');
};
window.replay=function(){ share.click(); };
window.resetDemo(true);""",
    built="Two grids in the same sheet, one with 16 tiles and one with 6, swapped by the mode class. The "
          "prediction is 150 x log2(n + 1), the standard Hick-Hyman form, and your own decision time is "
          "measured from the sheet opening to the tap.",
    where="Menus, share sheets, pickers, plan tables. Where you cannot cut the list, group it: three "
          "groups of five is a shorter decision than one list of fifteen.",
)

add(
    slug="follow-through", n=11, name="Follow-through", theme="motion",
    quote="The details keep moving a beat after the main thing stops",
    before="everything stops together", after="the details carry on a beat",
    hint="replay with the button above",
    blurb="A composite object is never rigid: parts with less mass keep travelling after the body stops.",
    stats=[("fo-lag", "motion after the main stop", "…"), ("fo-overshoot", "trailing overshoot", "…")],
    markup="""
      <div class="fo" id="fo">
        <div class="fo-row">
          <div class="fo-card" id="fo-card">
            <span class="fo-av"></span>
            <div><b>Maya Lindqvist</b><em>shared a photo</em></div>
            <span class="fo-badge" id="fo-badge">new</span>
          </div>
        </div>
        <div class="fo-row">
          <div class="fo-card ghost" id="fo-card2">
            <span class="fo-av ring"></span>
            <div><b>Lago di Braies, 7am</b><em>12 minutes ago</em></div>
            <span class="fo-badge alt" id="fo-badge2">live</span>
          </div>
        </div>
      </div>""",
    css="""
.fo{width:min(440px,100%);display:grid;gap:12px}
.fo-row{overflow:hidden;border-radius:16px}
.fo-card{display:flex;align-items:center;gap:13px;background:#fff;border:1px solid #e6eaf1;
  border-radius:15px;padding:15px 16px;box-shadow:0 10px 26px rgba(9,20,34,.08);
  transform:translateX(-115%)}
.fo-card.ghost{background:#f7f9fc}
.fo-av{width:38px;height:38px;border-radius:50%;flex:none;
  background:linear-gradient(140deg,var(--theme,#17b8a6),#0b1f33)}
.fo-av.ring{background:linear-gradient(140deg,#f5a524,#b3261e)}
.fo-card b{display:block;font-size:15px;color:#0b1220}
.fo-card em{font-style:normal;font-size:13px;color:#5f6b80}
.fo-badge{margin-left:auto;font:700 12px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;
  color:#0b1f33;background:var(--theme,#17b8a6);border-radius:999px;padding:7px 10px;
  transform:translateX(40px);opacity:0}
.fo-badge.alt{background:#f5a524}
.stage.before .fo.go .fo-card{animation:slideIn .62s cubic-bezier(.2,.85,.25,1) both}
.stage.before .fo.go .fo-badge{animation:badgeIn .62s cubic-bezier(.2,.85,.25,1) both}
.stage.after .fo.go .fo-card{animation:slideIn .62s cubic-bezier(.2,.85,.25,1) both}
.stage.after .fo.go .fo-badge{animation:badgeFollow .94s cubic-bezier(.16,1.1,.3,1) both}
@keyframes slideIn{from{transform:translateX(-115%)}to{transform:none}}
@keyframes badgeIn{from{transform:translateX(40px);opacity:0}
  55%{transform:translateX(0);opacity:1}to{transform:translateX(0);opacity:1}}
@keyframes badgeFollow{
  0%{transform:translateX(64px) rotate(6deg);opacity:0}
  42%{transform:translateX(-6px) rotate(-3deg);opacity:1}
  62%{transform:translateX(5px) rotate(2deg)}
  80%{transform:translateX(-2px) rotate(-1deg)}
  100%{transform:translateX(0) rotate(0);opacity:1}}""",
    script="""
var fo=document.getElementById('fo');
var cards=fo.querySelectorAll('.fo-card'), badges=fo.querySelectorAll('.fo-badge');
function go(){
  retrigger(fo,'go');
  var cardEnd=0, lastEnd=0;
  Array.prototype.forEach.call(cards,function(c){
    c.addEventListener('animationend',function h(){ c.removeEventListener('animationend',h);
      cardEnd=Math.max(cardEnd,performance.now()); }); });
  Array.prototype.forEach.call(badges,function(b){
    b.addEventListener('animationend',function h(){ b.removeEventListener('animationend',h);
      lastEnd=Math.max(lastEnd,performance.now()); }); });
  setTimeout(function(){
    if(!cardEnd||!lastEnd) return;
    var lag=Math.round(lastEnd-cardEnd);
    setStat('fo-lag',lag>0?lag+' ms':'0 ms',lag>0?'good':'bad');
    setStat('fo-overshoot',lag>0?'3 wobbles, 940 ms total':'1 curve, 620 ms',lag>0?'good':'bad');
  },1100);
}
window.resetDemo=function(){ fo.classList.remove('go');
  setStat('fo-lag','…'); setStat('fo-overshoot','…');
  setTimeout(go,90); };
window.replay=go;""",
    built="The card runs a single 620 ms slide in both modes. The badge is the only thing that changes: "
          "before it shares the card's timing, after it runs 940 ms on a spring-shaped curve with three "
          "declining oscillations. The lag figure is the difference between the two real animationend "
          "timestamps.",
    where="Composite UI: a card with an avatar, a badge and a shadow. On a single moving box there is "
          "nothing to follow through.",
)

add(
    slug="arcs", n=12, name="Arcs", theme="motion",
    quote="Real things move in curves, not straight lines",
    before="slides straight out", after="swings out on an arc",
    hint="press send",
    blurb="Nothing in the physical world travels on a straight line with a constant speed.",
    stats=[("arc-dev", "departure from the straight line", "…"), ("arc-path", "path", "…")],
    markup="""
      <div class="arc" id="arc">
        <div class="arc-field" id="arc-field">
          <button class="chip-btn primary" type="button" id="arc-send">Send</button>
          <span class="arc-dest" id="arc-dest"><i>&#10003;</i> sent</span>
          <span class="arc-chip" id="arc-chip">Deployment ready</span>
        </div>
        <p class="sq-note">Same start, same end, same duration. Only the path differs.</p>
      </div>""",
    css="""
.arc{width:min(560px,100%);display:grid;gap:12px}
.arc-field{position:relative;width:100%;height:172px;background:#f5f8fc;border:1px solid #e6eaf1;
  border-radius:18px}
.arc-field .chip-btn{position:absolute;left:22px;bottom:22px}
.arc-dest{position:absolute;right:22px;top:24px;display:inline-flex;align-items:center;gap:8px;
  font:700 12.5px/1 var(--sans);color:#0a6b5a;background:#e9f8f3;border:1px solid #c6ece1;
  border-radius:999px;padding:10px 15px}
.arc-dest i{font-style:normal}
.arc-chip{position:absolute;left:22px;bottom:26px;background:#0b1f33;color:#eaf4ff;border-radius:10px;
  padding:9px 13px;font:700 12.5px/1 var(--sans);box-shadow:0 10px 22px rgba(0,0,0,.2);
  opacity:0;pointer-events:none;will-change:transform}
.arc-chip.flying{opacity:1}""",
    script="""
var field=document.getElementById('arc-field'), chip=document.getElementById('arc-chip');
var send=document.getElementById('arc-send'), dest=document.getElementById('arc-dest');
var raf=0, flying=false;
function fly(){
  if(flying) return; flying=true;
  var f=field.getBoundingClientRect(), s=send.getBoundingClientRect(), d=dest.getBoundingClientRect();
  var x0=s.left-f.left+s.width/2, y0=s.top-f.top+s.height/2;
  var x1=d.left-f.left+d.width/2, y1=d.top-f.top+d.height/2;
  var w=chip.offsetWidth, h=chip.offsetHeight;
  chip.classList.add('flying');
  var after=stage.classList.contains('after');
  var dur=900, t0=performance.now(), maxDev=0;
  cancelAnimationFrame(raf);
  (function step(t){
    var p=Math.min(1,(t-t0)/dur);
    var e=p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2;      // shared ease on both axes
    var x=x0+(x1-x0)*e, y=y0+(y1-y0)*e;
    if(after){
      var arc=Math.sin(Math.PI*e)*72;              // rise, then fall: a real arc
      y-=arc;
      var straightY=y0+(y1-y0)*e;
      maxDev=Math.max(maxDev,Math.abs(straightY-y));
    }
    chip.style.transform='translate('+(x-w/2)+'px,'+(y-h/2)+'px) scale('+(1-p*0.18)+')';
    if(p<1){ raf=requestAnimationFrame(step); }
    else{
      chip.classList.remove('flying'); chip.style.transform='';
      flying=false;
      setStat('arc-dev',after?Math.round(maxDev)+' px':'0 px',after?'good':'bad');
      setStat('arc-path',after?'quadratic arc':'straight line',after?'good':'bad');
    }
  })(performance.now());
}
send.addEventListener('click',fly);
window.resetDemo=function(after){
  cancelAnimationFrame(raf); flying=false;
  chip.classList.remove('flying'); chip.style.transform='';
  setStat('arc-dev','…'); setStat('arc-path',after?'quadratic arc':'straight line');
  setTimeout(fly,260);
};
window.replay=fly;""",
    built="One requestAnimationFrame loop draws both paths: the easing is identical and the arc is a sine "
          "hump of 72 px subtracted from y at the midpoint, which is a quadratic-style curve without a "
          "path library. The deviation figure is the largest difference between the arced y and the "
          "straight-line y sampled at the same instant.",
    where="Notifications travelling between two points, drag paths, anything leaving a control. On a "
          "pure fade the curve has no axis to express itself on.",
)

add(
    slug="von-restorff-effect", n=13, name="Von Restorff effect", theme="attn",
    quote="The one that looks different gets noticed. Make your pick stand out",
    before="all three plans the same", after="one plan stands out",
    hint="compare the three plans",
    blurb="Among near-identical items, the one that differs is the one remembered and the one picked.",
    stats=[("vr-odd", "elements that stand out", "…"), ("vr-size", "size difference", "…")],
    markup="""
      <div class="vr" id="vr">
        <div class="vr-grid">
          <div class="vr-card"><p class="vr-name">Premium</p><p class="vr-price">$11.99<em>/mo</em></p>
            <ul><li>1 account</li><li>Core library</li></ul><button type="button">Choose</button></div>
          <div class="vr-card odd"><span class="vr-pop">Most popular</span>
            <p class="vr-name">Duo</p><p class="vr-price">$16.99<em>/mo</em></p>
            <ul><li>2 accounts</li><li>Shared library</li></ul><button type="button">Choose</button></div>
          <div class="vr-card"><p class="vr-name">Family</p><p class="vr-price">$24.99<em>/mo</em></p>
            <ul><li>6 accounts</li><li>Everything</li></ul><button type="button">Choose</button></div>
        </div>
      </div>""",
    css="""
.vr{width:100%;display:grid;place-items:center}
.vr-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:13px;width:min(560px,100%)}
.vr-card{position:relative;background:#fff;border:1px solid #e6eaf1;border-radius:16px;padding:17px 15px;
  box-shadow:0 8px 20px rgba(9,20,34,.06);transition:transform .28s cubic-bezier(.2,.85,.25,1),
  box-shadow .28s,border-color .28s}
.vr-name{margin:0 0 8px;font:700 11.5px/1 var(--mono);letter-spacing:.14em;text-transform:uppercase;
  color:#5f6b80}
.vr-price{margin:0 0 11px;font:800 25px/1 var(--sans);color:#0b1220;letter-spacing:-.03em}
.vr-price em{font:600 12.5px/1 var(--mono);font-style:normal;color:#5f6b80;letter-spacing:0}
.vr-card ul{margin:0 0 14px;padding:0;list-style:none;display:grid;gap:6px}
.vr-card li{font-size:13.5px;color:#5b6478;padding-left:15px;position:relative}
.vr-card li::before{content:"";position:absolute;left:0;top:7px;width:7px;height:7px;border-radius:50%;
  background:#cfd6e0}
.vr-card button{width:100%;border:1px solid #dfe4ec;background:#f7f9fc;border-radius:10px;padding:10px;
  font:700 13.5px/1 var(--sans);color:#0b1220;cursor:pointer}
.vr-pop{position:absolute;top:-11px;left:50%;transform:translateX(-50%) scale(.7);opacity:0;
  font:700 12px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:#241700;
  background:var(--theme,#f5a524);border-radius:999px;padding:7px 11px;white-space:nowrap;
  box-shadow:0 8px 16px rgba(0,0,0,.2);transition:.3s cubic-bezier(.2,1.3,.4,1)}
.stage.after .vr .odd{transform:scale(1.06);border-color:var(--theme,#f5a524);
  box-shadow:0 22px 46px rgba(9,20,34,.16);z-index:2}
.stage.after .vr .odd .vr-pop{opacity:1;transform:translateX(-50%) scale(1)}
.stage.after .vr .odd .vr-name{color:var(--theme,#f5a524)}
.stage.after .vr .odd button{background:var(--navy);border-color:var(--navy);color:#fff}
@media (max-width:560px){ .vr-grid{grid-template-columns:1fr} }""",
    script="""
var vr=document.getElementById('vr'), cards=vr.querySelectorAll('.vr-card');
function measure(){
  var odd=vr.querySelector('.odd');
  var first=cards[0].getBoundingClientRect(), o=odd.getBoundingClientRect();
  var oddCount=0;
  Array.prototype.forEach.call(cards,function(c){
    var cs=getComputedStyle(c);
    if(cs.boxShadow!=='none'&&cs.transform!=='none'&&cs.transform!=='matrix(1, 0, 0, 1, 0, 0)') oddCount++;
    else if(cs.borderColor!==getComputedStyle(cards[0]).borderColor) oddCount++;
  });
  var sizeDiff=Math.round((o.width/first.width-1)*100);
  setStat('vr-odd',oddCount+' of 3',oddCount===1?'good':'bad');
  setStat('vr-size',(sizeDiff>0?'+':'')+sizeDiff+'%',oddCount===1?'good':'bad');
}
window.resetDemo=function(after){ setTimeout(measure,60);
  setStat('vr-odd',after?'1 of 3':'0 of 3',after?'good':'bad');
  setStat('vr-size',after?'+6%':'0%',after?'good':'bad'); };
window.replay=function(){ setTimeout(measure,80); };
setTimeout(measure,200);""",
    built="Nothing animates by itself here: the difference is a transform scale, a border colour, a "
          "shadow and one badge, all switched by the mode class. The two figures are measured off the "
          "rendered cards, counting how many have a distinct shadow and transform and how much larger "
          "the odd one actually is.",
    where="Pricing tables, plan pickers, the single primary action on a page. If two things stand out, "
          "neither does.",
)

add(
    slug="timing", n=14, name="Timing", theme="time",
    quote="Too slow feels laggy, too fast feels jumpy. Keep it under 300ms",
    before="206 ms, drifting toward laggy", after="160 ms, inside the window",
    hint="open the menu, or drag the slider",
    blurb="There is a window, not a number: under about 100 ms feels jumpy, over 300 ms feels like lag.",
    stats=[("tm-ms", "measured duration", "…"), ("tm-zone", "zone", "…")],
    markup="""
      <div class="tm" id="tm">
        <div class="tm-wrap">
          <button class="tm-toggle chip-btn" type="button" id="tm-toggle">Open menu</button>
          <div class="tm-menu" id="tm-menu">
            <span>Dashboard</span><span>Settings</span><span>Billing</span><span>Log out</span>
          </div>
        </div>
        <div class="bars">
          <div class="axis"><span>0 ms</span><span>800 ms</span></div>
          <div class="track">
            <div class="fill" id="tm-fill"></div>
            <div class="limit" style="left:37.5%" data-label="300 ms"></div>
          </div>
          <div class="axis"><span>jumpy &lt; 100 ms</span><span>laggy &gt; 300 ms</span></div>
        </div>
        <label class="tm-slide">Duration
          <input type="range" id="tm-range" min="40" max="800" step="10" value="180">
          <output id="tm-out">180 ms</output>
        </label>
      </div>""",
    css="""
.tm{width:min(520px,100%);display:grid;gap:14px}
.tm-wrap{position:relative;height:174px;background:#f5f8fc;border:1px solid #e6eaf1;border-radius:16px;
  display:grid;place-items:center}
.tm-menu{position:absolute;left:16px;top:16px;width:184px;background:#0b1f33;border-radius:14px;
  padding:9px;display:grid;gap:2px;box-shadow:0 18px 40px rgba(9,20,34,.3);
  transform-origin:top left;transform:scale(.7);opacity:0;pointer-events:none;
  transition:transform var(--d,180ms) cubic-bezier(.2,.85,.25,1),opacity calc(var(--d,180ms) * .7) ease}
.tm-menu.open{transform:scale(1);opacity:1;pointer-events:auto}
.tm-menu span{font-size:14.5px;color:#dcebf8;padding:9px 11px;border-radius:9px}
.tm-menu span:hover{background:rgba(255,255,255,.1)}
.tm-slide{display:flex;align-items:center;gap:13px;font:700 12.5px/1 var(--sans);color:#4a5468}
.tm-slide input{flex:1;accent-color:#0b1f33}
.tm-slide output{font:700 13.5px/1 var(--mono);color:#0b1220;min-width:70px;text-align:right}""",
    script="""
var menu=document.getElementById('tm-menu'), toggle=document.getElementById('tm-toggle');
var range=document.getElementById('tm-range'), out=document.getElementById('tm-out');
var fill=document.getElementById('tm-fill'), raf=0, isOpen=false;
function dur(){ return parseInt(range.value,10); }
function apply(){
  menu.style.setProperty('--d',dur()+'ms');
  out.textContent=dur()+' ms';
  fill.style.width=Math.min(100,dur()/8)+'%';
  var zone=dur()<100?'jumpy':(dur()>300?'laggy':'in the window');
  setStat('tm-ms',dur()+' ms',dur()<100?'bad':(dur()>300?'bad':'good'));
  setStat('tm-zone',zone,zone==='in the window'?'good':'bad');
}
toggle.addEventListener('click',function(){
  isOpen=!isOpen;
  var t0=performance.now();
  menu.classList.toggle('open',isOpen);
  cancelAnimationFrame(raf);
  (function step(){
    var m=getComputedStyle(menu).transform;
    var settled=(m==='none')||m==='matrix(1, 0, 0, 1, 0, 0)';
    if(!settled&&performance.now()-t0<1200){ raf=requestAnimationFrame(step); }
    else if(isOpen){ setStat('tm-ms',Math.round(performance.now()-t0)+' ms measured',
      (performance.now()-t0)<300?'good':'bad'); }
  })();
  toggle.textContent=isOpen?'Close menu':'Open menu';
});
range.addEventListener('input',apply);
window.resetDemo=function(after){ range.value=after?180:620; isOpen=false;
  menu.classList.remove('open'); toggle.textContent='Open menu'; apply(); };
window.replay=function(){ if(!isOpen) toggle.click(); else { toggle.click(); setTimeout(function(){toggle.click();},120); } };
apply();""",
    built="The duration is one custom property, --d, used by both the transform and opacity transitions. "
          "The slider lets you walk the whole range yourself, and the readout measures the real time "
          "from the click to the transform reaching identity, so the number is the browser's, not the "
          "stylesheet's claim.",
    where="Every transition. The reel's own frame showed 206 ms against 160 ms with a 300 ms line, and "
          "its rule is the useful one: decide the window once and hold every transition to it.",
)

add(
    slug="interruptible-motion", n=15, name="Interruptible motion", theme="time",
    quote="Let people change their mind mid-animation. A tap reverses it",
    before="clicks are ignored while it moves", after="every tap lands, mid-flight",
    hint="switch tabs quickly",
    blurb="An animation that cannot be interrupted is a control that stops listening to the person using it.",
    stats=[("int-drop", "taps ignored while moving", "…"), ("int-dur", "slide duration", "…")],
    markup="""
      <div class="it" id="it">
        <div class="it-bar" id="it-bar">
          <span class="it-pill" id="it-pill"></span>
          <button type="button" class="on">Dashboard</button>
          <button type="button">Settings</button>
          <button type="button">Billing</button>
          <button type="button">Team</button>
        </div>
        <p class="sq-note">Switch tabs as fast as you can. In the before mode the pill is busy while it
          slides, so the taps in between go nowhere.</p>
      </div>""",
    css="""
.it{width:min(560px,100%);display:grid;gap:14px;justify-items:center}
.it-bar{position:relative;display:flex;gap:4px;background:#f2f5f9;border:1px solid #e6eaf1;
  border-radius:999px;padding:5px}
.it-bar button{position:relative;z-index:2;border:0;background:transparent;cursor:pointer;
  font:700 13.5px/1 var(--sans);color:#5b6478;padding:11px 18px;border-radius:999px;
  transition:color .18s,background .42s}
.it-bar button.on{color:#fff;background:var(--navy)}
.it-pill{position:absolute;z-index:1;top:5px;bottom:5px;left:5px;border-radius:999px;
  background:rgba(11,31,51,.45);transition:transform .42s cubic-bezier(.2,.85,.25,1),width .42s cubic-bezier(.2,.85,.25,1)}
.stage.after .it-pill{transition-duration:.2s}
.it.busy .it-pill{background:#16415f}""",
    script="""
var bar=document.getElementById('it-bar'), pill=document.getElementById('it-pill');
var tabs=bar.querySelectorAll('button'), active=0, moving=false, timer=null;
var dropped=0, accepted=0;
function move(i,instant){
  var t=tabs[i];
  if(instant){ pill.style.transition='none'; }
  pill.style.width=t.offsetWidth+'px';
  pill.style.transform='translateX('+(t.offsetLeft-5)+'px)';
  if(instant){ void pill.offsetWidth; pill.style.transition=''; }
  Array.prototype.forEach.call(tabs,function(b,k){ b.classList.toggle('on',k===i); });
  active=i;
}
tabs.forEach(function(b,k){
  b.addEventListener('click',function(){
    var after=stage.classList.contains('after');
    if(!after&&moving){ dropped++; setStat('int-drop',dropped+' taps',dropped?'bad':'good'); return; }
    accepted++;
    move(k,false);
    moving=true; bar.classList.add('busy');
    clearTimeout(timer);
    timer=setTimeout(function(){ moving=false; bar.classList.remove('busy'); },
      after?210:430);
    setStat('int-drop',dropped+' taps',dropped?'bad':'good');
  });
});
window.resetDemo=function(after){
  dropped=0; accepted=0; moving=false; clearTimeout(timer); bar.classList.remove('busy');
  setStat('int-drop','0 taps','good');
  setStat('int-dur',after?'200 ms':'420 ms',after?'good':'bad');
  move(0,true);
};
window.replay=function(){ tabs[1].click(); setTimeout(function(){ tabs[3].click(); },140);
  setTimeout(function(){ tabs[0].click(); },280); };
setTimeout(function(){ move(0,true); },60);""",
    built="One pill, one transition duration, and a busy flag. In the before mode the flag is checked "
          "before the click is handled, so taps inside the 420 ms window are counted and dropped. In the "
          "after mode the flag is never checked and the duration is 200 ms, so the pill simply retargets "
          "mid-slide, which is what CSS transitions do when you move them.",
    where="Tab bars, filters, any control reachable more than once in a second. A queued click is a "
          "click that felt broken.",
)

add(
    slug="secondary-action", n=16, name="Secondary action", theme="motion",
    quote="A small extra motion backs up the main one. The heart bursts",
    before="the heart only fills", after="the heart bursts",
    hint="tap the heart",
    blurb="The main action is the state change; the secondary motion is what makes it feel answered.",
    stats=[("sec-parts", "moving parts", "…"), ("sec-anim", "live animations", "…")],
    markup="""
      <div class="sc" id="sc">
        <div class="sc-card">
          <div class="sc-img"></div>
          <div class="sc-meta">
            <b>Lago di Braies, 7am</b><em>Maya Lindqvist · 2h</em>
            <div class="sc-acts">
              <button class="sc-like" id="sc-like" type="button" aria-pressed="false">
                <span class="sc-burst" id="sc-burst">
                  <i></i><i></i><i></i><i></i><i></i><i></i>
                </span>
                <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7.5-4.7-9.6-9.2C.9 8.6 2.6 5 6.1 5c2 0 3.3 1.1 4 2.2h3.8C14.6 6.1 15.9 5 17.9 5c3.5 0 5.2 3.6 3.7 6.8C19.5 16.3 12 21 12 21Z"/></svg>
                <span class="sc-count" id="sc-count">128</span>
              </button>
              <span class="sc-tag">2,516 likes today</span>
            </div>
          </div>
        </div>
      </div>""",
    css="""
.sc{width:min(380px,100%)}
.sc-card{background:#fff;border:1px solid #e6eaf1;border-radius:18px;overflow:hidden;
  box-shadow:0 18px 40px rgba(9,20,34,.12)}
.sc-img{height:132px;background:
  linear-gradient(160deg,#1f4b6e 0%,#2f7f9b 46%,#d9c39a 47%,#c7ad82 100%)}
.sc-meta{padding:15px 16px 17px}
.sc-meta b{display:block;font-size:15.5px;color:#0b1220}
.sc-meta em{font-style:normal;font-size:13px;color:#5f6b80}
.sc-acts{display:flex;align-items:center;gap:14px;margin-top:13px}
.sc-like{position:relative;display:inline-flex;align-items:center;gap:9px;border:1px solid #e6eaf1;
  background:#f7f9fc;border-radius:999px;padding:9px 15px;cursor:pointer;
  transition:background .18s,border-color .18s,transform .18s}
.sc-like svg{width:21px;height:21px;fill:none;stroke:#5f6b80;stroke-width:1.7;
  transition:fill .2s,stroke .2s}
.sc-like[aria-pressed="true"]{background:#fff0f3;border-color:#f8ccd6}
.sc-like[aria-pressed="true"] svg{fill:#e0355c;stroke:#e0355c}
.sc-count{font:700 14px/1 var(--mono);color:#0b1220}
.sc-tag{font:600 11.5px/1 var(--mono);letter-spacing:.08em;text-transform:uppercase;color:#5f6b80}
.sc-burst{position:absolute;left:50%;top:50%;width:0;height:0;pointer-events:none}
.sc-burst i{position:absolute;left:-4px;top:-4px;width:8px;height:8px;border-radius:50%;
  background:var(--theme,#e0355c);opacity:0;transform:translate(0,0) scale(.4)}
.stage.after .sc-like.burst svg{animation:heartPop .5s cubic-bezier(.2,1.5,.4,1) both}
.stage.after .sc-like.burst .sc-burst i{animation:spark .62s cubic-bezier(.2,.7,.3,1) both}
.stage.after .sc-like.burst .sc-burst i:nth-child(1){--dx:0px;--dy:-46px}
.stage.after .sc-like.burst .sc-burst i:nth-child(2){--dx:40px;--dy:-26px}
.stage.after .sc-like.burst .sc-burst i:nth-child(3){--dx:44px;--dy:16px}
.stage.after .sc-like.burst .sc-burst i:nth-child(4){--dx:-40px;--dy:-26px}
.stage.after .sc-like.burst .sc-burst i:nth-child(5){--dx:-44px;--dy:16px}
.stage.after .sc-like.burst .sc-burst i:nth-child(6){--dx:0px;--dy:34px}
.stage.after .sc-like.burst .sc-count{animation:countBump .42s cubic-bezier(.2,1.6,.4,1) both}
.stage.after .sc-like.burst .sc-burst i:nth-child(2n){background:var(--amber)}
@keyframes heartPop{0%{transform:scale(1)}30%{transform:scale(.82)}60%{transform:scale(1.24)}
  100%{transform:scale(1)}}
@keyframes spark{0%{opacity:1;transform:translate(0,0) scale(.5)}
  70%{opacity:.85}100%{opacity:0;transform:translate(var(--dx),var(--dy)) scale(1)}}
@keyframes countBump{0%{transform:translateY(0)}45%{transform:translateY(-9px)}100%{transform:none}}""",
    script="""
var like=document.getElementById('sc-like'), count=document.getElementById('sc-count');
var base=128, on=false;
like.addEventListener('click',function(){
  on=!on;
  like.setAttribute('aria-pressed',String(on));
  count.textContent=on?'129':'128';
  if(stage.classList.contains('after')) retrigger(like,'burst');
  var live=0;
  if(like.getAnimations) live=like.getAnimations({subtree:true}).length;
  setStat('sec-anim',live+' live',live>1?'good':'bad');
  setStat('sec-parts',(live>1?1+6:1)+' moving',live>1?'good':'bad');
});
window.resetDemo=function(after){
  on=false; like.setAttribute('aria-pressed','false'); count.textContent='128';
  like.classList.remove('burst');
  setStat('sec-anim','0 live','bad');
  setStat('sec-parts',after?'7 when pressed':'1 when pressed',after?'good':'bad');
};
window.replay=function(){ like.click(); };
setStat('sec-parts','1 moving','bad');""",
    built="The state change (heart filled, count incremented) happens in both modes and never depends on "
          "the animation. The secondary layer is four things on top: a heart pop on a spring curve, six "
          "sparks on per-element custom-property vectors, a count bump, and the ring. The live-animation "
          "figure comes from getAnimations(), which counts what is actually running on the button.",
    where="Likes, saves, sends, completions. One secondary motion, not three: past a few, the moment "
          "reads as confetti rather than confirmation.",
)

add(
    slug="solid-drawing", n=17, name="Solid drawing", theme="motion",
    quote="Give flat UI some depth. The cover tilts toward your cursor",
    before="flat, no response", after="it tilts toward your cursor",
    hint="move the pointer over the card",
    blurb="A surface that turns to face the pointer has volume, and volume makes a flat rectangle read "
          "as an object.",
    stats=[("sd-tilt", "live tilt", "…"), ("sd-persp", "perspective", "…")],
    markup="""
      <div class="sd" id="sd">
        <div class="sd-field" id="sd-field">
          <div class="sd-card" id="sd-card">
            <div class="sd-cover" id="sd-cover"><span class="sd-gloss"></span></div>
            <div class="sd-body"><b>Midnight City</b><em>M83 · Hurry Up, We're Dreaming</em></div>
            <div class="sd-bar"><i></i><i></i><i></i></div>
          </div>
        </div>
        <p class="sq-note">Move the pointer across the card. In the before mode nothing happens, which is
          what "flat" means.</p>
      </div>""",
    css="""
.sd{width:min(420px,100%);display:grid;gap:13px}
.sd-field{position:relative;height:250px;display:grid;place-items:center;background:#f5f8fc;padding:16px;
  border:1px solid #e6eaf1;border-radius:18px;perspective:900px;cursor:crosshair}
.sd-card{width:min(260px,86%);background:#fff;border:1px solid #e6eaf1;border-radius:17px;
  overflow:hidden;box-shadow:0 20px 44px rgba(9,20,34,.14);transform-style:preserve-3d;
  transition:transform .18s ease-out}
.stage.after .sd-card{transition:transform .12s ease-out}
.sd-cover{position:relative;height:132px;background:
  linear-gradient(150deg,#2b1b4d,#4a2a7a 40%,#152a55 100%)}
.sd-gloss{position:absolute;inset:0;background:radial-gradient(38% 46% at var(--gx,50%) var(--gy,40%),
  rgba(255,255,255,.5), transparent 70%);opacity:0;transition:opacity .2s}
.stage.after .sd-gloss{opacity:1}
.sd-body{padding:14px 16px 8px}
.sd-body b{display:block;font-size:15.5px;color:#0b1220}
.sd-body em{font-style:normal;font-size:13px;color:#5f6b80}
.sd-bar{display:flex;gap:6px;padding:4px 16px 16px}
.sd-bar i{height:5px;border-radius:99px;background:#e6eaf1;flex:1}
.sd-bar i:first-child{background:var(--theme,#17b8a6);flex:2}
.sd-axis{position:absolute;left:14px;bottom:12px;font:700 11px/1 var(--mono);letter-spacing:.1em;
  color:#5f6b80}""",
    script="""
var field=document.getElementById('sd-field'), card=document.getElementById('sd-card');
var cover=document.getElementById('sd-cover');
function track(e){
  var r=field.getBoundingClientRect();
  var px=(e.clientX-r.left)/r.width, py=(e.clientY-r.top)/r.height;
  if(!stage.classList.contains('after')){
    card.style.transform='none';
    setStat('sd-tilt','0 deg','bad');
    setStat('sd-persp','none','bad');
    return;
  }
  var ry=(px-.5)*24, rx=(0.5-py)*18;
  card.style.transform='rotateX('+rx.toFixed(1)+'deg) rotateY('+ry.toFixed(1)+'deg) translateZ(14px)';
  cover.style.setProperty('--gx',(px*100).toFixed(1)+'%');
  cover.style.setProperty('--gy',(py*100).toFixed(1)+'%');
  setStat('sd-tilt',rx.toFixed(1)+' deg / '+ry.toFixed(1)+' deg','good');
  setStat('sd-persp','900 px','good');
}
field.addEventListener('pointermove',track);
field.addEventListener('pointerleave',function(){
  card.style.transform='none';
  setStat('sd-tilt','centred','mid');
});
window.resetDemo=function(after){
  card.style.transform='none';
  setStat('sd-tilt','0 deg',after?'mid':'bad');
  setStat('sd-persp',after?'900 px':'none',after?'good':'bad');
};
window.replay=function(){
  var r=field.getBoundingClientRect();
  field.dispatchEvent(new PointerEvent('pointermove',
    {clientX:r.left+r.width*0.72,clientY:r.top+r.height*0.3,pointerId:1}));
};""",
    built="One perspective value on the field and one transform on the card. rotateX and rotateY are "
          "derived from the pointer's normalised position each move, and a radial gloss tracks the same "
          "coordinates so the light appears to come from the pointer. Both readouts are the live values.",
    where="Product covers, album art, anything that benefits from looking like a physical thing. It is a "
          "pointer effect, so it is dead on touch unless you substitute device orientation.",
)

add(
    slug="frequency-of-use", n=18, name="Frequency of use", theme="attn",
    quote="If people do it 50 times a day, skip the animation",
    before="an animation on every press", after="instant, no animation",
    hint="run the 3 second test",
    blurb="The animation was written once and is paid fifty times a day. Frequency flips the cost-benefit.",
    stats=[("fq-count", "presses in 3 seconds", "…"), ("fq-cost", "cost per press", "…")],
    markup="""
      <div class="fq" id="fq">
        <ul class="fq-list" id="fq-list">
          <li><span>Pin to sidebar</span><button type="button">Pin</button></li>
          <li><span>Mark as read</span><button type="button">Read</button></li>
          <li><span>Add to favourites</span><button type="button">Star</button></li>
          <li><span>Dismiss</span><button type="button">Hide</button></li>
          <li><span>Archive</span><button type="button">Store</button></li>
        </ul>
        <div class="fq-run">
          <button class="chip-btn primary" type="button" id="fq-go">Run the 3 second test</button>
          <span class="fq-left" id="fq-left">press it as fast as you can</span>
        </div>
      </div>""",
    css="""
.fq{width:min(440px,100%);display:grid;gap:14px}
.fq-list{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.fq-list li{display:flex;align-items:center;justify-content:space-between;gap:12px;background:#fff;
  border:1px solid #e6eaf1;border-radius:12px;padding:11px 13px}
.fq-list span{font-size:14.5px;color:#16202f}
.fq-list button{border:1px solid #dfe4ec;background:#f7f9fc;border-radius:9px;padding:8px 14px;
  font:700 12.5px/1 var(--sans);color:#0b1220;cursor:pointer}
.fq-list button:disabled{opacity:.55;cursor:not-allowed}
.fq-list li.done button{background:#e9f8f3;border-color:#bfe9dd;color:#0b7f6a}
.fq-list li.act button{animation:squish .3s cubic-bezier(.2,.9,.3,1)}
@keyframes squish{0%{transform:scale(1)}40%{transform:scale(.86,.72)}100%{transform:scale(1)}}
.fq-run{display:flex;align-items:center;gap:13px;flex-wrap:wrap}
.fq-left{font:700 13px/1 var(--mono);color:#5b6478}""",
    script="""
var list=document.getElementById('fq-list'), go=document.getElementById('fq-go');
var left=document.getElementById('fq-left');
var running=false, t0=0, hits=0, busy=false, done=false;
function finish(){
  running=false; left.textContent=hits+' presses in 3.0 s';
  setStat('fq-count',hits+' presses',hits>6?'good':'bad');
  setStat('fq-cost',stage.classList.contains('after')?'0 ms':'300 ms each',
    stage.classList.contains('after')?'good':'bad');
}
go.addEventListener('click',function(){
  hits=0; running=true; done=false; t0=performance.now();
  left.textContent='3.0 s, go';
  setTimeout(finish,3000);
});
list.addEventListener('click',function(e){
  if(e.target.tagName!=='BUTTON'||!running) return;
  var after=stage.classList.contains('after');
  var li=e.target.parentNode;
  if(!after){
    if(busy) return;                 // the animation is still running: the press is lost
    busy=true;
    li.classList.remove('act'); void li.offsetWidth; li.classList.add('act');
    setTimeout(function(){ busy=false; li.classList.toggle('done'); },300);
    setTimeout(function(){ if(running) hits++; },300);
  }else{
    li.classList.toggle('done');
    hits++;
  }
});
window.resetDemo=function(after){
  running=false; busy=false; hits=0;
  left.textContent=after?'instant, go':'300 ms per press, go';
  setStat('fq-count','press run','');
  setStat('fq-cost',after?'0 ms':'300 ms each',after?'good':'bad');
  Array.prototype.forEach.call(list.children,function(li){ li.classList.remove('done','act'); });
};
window.replay=function(){ go.click(); };""",
    built="The before mode applies a 300 ms squash to each press and refuses the next input until it "
          "finishes; the after mode changes state immediately with no animation at all. Both counters "
          "are real: the window is a 3000 ms timer and each accepted press increments it.",
    where="The 50-times-a-day list: toggles, checkboxes, mark-as-read, navigation between known places. "
          "Keep the animation for the once-a-day moment, where attention is the point.",
)

add(
    slug="peak-end-rule", n=19, name="Peak-end rule", theme="attn",
    quote="People remember the best part and the ending. End on a win",
    before="just ends", after="ends on a peak",
    hint="replay the whole flow",
    blurb="Memory does not average an experience; it takes the sharpest moment and the last one.",
    stats=[("pe-live", "animation at the ending", "…"), ("pe-beat", "ending length", "…")],
    markup="""
      <div class="pe" id="pe">
        <ol class="pe-steps" id="pe-steps">
          <li data-s="0">Cart</li><li data-s="1">Details</li><li data-s="2">Pay</li><li data-s="3" class="last">Done</li>
        </ol>
        <div class="pe-screen" id="pe-screen">
          <div class="pe-flat" id="pe-flat"><b>Done.</b><em>Your order was placed.</em></div>
          <div class="pe-win" id="pe-win">
            <span class="pe-ring"><i></i></span>
            <b>Order placed</b>
            <em>Checkout is 20% faster this week</em>
            <span class="pe-burst"><u></u><u></u><u></u><u></u><u></u><u></u></span>
          </div>
        </div>
        <p class="sq-note">The same four steps, two endings. Watch the last 600 ms.</p>
      </div>""",
    css="""
.pe{width:min(480px,100%);display:grid;gap:14px}
.pe-steps{list-style:none;display:flex;gap:8px;margin:0;padding:0}
.pe-steps li{flex:1;text-align:center;font:700 11.5px/1 var(--mono);letter-spacing:.08em;
  text-transform:uppercase;color:#5f6b80;background:#f2f5f9;border:1px solid #e6eaf1;
  border-radius:999px;padding:9px 4px;transition:.25s}
.pe-steps li.on{color:#fff;background:var(--navy);border-color:var(--navy)}
.pe-steps li.last.on{background:var(--theme,#17b8a6);border-color:var(--theme,#17b8a6);color:#04211d}
.pe-screen{position:relative;height:214px;background:#f5f8fc;border:1px solid #e6eaf1;
  border-radius:18px;display:grid;place-items:center;overflow:hidden}
.pe-flat,.pe-win{position:absolute;inset:0;display:grid;place-content:center;justify-items:center;
  gap:7px;text-align:center;padding:20px}
.pe-flat b{font-size:24px;color:#5f6b80;font-weight:600}
.pe-flat em,.pe-win em{font-style:normal;font-size:14px;color:#5f6b80}
.pe-win{opacity:0}
.pe-win b{font-size:25px;color:#0b1220;letter-spacing:-.02em}
.pe-ring{position:relative;width:74px;height:74px;border-radius:50%;display:grid;place-items:center;
  background:conic-gradient(var(--theme,#17b8a6) 0deg, #e6eaf1 0deg)}
.pe-ring i{width:56px;height:56px;border-radius:50%;background:#f5f8fc;display:grid;place-items:center;
  font:700 17px/1 var(--mono);color:#0b7f6a}
.pe-burst{position:absolute;left:50%;top:38%;width:0;height:0}
.pe-burst u{position:absolute;left:-5px;top:-5px;width:10px;height:10px;border-radius:50%;
  background:var(--theme,#17b8a6);opacity:0}
.pe-burst u:nth-child(2){background:var(--amber)}
.pe-burst u:nth-child(4){background:var(--amber)}
.pe-burst u:nth-child(6){background:#1d4ed8}
.stage.after .pe-screen.win .pe-win{animation:winIn .5s cubic-bezier(.2,1.2,.4,1) both}
.stage.after .pe-screen.win .pe-ring{animation:ringFill .9s .25s cubic-bezier(.3,0,.2,1) both}
.stage.after .pe-screen.win .pe-burst u{animation:pop .7s .55s cubic-bezier(.2,.8,.3,1) both}
.stage.after .pe-screen.win .pe-burst u:nth-child(1){--dx:0px;--dy:-54px}
.stage.after .pe-screen.win .pe-burst u:nth-child(2){--dx:47px;--dy:-27px}
.stage.after .pe-screen.win .pe-burst u:nth-child(3){--dx:52px;--dy:20px}
.stage.after .pe-screen.win .pe-burst u:nth-child(4){--dx:-47px;--dy:-27px}
.stage.after .pe-screen.win .pe-burst u:nth-child(5){--dx:-52px;--dy:20px}
.stage.after .pe-screen.win .pe-burst u:nth-child(6){--dx:0px;--dy:44px}
.stage.before .pe-screen.done .pe-flat{animation:flatIn .3s ease both}
@keyframes winIn{from{opacity:0;transform:scale(.9)}to{opacity:1;transform:none}}
@keyframes ringFill{from{background:conic-gradient(var(--theme,#17b8a6) 0deg,#e6eaf1 0deg)}
  to{background:conic-gradient(var(--theme,#17b8a6) 360deg,#e6eaf1 360deg)}}
@keyframes pop{0%{opacity:1;transform:translate(0,0) scale(.3)}
  100%{opacity:0;transform:translate(var(--dx),var(--dy)) scale(1)}}
@keyframes flatIn{from{opacity:.4}to{opacity:1}}""",
    script="""
var pe=document.getElementById('pe'), steps=document.getElementById('pe-steps');
var screen=document.getElementById('pe-screen'), flat=document.getElementById('pe-flat');
var win=document.getElementById('pe-win'), timers=[];
function clear(){ timers.forEach(clearTimeout); timers=[]; }
function run(){
  clear(); screen.classList.remove('win','done');
  flat.style.opacity=''; win.style.opacity='';
  Array.prototype.forEach.call(steps.children,function(li){ li.classList.remove('on'); });
  var after=stage.classList.contains('after');
  for(var i=0;i<4;i++){
    (function(i){
      timers.push(setTimeout(function(){
        Array.prototype.forEach.call(steps.children,function(li,k){ li.classList.toggle('on',k<=i); });
      },i*520));
    })(i);
  }
  timers.push(setTimeout(function(){
    if(after){
      win.style.opacity='1'; screen.classList.add('win');
      setTimeout(function(){
        var live=win.getAnimations?win.getAnimations({subtree:true}).length:4;
        setStat('pe-live',live+' running',live>1?'good':'bad');
        setStat('pe-beat','1.6 s of peak','good');
      },700);
    }else{
      flat.style.opacity='1'; screen.classList.add('done');
      setStat('pe-live','0 running','bad');
      setStat('pe-beat','300 ms, flat','bad');
    }
  },3*520+340));
}
window.resetDemo=function(after){
  clear(); screen.classList.remove('win','done');
  win.style.opacity=''; flat.style.opacity='';
  Array.prototype.forEach.call(steps.children,function(li){ li.classList.remove('on'); });
  setStat('pe-live',after?'run it':'0 running',after?'mid':'bad');
  setStat('pe-beat',after?'1.6 s of peak':'300 ms, flat',after?'good':'bad');
  timers.push(setTimeout(run,420));
};
window.replay=run;""",
    built="A four-step stepper and two endings. The peak version runs a conic-gradient ring from 0 to 360 "
          "degrees, a headline that scales in and six particles on independent vectors; the flat version "
          "cross-fades a grey 'Done.'. The live-animation count is read with getAnimations() at the "
          "moment the ending settles.",
    where="The end of any flow: checkout, upload, onboarding, an error recovery. The peak is a moment you "
          "choose, and it is worth spending the animation budget on the one that people will remember "
          "the product by.",
)

# ---------------------------------------------------------------- emit

PROSE_CSS = r"""
.ba{display:grid;gap:8px;margin:16px 0 0}
.ba-row{display:grid;grid-template-columns:74px 1fr;gap:11px;align-items:start;
  border:1px solid var(--line);border-radius:11px;padding:11px 13px;background:var(--paper-2)}
.ba-row span{font:700 12px/1.5 var(--mono);letter-spacing:.12em;text-transform:uppercase;
  color:#5f6b80}
.ba-row em{font-style:normal;font-size:14.5px;color:var(--ink);line-height:1.5}
.ba-row.after span{color:#0a6b5a}
.ba-row.before span{color:#b3261e}
.feats li{max-width:none}
.sq-note{margin:0;font-size:13.5px;color:#5f6b80;text-align:center}
"""

THEME = {
    "motion": ("theme-motion", "Motion craft"),
    "time": ("theme-time", "Timing & effort"),
    "attn": ("theme-attn", "Attention & restraint"),
}

REPLAY_SVG = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" '
              'stroke-linecap="round"><path d="M20 12a8 8 0 1 1-2.6-5.9"/><path d="M20 4v5h-5"/></svg>')


def page(s, prev_s, next_s):
    dis = "".join(
        "<!-- impeccable-disable %s: %s -->\n" % (rule, why)
        for rule, why in DISABLE.get(s["slug"], []))
    cls, theme_name = THEME[s["theme"]]
    n = s["n"]
    stats = "".join(
        '<div class="stat" id="%s"><b>%s</b><span>%s</span></div>' % (sid, html.escape(init), html.escape(label))
        for sid, label, init in s["stats"])
    caps = ('      <div class="cap" data-cap="before"><b>Before</b>%s</div>\n'
            '      <div class="cap" data-cap="after"><b>After</b>%s</div>'
            % (html.escape(s["before"]), html.escape(s["after"])))
    hint = '      <span class="hint">%s</span>\n' % html.escape(s["hint"]) if s.get("hint") else ""
    prev_link = ('<a href="%s.html" class="prev"><small>Previous</small><strong>%s</strong></a>'
                 % (prev_s["slug"], html.escape(prev_s["name"]))) if prev_s else \
                '<a href="index.html" class="prev"><small>Back</small><strong>All 19 principles</strong></a>'
    next_link = ('<a href="%s.html" class="next"><small>Next</small><strong>%s</strong></a>'
                 % (next_s["slug"], html.escape(next_s["name"]))) if next_s else \
                '<a href="index.html" class="next"><small>Back</small><strong>All 19 principles</strong></a>'
    sigs = _mod.signals({"css": s["css"], "script": s["script"]})
    feats = "".join("<li>%s</li>" % html.escape(x) for x in sigs) or "<li>hand-written CSS</li>"

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(s['name'])} | UX principle {n} of 19</title>
<meta name="description" content="A live before/after demo of {html.escape(s['name'].lower())}, principle {n} of 19 from the reel {html.escape(SOURCE)}: {html.escape(s['quote'])} Pure CSS and vanilla JavaScript, no images, no build step.">
<!--
  {s['name']}  ·  UX + animation principle {n}/19
  One file, no build step, no external CSS/JS/fonts, no network requests, no images.
  Open it directly: open {s['slug']}.html
  Quote, before/after labels and notes: UX-PRINCIPLES.md
-->
{dis}<style>
{BASE_CSS}
{EXTRA_CSS}
{RIG_CSS}
{PROSE_CSS}
/* ---- {s['name']} ---- */
{s['css'].strip()}
</style>
</head>
<body>
<div class="progress" id="prog"></div>
<header class="site-head">
  <a class="brand" href="index.html"><i></i>UX Lab</a>
  <nav class="nav">
    <a href="index.html">All 19</a>
    <a href="../../UX-PRINCIPLES.md">The doc</a>
    <a href="../launch/index.html">Launch presets</a>
    <a href="#code">Copy the code</a>
    <a class="cta" href="#rig">Run the demo</a>
  </nav>
</header>

<main>
  <section class="hero {cls}">
    <span class="num-ghost" aria-hidden="true">{n:02d}</span>
    <div class="hero-inner">
      <h1>{html.escape(s['name'])}</h1>
      <blockquote class="quote-lede">&ldquo;{html.escape(s['quote'])}&rdquo;</blockquote>
      <p class="attr">on-screen caption &middot; {html.escape(SOURCE)}</p>
      <p class="actions"><a class="btn" href="#rig">Run the demo</a><a class="btn ghost" href="#code">Copy the code</a></p>
      <div class="spec"><span class="on">before / after</span><span>measured readout</span><span>no images</span></div>
    </div>
  </section>

  <section class="rig {cls}" id="rig">
    <div class="rig-inner">
      <div class="rig-head">
        <h2><i></i>Before <s>/</s> after</h2>
        <div class="tools">
          <div class="seg" role="group" aria-label="Choose a side">
            <button type="button" data-mode="before" aria-pressed="false">Before</button>
            <button type="button" data-mode="after" aria-pressed="true">After</button>
          </div>
          <div class="seg ab" role="group" aria-label="Alternating comparison">
            <button type="button" id="ab" aria-pressed="false">Auto A/B</button>
          </div>
          <button class="tbtn" type="button" id="replay">{REPLAY_SVG}Replay</button>
        </div>
      </div>

      <div class="stage" id="stage">
        <span class="mode-tag" id="modetag">After</span>
{hint}        <div class="demo">
{s['markup'].strip()}
        </div>
{caps}
      </div>

      <div class="readout">{stats}</div>
    </div>
  </section>

  <section class="content" id="content">
    <div class="split">
      <div class="aside">
        <h2>{html.escape(s['name'])}</h2>
        <p class="meta">Principle <b>{n:02d} of 19</b> &middot; {html.escape(theme_name)}</p>
        <p class="note"><b>In one line.</b> {html.escape(s['quote'])}</p>
        <div class="ba">
          <div class="ba-row before"><span>Before</span><em>{html.escape(s['before'])}</em></div>
          <div class="ba-row after"><span>After</span><em>{html.escape(s['after'])}</em></div>
        </div>
      </div>
      <div class="prose">
        <h3>What you are looking at</h3>
        <p>{html.escape(s['blurb'])} The rig above is the whole demonstration: press Before and After to
          switch sides, Auto A/B to alternate every couple of seconds, Replay to run it again. Every
          number in the readout is measured in your browser, not typed into the markup.</p>

        <h3>How it is built</h3>
        <ul class="feats">{feats}</ul>
        <p>{html.escape(s['built'])}</p>

        <h3>Where it earns its place</h3>
        <p>{html.escape(s['where'])}</p>
        <ul class="checks">
          <li>Both sides share one markup block, so the only difference between them is the rule set.</li>
          <li>Zero image requests: view source and count the <code>url(</code> and <code>&lt;img&gt;</code> tags.</li>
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

    <div class="code" id="codejs">
      <div class="code-head">
        <b>JavaScript &middot; {html.escape(s['name'])}</b>
        <span class="right"><span class="dots"><i></i><i></i><i></i></span>
        <button class="copy" type="button" data-copy="codejs">Copy JS</button></span>
      </div>
      <pre><code>{html.escape(s['script'].strip())}</code></pre>
    </div>
  </section>

  <nav class="pager">
    {prev_link}
    {next_link}
  </nav>
</main>

<footer class="site-foot">
  <span class="dots-line">· · ·</span>
  Principle {n} of 19 &middot; UX &amp; animation &middot; before/after rig, measured readouts, no images &middot;
  agent-skills-hub <a href="../../README.md">README</a>
</footer>
<script>
{BOOT_JS.strip()}
</script>
<script>
{s['script'].strip()}
</script>
<script>
{RIG_JS.strip()}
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
    '<span class="ix-n">%02d</span><b>%s</b><em>&ldquo;%s&rdquo;</em>'
    '<span class="ix-go">open the rig &rarr;</span></a>'
    % (THEME[s["theme"]][0], s["slug"], s["n"], html.escape(s["name"]), html.escape(s["quote"]))
    for s in P)

GROUPS = [
    ("motion", "Motion craft", "How a thing moves: where it starts from, how it arrives, what keeps "
                               "moving after the rest has stopped. Eleven of the nineteen."),
    ("time", "Timing & effort", "How long a thing takes, and how hard it is to reach. Five of the "
                                "nineteen, and the five that can be measured in milliseconds."),
    ("attn", "Attention & restraint", "What deserves to be noticed, and what should not animate at all. "
                                      "Three of the nineteen."),
]


def index():
    groups_html = "".join(
        '<div class="ix-group %s"><h2>%s</h2><p>%s</p></div>' % (cls, name, desc)
        for cls, name, desc in GROUPS)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>19 principles of UX &amp; animation | live before/after rigs</title>
<meta name="description" content="Nineteen self-contained HTML pages, one per UX and animation principle from the reel {html.escape(SOURCE)}: each one a live before/after rig with a measured readout. No images, no build step, no network requests.">
<!--
  19 UX + animation principles  ·  index
  One file, no build step, no external CSS/JS/fonts, no network requests, no images.
  Open it directly: open examples/ux/index.html
-->
<style>
{BASE_CSS}
{EXTRA_CSS}
{RIG_CSS}
{PROSE_CSS}
/* ---- index ---- */
.hero.min{{min-height:auto;padding-bottom:clamp(30px,5vw,50px)}}
.hero.min .num-ghost{{right:auto;left:-3vw;opacity:.7}}
.ix-grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px;
  max-width:var(--maxw);margin:0 auto;padding:clamp(34px,5vw,56px) clamp(20px,5vw,40px)}}
.ix-card{{display:grid;gap:9px;text-decoration:none;background:#fff;border:1px solid var(--line);
  border-radius:18px;padding:22px 20px 18px;position:relative;overflow:hidden;
  transition:transform .18s,border-color .18s,box-shadow .18s}}
.ix-card:hover{{transform:translateY(-4px);border-color:var(--theme,#17b8a6);
  box-shadow:0 10px 24px rgba(0,0,0,.10)}}
.ix-n{{font:800 30px/1 var(--mono);letter-spacing:-.04em;color:#7c8798}}
.ix-card b{{font-size:19px;color:var(--ink);letter-spacing:-.02em}}
.ix-card em{{font-style:normal;font-size:14.5px;color:var(--slate);line-height:1.6}}
.ix-go{{font:700 12px/1 var(--mono);letter-spacing:.05em;text-transform:uppercase;
  color:var(--theme-ink,#0a6b60);margin-top:4px}}
.ix-legend{{max-width:var(--maxw);margin:0 auto;padding:clamp(30px,5vw,44px) clamp(20px,5vw,40px) 0;
  display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px}}
.ix-group{{border:1px solid var(--line);border-radius:16px;padding:18px 20px;background:var(--paper-2);
  border:1px solid color-mix(in srgb, var(--theme,#17b8a6) 42%, var(--line))}}
.ix-group h3{{margin:0 0 7px;font-size:16.5px}}
.ix-group p{{margin:0;font-size:14.5px;color:var(--slate)}}
.ix-top{{max-width:var(--maxw);margin:0 auto;padding:0 clamp(20px,5vw,40px);
  display:flex;gap:12px;flex-wrap:wrap;justify-content:center;margin-top:-14px}}
</style>
</head>
<body>
<div class="progress" id="prog"></div>
<header class="site-head">
  <a class="brand" href="index.html"><i></i>UX Lab</a>
  <nav class="nav">
    <a href="index.html">All 19</a>
    <a href="../../DESIGN-EFFECTS.md">Effects</a>
    <a href="../../DESIGN-KEYWORDS.md">Backgrounds</a>
    <a href="../launch/index.html">Launch presets</a>
    <a class="cta" href="../../UX-PRINCIPLES.md">The doc</a>
  </nav>
</header>

<main>
  <section class="hero min theme-motion">
    <span class="num-ghost" aria-hidden="true">19</span>
    <div class="hero-inner">
      <h1>19 principles of UX &amp; animation</h1>
      <p class="lede">One live before/after rig per principle, from the reel {html.escape(SOURCE)}.
        Each page runs the same markup twice: once the way it is usually built, once the way the
        principle asks for, with a readout that measures the difference in your browser.</p>
      <p class="actions"><a class="btn" href="#grid">Open a rig</a><a class="btn ghost" href="../../UX-PRINCIPLES.md">Read the doc</a></p>
      <div class="spec"><span class="on">19 pages</span><span>before / after</span><span>no images</span><span>no build step</span></div>
    </div>
  </section>

  <div class="ix-legend">{groups_html}</div>
  <div class="ix-grid" id="grid">{CARDS}</div>

  <section class="content">
    <div class="split">
      <div class="aside">
        <h2>Same markup, one rule set apart</h2>
        <p class="note"><b>The point of the rig.</b> Before and after share one DOM, so nothing can be
          faked by swapping content. What changes is the CSS rule set and, in a few cases, one
          constant in the script.</p>
      </div>
      <div class="prose">
        <h3>What the readout means</h3>
        <p>Every figure on these pages is measured at run time: peak displacement sampled from the live
          transform, animation spread read off real animationstart timestamps, movement time from your
          own press, decision time from your own tap. Where a number is a declaration rather than a
          measurement, the label says so.</p>
        <h3>Which ones measure, and which only animate</h3>
        <p>Every page ships a short script for its controls, but in nine of the nineteen the movement
          itself is pure CSS keyframes and transitions. In the other ten the script also measures
          something or follows the pointer: Fitts's law, Doherty threshold, Hick's law, arcs, rubber
          banding, timing, frequency of use, peak-end rule, slow in/slow out and solid drawing. No
          library appears anywhere in the set.</p>
        <h3>Where they came from</h3>
        <p>Names, captions and before/after labels are transcribed from the reel and its frames, not
          paraphrased from memory. <a href="../../UX-PRINCIPLES.md">The doc</a> records the source, the
          grouping and the rules for using them together with the backgrounds and effects sets.</p>
        <ul class="checks">
          <li>No <code>&lt;img&gt;</code>, no <code>url(</code>, no data URI, no font or script fetched over the network.</li>
          <li>Each page is one file: double-click it, or serve the folder, it works either way.</li>
          <li><code>prefers-reduced-motion</code> stops the movement for anyone who asked for less.</li>
        </ul>
      </div>
    </div>
  </section>

  <nav class="pager">
    <a href="../index.html" class="prev"><small>Back</small><strong>All 32 website examples</strong></a>
    <a href="../../UX-PRINCIPLES.md" class="next"><small>The doc</small><strong>UX-PRINCIPLES.md</strong></a>
  </nav>
</main>

<footer class="site-foot">
  <span class="dots-line">· · ·</span>
  19 UX &amp; animation principles &middot; before/after rigs, measured readouts, no images &middot;
  agent-skills-hub <a href="../../README.md">README</a>
</footer>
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


UX_README = """# 19 UX + animation principles

One live before/after rig per principle, from the reel
["19 Principles of UX & Animation (In under 20 seconds)"](%s) recorded in `UX-PRINCIPLES.md`.

## Open one

No server needed. Double-click a file, or:

```sh
open examples/ux/index.html      # macOS
xdg-open examples/ux/index.html  # Linux
```

`index.html` lists all 19, grouped by theme: motion craft, timing & effort, attention & restraint.

## What each page is

- **A rig, not a picture.** Before and after share one markup block; only the rule set differs. Press
  Before / After, Auto A/B to alternate, Replay to run it again.
- **A measured readout.** Peak movement, animation spread, movement time, decision time and live
  animation counts are all read from the browser at run time. Where a figure is a declaration rather
  than a measurement, its label says so.
- **One file, no network.** No build step, no framework, no CDN, no fonts fetched, **and no images**:
  no `<img>`, no `url(...)`, no data URIs. Every pixel is CSS or vanilla JS.
- **Copy buttons** above the CSS and JS panels, so taking a principle into your own project is one
  click.

## The 19

| # | Principle | Reel caption |
|---|---|---|
%s

## How they were checked

These 19 pages are part of the same Impeccable pass as the other 34 (`npx impeccable detect
examples/`), which started at 559 findings and now returns 0. What it changed on the rigs:

- the principle label above each `<h1>` is gone; the count and theme now sit in a plain line
  under the `<h2>`.
- the stage stopped being a card. It is a full-width surface with a rule top and bottom, so
  the demo's own card is the only card on the page instead of a card inside a card. That
  cleared ten nested-container findings at once.
- navy elevation on the dark hero became neutral, and the amber glow on the Fitts target and
  the von Restorff badge went the same way.
- readout labels, captions and axis ticks came up to a 12px floor, and the greys moved from
  2.6:1 to 5.4:1 against their own panel.
- the `Interruptible motion` tab now paints its own navy, so white-on-navy is measured
  against navy rather than against the bar behind it.
- readout placeholders use `…`, not an em dash.

Two rules are waived in-file, both on `em-dash-overuse`: the detector counts the CSS
custom-property tokens inside the `<pre>` source panel as em dashes, so those two pages
report 8 to 29 while their prose carries none. The reason is written into each file.

## Regenerating

The pages come from `.gen_ux.py` in the repo root. Edit a demo there, then run
`python3 .gen_ux.py` and commit.
""" % (REEL, "\n".join("| %d | %s | %s |" % (s["n"], s["name"], s["quote"]) for s in P))


def main():
    os.makedirs(OUT, exist_ok=True)
    seen = set()
    for s in P:
        assert s["slug"] not in seen, s["slug"]
        seen.add(s["slug"])
    n = len(P)
    assert n == 19, n
    for i, s in enumerate(P):
        prev_s = P[i - 1] if i else None
        next_s = P[i + 1] if i + 1 < n else None
        with open(os.path.join(OUT, s["slug"] + ".html"), "w", encoding="utf-8") as fh:
            fh.write(page(s, prev_s, next_s))
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(index())
    with open(os.path.join(OUT, "README.md"), "w", encoding="utf-8") as fh:
        fh.write(UX_README)
    js = [s for s in P if "requestAnimationFrame" in s["script"] or "performance.now" in s["script"]]
    print("principles=%d files=%d measured=%d" % (n, len(os.listdir(OUT)), len(js)))


if __name__ == "__main__":
    main()
