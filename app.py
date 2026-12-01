import base64
import json
import os
import re
import time

import streamlit as st
import streamlit.components.v1 as components

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
st.set_page_config(page_title="Virtual Date 💌", page_icon="🎀", layout="centered")

# ---------------- EDIT ME ----------------
CFG = {
    "him": "babe",
    "notes": [
        "you're my favorite ummaahh",
        "i'd pick you every time",
        "you're gonna get anything you're dreaming of",
        "you're just gooodd batman",
        "i love youu",
    ],
    "finale": "You made it yayy I'm so proud of you for all this bullshit you're listening/seeing/idk taking in. My favorite view is right there reading this. AND omfg if this doesn't work I'm gonna be so pissed but if you're reading this then it's working and I'm santosham.",
}
CARS = {
    "The Tumbler":  {"img": "tumbler.jpg",     "clip": "tumblerr.mp4", "wait": 3.0, "color": "#8b95a7", "tag": "Built for war"},
    "1989 Classic": {"img": "classic1989.jpg", "clip": "1984.mp4",     "wait": 3.0, "color": "#f5c518", "tag": "The original"},
    "The Muscle":   {"img": "muscle.jpg",      "clip": "musclee.mp4",  "wait": 1.0, "color": "#ff6b9a", "tag": "Pure speed"},
}
SPOTS = {
    "Wayne Tower Skydeck": {
        "short": "Skydeck", "tag": "Above the whole city",
        "img": "place2.jpg",
        "svg": '<svg viewBox="0 0 100 120"><defs><linearGradient id="g1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05070c"/><stop offset="1" stop-color="#1c2a4a"/></linearGradient></defs><rect width="100" height="120" fill="url(#g1)"/><circle cx="15" cy="18" r="1" fill="#fff"/><circle cx="82" cy="12" r="1.2" fill="#fff"/><circle cx="70" cy="30" r="1" fill="#fff"/><rect x="6" y="72" width="22" height="48" fill="#0d121d"/><rect x="72" y="62" width="24" height="58" fill="#0d121d"/><rect x="38" y="30" width="24" height="90" fill="#0d121d" stroke="#2e3748"/><rect x="46" y="14" width="8" height="16" fill="#0d121d" stroke="#2e3748"/><line x1="50" y1="14" x2="50" y2="4" stroke="#93c5fd"/><circle cx="50" cy="4" r="2" fill="#ff6b9a"/><rect x="33" y="40" width="34" height="5" fill="#93c5fd" opacity=".8"/><rect x="42" y="56" width="4" height="5" fill="#ffd98a"/><rect x="54" y="56" width="4" height="5" fill="#ffd98a"/><rect x="42" y="74" width="4" height="5" fill="#ffd98a"/><rect x="54" y="90" width="4" height="5" fill="#ffd98a"/><rect x="12" y="82" width="3" height="4" fill="#ffd98a"/><rect x="80" y="76" width="3" height="4" fill="#ffd98a"/></svg>',
    },
    "Gotham Harbor Bridge": {
        "short": "Harbor Bridge", "tag": "Lights on the water",
        "img": "place3.webp",
        "svg": '<svg viewBox="0 0 100 120"><defs><linearGradient id="g2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05070c"/><stop offset="1" stop-color="#26204a"/></linearGradient></defs><rect width="100" height="120" fill="url(#g2)"/><circle cx="20" cy="16" r="1" fill="#fff"/><circle cx="76" cy="22" r="1.2" fill="#fff"/><rect y="84" width="100" height="36" fill="#0a1020"/><rect x="28" y="34" width="5" height="56" fill="#0d121d" stroke="#2e3748"/><rect x="67" y="34" width="5" height="56" fill="#0d121d" stroke="#2e3748"/><path d="M0 70 Q15 40 30 35 Q50 64 70 35 Q85 40 100 70" stroke="#93c5fd" fill="none" stroke-width="1.2"/><rect y="70" width="100" height="4" fill="#1e293b"/><line x1="40" y1="52" x2="40" y2="70" stroke="#93c5fd" stroke-width=".6"/><line x1="50" y1="56" x2="50" y2="70" stroke="#93c5fd" stroke-width=".6"/><line x1="60" y1="52" x2="60" y2="70" stroke="#93c5fd" stroke-width=".6"/><line x1="30" y1="92" x2="30" y2="104" stroke="#ffd98a" opacity=".4"/><line x1="70" y1="92" x2="70" y2="108" stroke="#ffd98a" opacity=".4"/><line x1="50" y1="90" x2="50" y2="100" stroke="#93c5fd" opacity=".3"/></svg>',
    },
    "Midnight Cliffside Lookout": {
        "short": "Cliffside", "tag": "Just us and the moon",
        "img": "place1.webp",
        "svg": '<svg viewBox="0 0 100 120"><defs><linearGradient id="g3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05070c"/><stop offset="1" stop-color="#2a2150"/></linearGradient></defs><rect width="100" height="120" fill="url(#g3)"/><circle cx="72" cy="28" r="12" fill="#f8fafc" opacity=".92"/><circle cx="68" cy="25" r="2.5" fill="#cbd5e1" opacity=".6"/><circle cx="16" cy="20" r="1" fill="#fff"/><circle cx="40" cy="12" r="1.2" fill="#fff"/><circle cx="90" cy="56" r="1" fill="#fff"/><polygon points="0,120 0,78 30,72 55,80 70,95 100,100 100,120" fill="#0d121d"/><rect x="14" y="66" width="14" height="5" rx="2" fill="#8b95a7"/><circle cx="28" cy="68" r="2" fill="#ffd98a"/><polygon points="28,68 44,62 44,74" fill="#ffd98a" opacity=".18"/></svg>',
    },
}
# -----------------------------------------

S = st.session_state
S.setdefault("step", "intro")
S.setdefault("car", "The Tumbler")
S.setdefault("spot", list(SPOTS)[0])


def path(name):
    return os.path.join(BASE_DIR, name)


def b64(name):
    with open(path(name), "rb") as f:
        return base64.b64encode(f.read()).decode()


def img_uri(name):
    ext = os.path.splitext(name)[1].lower().lstrip(".")
    mime = {"jpg": "jpeg", "jpeg": "jpeg", "png": "png", "webp": "webp", "avif": "avif"}.get(ext, "jpeg")
    return f"data:image/{mime};base64,{b64(name)}"


def go(step):
    S.step = step
    st.rerun()


def clear_below(n=8):
    """Streamlit keeps the old screen's leftovers visible while sleeping; blank them out."""
    for _ in range(n):
        st.empty()


def bat_logo():
    """Optional batman.svg logo; silently skipped if the file is missing."""
    if not os.path.exists(path("batman.svg")):
        return "🦇"
    with open(path("batman.svg"), encoding="utf-8") as f:
        svg = re.sub(r'\s(width|height)="[^"]*"', "", f.read())
    return f'<div style="text-align:center">{svg.replace("<svg", "<svg width=300 height=150", 1)}</div>'


# ---------------- STYLE ----------------
FONTS = "@import url('https://fonts.googleapis.com/css2?family=Quicksand:wght@500;700&family=Rajdhani:wght@600;700&family=Inter:wght@400;600&display=swap');"
BASE_CSS = """
header[data-testid="stHeader"], footer, #MainMenu { visibility: hidden; height: 0; }
div.stButton, div.stButton > button { width: 100% !important; }
"""
PINK = """
html, body, [class*="css"] { font-family: 'Quicksand', sans-serif; }
.stApp { background: linear-gradient(135deg, #ffdde1 0%, #ee9ca7 50%, #fbc2eb 100%); }
.cute-card { background: rgba(255,255,255,.92); padding: 32px 26px; border-radius: 28px; text-align: center;
  box-shadow: 0 12px 30px rgba(255,77,141,.18); border: 2px solid #fff; margin-bottom: 18px; }
div.stButton > button { background: linear-gradient(90deg,#ff758c,#ff7eb3); color: #fff !important; border: none;
  border-radius: 50px; padding: 14px 24px; font-weight: 700; box-shadow: 0 6px 15px rgba(255,117,140,.35); }
"""
DARK = """
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.stApp { background: radial-gradient(circle at top, #1c2436 0%, #090b10 85%); }
.bat-card { background: rgba(20,24,33,.94); padding: 24px 20px; border-radius: 16px; text-align: center; color: #e2e8f0;
  border: 1.5px solid #2e3748; margin-bottom: 16px;
  box-shadow: 0 12px 35px rgba(0,0,0,.75), 0 0 18px rgba(245,197,24,.12); }
.bat-card h2 { font-family: 'Rajdhani', sans-serif; color: #f8fafc; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 8px; }
.bat-card p { color: #cbd5e1; line-height: 1.6; margin: 0; }
div.stButton > button { background: linear-gradient(180deg,#1e2533,#131722); color: #f8fafc !important;
  border: 1.5px solid #384358; border-radius: 10px; padding: 12px 8px; font-weight: 600; transition: all .2s; }
div.stButton > button:hover { border-color: #f5c518; color: #f5c518 !important; transform: translateY(-2px); }

/* photo cards (cars + spots) */
.spot-wrap { position: relative; border-radius: 14px; overflow: hidden; border: 1.5px solid #384358; margin-bottom: 8px; }
.spot-pic { width: 100%; height: 150px; object-fit: cover; display: block; }
.spot-wrap svg { width: 100%; height: 150px; display: block; }
.car-ph { height: 150px; display: flex; align-items: center; justify-content: center; font-size: 3rem; background: #131722; }
.spot-cap { position: absolute; left: 0; right: 0; bottom: 0; padding: 28px 12px 10px; text-align: left; color: #f8fafc;
  background: linear-gradient(transparent, rgba(5,7,12,.92)); }
.spot-cap b { display: block; font-family: 'Rajdhani', sans-serif; font-size: 1.1rem; letter-spacing: .8px; text-transform: uppercase; }
.spot-cap span { font-size: .8rem; color: #cbd5e1; }
.card-gap { margin-bottom: 16px; }
"""
st.markdown(f"<style>{FONTS}{BASE_CSS}{PINK if S.step == 'intro' else DARK}</style>", unsafe_allow_html=True)

# ---------------- CANVAS SCENES ----------------
DRIVE_HTML = """
<canvas id="c" style="width:100%;height:230px;display:block;border-radius:14px;border:2px solid #f5c518;background:#05070c"></canvas>
<script>
const c=document.getElementById("c"),x=c.getContext("2d"),r=devicePixelRatio||1;
const W=c.clientWidth,H=230;c.width=W*r;c.height=H*r;x.setTransform(r,0,0,r,0,0);
const SCALE=0.6;
const mph=__SPEED__,spd=mph/60*SCALE,col="__COLOR__",hz=H*.42,cx=W/2;
let off=0,last=performance.now();
const B=Array.from({length:16},(_,i)=>({s:i%2?1:-1,p:(i+1)/16,k:.6+Math.random()*.7}));
function f(now){
  const dt=Math.max(0,Math.min(now-last,50))/1000;last=now;
  const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,"#05070c");g.addColorStop(1,"#182238");
  x.fillStyle=g;x.fillRect(0,0,W,H);
  x.fillStyle="#0c0f17";x.beginPath();x.moveTo(cx-6,hz);x.lineTo(cx+6,hz);x.lineTo(W*.95,H);x.lineTo(W*.05,H);x.fill();
  off=(off+dt*spd*2)%1;x.fillStyle=col;
  for(let i=0;i<8;i++){const p1=((i+off)/8)**2,p2=((i+off+.4)/8)**2,y1=hz+p1*(H-hz),y2=hz+p2*(H-hz);
    x.fillRect(cx-1-p1*5,y1,2+p1*10,Math.max(1,y2-y1));}
  B.sort((a,b)=>a.p-b.p).forEach(b=>{
    b.p+=dt*spd;if(b.p>1.25){b.p=.04;b.k=.6+Math.random()*.7;}
    const p=b.p,bw=p*90,bh=p*H*1.5*b.k,by=hz+p*(H-hz)*.9,bx=b.s<0?cx-p*W*.5-bw:cx+p*W*.5;
    x.fillStyle="#0d121d";x.fillRect(bx,by-bh,bw,bh);x.strokeStyle="#1e293b";x.strokeRect(bx,by-bh,bw,bh);
    x.fillStyle="rgba(245,197,24,.55)";const ws=Math.max(2,6*p*1.4),gap=ws*2.4;
    for(let y=by-bh+gap;y<by-gap;y+=gap)for(let q=bx+ws;q<bx+bw-ws*2;q+=gap)if(((q*7+y*13)|0)%3)x.fillRect(q,y,ws,ws*1.2);
  });
  const gl=x.createRadialGradient(cx,hz+10,0,cx,hz+10,W*.5);gl.addColorStop(0,"rgba(255,240,180,.18)");gl.addColorStop(1,"transparent");
  x.fillStyle=gl;x.fillRect(0,0,W,H);
  x.fillStyle="#07090f";x.strokeStyle=col;x.lineWidth=2;x.beginPath();
  x.moveTo(0,H);x.lineTo(W*.2,H*.78);x.lineTo(W*.8,H*.78);x.lineTo(W,H);x.closePath();x.fill();x.stroke();
  x.fillStyle="#cbd5e1";x.font="700 13px monospace";x.textAlign="left";x.fillText(mph+" MPH",14,24);
  requestAnimationFrame(f);
}
requestAnimationFrame(f);
</script>
"""

EXIT_HTML = """
<style>html,body{margin:0;background:transparent}</style>
<canvas id="c" style="width:100%;height:260px;display:block;border-radius:14px;border:2px solid #2e3748;background:#05070c"></canvas>
<script>
const c=document.getElementById("c"),x=c.getContext("2d"),r=devicePixelRatio||1;
const W=c.clientWidth,H=260;c.width=W*r;c.height=H*r;
const col="__COLOR__",hz=H*.44,cx=W/2,T=2500,t0=performance.now();let last=t0,dist=0;
const sm=(a,b,t)=>{t=Math.min(1,Math.max(0,(t-a)/(b-a)));return t*t*(3-2*t)};
const stars=Array.from({length:50},()=>({x:Math.random()*W,y:Math.random()*hz,r:Math.random()*1.4+.4}));
const B=Array.from({length:16},(_,i)=>({s:i%2?1:-1,p:(i+1)/16,k:.6+Math.random()*.7}));
const sky=Array.from({length:22},(_,i)=>({x:W/21*i-8,w:W/19+6,h:30+Math.abs(Math.sin(i*2.3))*70}));
const L=Array.from({length:26},(_,i)=>({a:i/26*6.283,ph:Math.random(),len:.5+Math.random()*.5}));
function bat(px,py,k){x.beginPath();x.moveTo(px,py-3*k);x.lineTo(px+3*k,py-6*k);x.lineTo(px+4*k,py-2*k);x.lineTo(px+14*k,py-6*k);
  x.quadraticCurveTo(px+9*k,py+1*k,px+5*k,py+5*k);x.lineTo(px,py+2*k);x.lineTo(px-5*k,py+5*k);
  x.quadraticCurveTo(px-9*k,py+1*k,px-14*k,py-6*k);x.lineTo(px-4*k,py-2*k);x.lineTo(px-3*k,py-6*k);x.closePath();x.fill();}
function f(now){
  const t=Math.min((now-t0)/T,1),dt=Math.min(now-last,50);last=now;
  const vx=cx+sm(.35,.85,t)*W*.3,spd=1.2+t*2.8;
  x.setTransform(r,0,0,r,0,0);
  const sh=(1-sm(.5,1,t))*3;x.translate((Math.random()-.5)*sh,(Math.random()-.5)*sh);
  const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,"#05070c");g.addColorStop(1,"#1c2a4a");
  x.fillStyle=g;x.fillRect(-5,-5,W+10,H+10);
  x.fillStyle="#fff";stars.forEach(s=>{x.globalAlpha=.3+.5*Math.random();x.beginPath();x.arc(s.x,s.y,s.r,0,6.3);x.fill();});x.globalAlpha=1;
  const rise=sm(.35,.95,t),sx0=(vx-cx)*.6;
  x.fillStyle="rgba(147,197,253,"+(.1*rise)+")";x.beginPath();x.moveTo(vx-8,hz);x.lineTo(vx+8,hz);x.lineTo(vx+60,hz-H*.5*rise);x.lineTo(vx-60,hz-H*.5*rise);x.fill();
  sky.forEach((b,i)=>{const h=b.h*rise;x.fillStyle="#0a0f1a";x.fillRect(b.x+sx0,hz-h,b.w,h);
    x.fillStyle="rgba(255,217,138,.8)";if(i%2==0&&h>14)x.fillRect(b.x+sx0+5,hz-h+8,3,4);if(i%3==0&&h>30)x.fillRect(b.x+sx0+12,hz-h+20,3,4);});
  x.fillStyle="#0c0f17";x.beginPath();x.moveTo(vx-6,hz);x.lineTo(vx+6,hz);x.lineTo(vx+W*.45,H);x.lineTo(vx-W*.45,H);x.fill();
  x.fillStyle=col;dist+=dt/1000*spd*1.5;const off=dist%1;
  for(let i=0;i<8;i++){const p1=((i+off)/8)**2,p2=((i+off+.4)/8)**2,y1=hz+p1*(H-hz),y2=hz+p2*(H-hz);
    x.fillRect(vx-1-p1*5,y1,2+p1*10,Math.max(1,y2-y1));}
  B.sort((a,b)=>a.p-b.p).forEach(b=>{
    b.p+=dt/1000*spd;if(b.p>1.25){b.p=.04;b.k=.6+Math.random()*.7;}
    const p=b.p,bw=p*90,bh=p*H*1.5*b.k,by=hz+p*(H-hz)*.9,bx=b.s<0?vx-p*W*.5-bw:vx+p*W*.5;
    x.fillStyle="#0d121d";x.fillRect(bx,by-bh,bw,bh);x.strokeStyle="#1e293b";x.strokeRect(bx,by-bh,bw,bh);
    x.fillStyle="rgba(255,217,138,.55)";const ws=Math.max(2,8*p),gap=ws*2.4;
    for(let y=by-bh+gap;y<by-gap;y+=gap)for(let q=bx+ws;q<bx+bw-ws*2;q+=gap)if(((q*7+y*13)|0)%3)x.fillRect(q,y,ws,ws*1.2);});
  x.lineWidth=1.3;L.forEach(l=>{const q=(now/350*(1+t*2)+l.ph)%1,d1=q*W*.6,d2=d1+W*.12*l.len*(1+t*2);
    x.strokeStyle="rgba(200,220,255,"+(.28*(1-q))+")";x.beginPath();
    x.moveTo(vx+Math.cos(l.a)*d1,hz+Math.sin(l.a)*d1*.6);x.lineTo(vx+Math.cos(l.a)*d2,hz+Math.sin(l.a)*d2*.6);x.stroke();});
  const p=.1+sm(.1,.7,t)*1.5,sw=p*W*.5,shh=p*H*.3,sx=vx+p*W*.28-sw/2,sy=hz-p*H*.34;
  if(t<.8){x.shadowColor="#34d399";x.shadowBlur=18*p;
    x.fillStyle="#1e293b";x.fillRect(sx+sw*.15,sy+shh,Math.max(2,p*5),p*H*.5);x.fillRect(sx+sw*.8,sy+shh,Math.max(2,p*5),p*H*.5);
    x.fillStyle="#0b6b3a";x.fillRect(sx,sy,sw,shh);x.shadowBlur=0;x.strokeStyle="#f8fafc";x.lineWidth=Math.max(1,p*2);x.strokeRect(sx,sy,sw,shh);
    x.fillStyle="#f8fafc";x.textAlign="center";x.font="700 "+Math.max(6,p*18)+"px sans-serif";x.fillText("EXIT 7",sx+sw/2,sy+shh*.45);
    x.font="600 "+Math.max(5,p*11)+"px sans-serif";x.fillText("Overlook  \u25B8",sx+sw/2,sy+shh*.8);}
  const hb=x.createLinearGradient(0,H*.8,0,hz);hb.addColorStop(0,"rgba(255,240,190,.25)");hb.addColorStop(1,"rgba(255,240,190,0)");
  x.fillStyle=hb;x.beginPath();x.moveTo(W*.18,H*.82);x.lineTo(vx-14,hz);x.lineTo(vx+14,hz);x.lineTo(W*.82,H*.82);x.fill();
  x.fillStyle="#07090f";x.strokeStyle=col;x.lineWidth=2;
  x.beginPath();x.moveTo(0,H*.58);x.lineTo(W*.07,H*.8);x.lineTo(0,H*.86);x.closePath();x.fill();x.stroke();
  x.beginPath();x.moveTo(W,H*.58);x.lineTo(W*.93,H*.8);x.lineTo(W,H*.86);x.closePath();x.fill();x.stroke();
  const hg=x.createLinearGradient(0,H*.76,0,H);hg.addColorStop(0,"#161c2a");hg.addColorStop(1,"#05070c");
  x.fillStyle=hg;x.beginPath();x.moveTo(0,H);x.lineTo(W*.1,H*.84);x.lineTo(W*.3,H*.76);x.lineTo(W*.7,H*.76);x.lineTo(W*.9,H*.84);x.lineTo(W,H);x.closePath();x.fill();x.stroke();
  x.strokeStyle="rgba(148,163,184,.35)";x.lineWidth=1.2;
  x.beginPath();x.moveTo(cx-W*.05,H*.76);x.lineTo(cx-W*.1,H);x.moveTo(cx+W*.05,H*.76);x.lineTo(cx+W*.1,H);x.stroke();
  x.shadowColor=col;x.shadowBlur=14;x.fillStyle=col;bat(cx,H*.9,2.2);x.shadowBlur=0;
  [W*.2,W*.8].forEach(hx=>{x.fillStyle="rgba(255,244,200,.95)";x.shadowColor="#fff4c8";x.shadowBlur=16;
    x.beginPath();x.ellipse(hx,H*.86,12,4.5,0,0,6.3);x.fill();x.shadowBlur=0;});
  x.textAlign="left";x.font="600 14px sans-serif";x.fillStyle="#e2e8f0";x.fillText("Taking the exit to the overlook...",14,24);
  x.fillStyle="#cbd5e1";x.font="700 13px monospace";x.fillText(Math.round(90+t*110)+" MPH",14,44);
  x.fillStyle=col;x.fillRect(0,H-4,W*t,4);
  if(t>.8){x.fillStyle="rgba(9,11,16,"+((t-.8)/.2)+")";x.fillRect(-5,-5,W+10,H+10);}
  if(t<1)requestAnimationFrame(f);
}
requestAnimationFrame(f);
</script>
"""

SIGNAL_HTML = """
<style>
#wrap{position:relative}
canvas{width:100%;height:340px;display:block;border-radius:14px;border:2px solid #f5c518;background:#05070c;touch-action:none;cursor:none}
#hud{position:absolute;top:10px;left:12px;color:#f5c518;font:700 14px monospace;background:rgba(7,9,15,.8);padding:3px 10px;border:1px solid #f5c518;border-radius:8px}
#fin{position:absolute;inset:0;display:none;align-items:center;justify-content:center;text-align:center;padding:24px;
  background:rgba(7,9,15,.88);border-radius:14px;color:#e2e8f0;font-family:sans-serif;animation:i .8s ease}
@keyframes i{from{opacity:0}to{opacity:1}}
#fin h2{color:#f9a8d4;margin:0 0 8px;font-size:1.2rem;font-weight:600}#fin p{margin:0;line-height:1.5;color:#cbd5e1;font-size:.95rem}
</style>
<div id="wrap"><canvas id="c"></canvas><div id="hud">FOUND 0 / 5</div>
<div id="fin"><div><h2 id="fh"></h2><p id="fp"></p></div></div></div>
<script>
const NOTES=__NOTES__,BG_SRC="__BG_IMG__",c=document.getElementById("c"),x=c.getContext("2d"),r=devicePixelRatio||1;
const W=c.clientWidth,H=340;c.width=W*r;c.height=H*r;x.setTransform(r,0,0,r,0,0);
const R=Math.min(70,W*.18),lx=W/2,ly=H-8,hits=new Set();let p={x:lx,y:ly},active=false;
const POS=[[.28,.20],[.72,.22],[.50,.38],[.28,.54],[.72,.54]];
const N=NOTES.map((t,i)=>({t,x:W*POS[i%POS.length][0],y:H*POS[i%POS.length][1]}));
const S=Array.from({length:60},()=>({x:Math.random()*W,y:Math.random()*H*.7,r:Math.random()*1.6+.4,ph:Math.random()*6.3}));
const C=Array.from({length:20},(_,i)=>({x:W/19*i-6,w:W/17+8,h:40+Math.abs(Math.sin(i*1.9))*80}));

let bgReady=false;
const bg=new Image();
if(BG_SRC){bg.onload=()=>{bgReady=true;};bg.src=BG_SRC;}

function drawCover(img){
  const ir=img.width/img.height,cr=W/H;
  let dw=W,dh=H,dx=0,dy=0;
  if(ir>cr){dw=H*ir;dx=(W-dw)/2;}else{dh=W/ir;dy=(H-dh)/2;}
  x.drawImage(img,dx,dy,dw,dh);
}

function mv(e){active=true;const b=c.getBoundingClientRect(),t=e.touches?e.touches[0]:e;p.x=t.clientX-b.left;p.y=Math.min(t.clientY-b.top,H*.8);e.preventDefault();}
c.addEventListener("pointermove",mv);c.addEventListener("pointerdown",mv);c.addEventListener("touchmove",mv,{passive:false});
function done(){document.getElementById("fh").textContent="Mission complete, __HIM__.";
  document.getElementById("fp").textContent="__FINALE__";
  setTimeout(()=>document.getElementById("fin").style.display="flex",1000);}
function f(){
  const t=Date.now()/600;
  if(bgReady){
    drawCover(bg);
    x.fillStyle="rgba(5,7,12,.45)";
    x.fillRect(0,0,W,H);
  }else{
    const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,"#05070c");g.addColorStop(1,"#182238");
    x.fillStyle=g;x.fillRect(0,0,W,H);
    S.forEach(s=>{x.fillStyle=`rgba(255,255,255,${.3+.7*Math.abs(Math.sin(t+s.ph))})`;x.beginPath();x.arc(s.x,s.y,s.r,0,6.3);x.fill();});
  }
  x.fillStyle="rgba(245,197,24,.14)";x.beginPath();x.moveTo(lx-14,ly);x.lineTo(lx+14,ly);x.lineTo(p.x+R,p.y);x.lineTo(p.x-R,p.y);x.fill();
  const sp=x.createRadialGradient(p.x,p.y,0,p.x,p.y,R);sp.addColorStop(0,"rgba(255,235,150,.55)");sp.addColorStop(1,"rgba(245,197,24,0)");
  x.fillStyle=sp;x.beginPath();x.arc(p.x,p.y,R,0,6.3);x.fill();
  const k=R/70,bx=p.x,by=p.y;x.fillStyle="rgba(7,9,15,.8)";x.beginPath();
  x.moveTo(bx,by-6*k);x.lineTo(bx+6*k,by-12*k);x.lineTo(bx+9*k,by-4*k);x.lineTo(bx+28*k,by-12*k);
  x.quadraticCurveTo(bx+18*k,by+2*k,bx+10*k,by+10*k);x.lineTo(bx,by+4*k);x.lineTo(bx-10*k,by+10*k);
  x.quadraticCurveTo(bx-18*k,by+2*k,bx-28*k,by-12*k);x.lineTo(bx-9*k,by-4*k);x.lineTo(bx-6*k,by-12*k);x.fill();
  x.textAlign="center";x.font="700 13px sans-serif";
  x.save();
  x.shadowColor="rgba(5,7,12,.92)";
  x.shadowBlur=8;
  const maxW=W*.42;
  N.forEach((n,i)=>{const d=Math.hypot(n.x-p.x,n.y-p.y);
    if(active&&d<R*.8&&!hits.has(i)){hits.add(i);document.getElementById("hud").textContent=`FOUND ${hits.size} / ${N.length}`;if(hits.size===N.length)done();}
    const a=hits.has(i)?Math.max(.55,1-d/(R*2)):0;
    x.fillStyle=`rgba(249,168,212,${a})`;
    const words=n.t.split(" "),lines=[];let line="";
    for(const w of words){const test=line?line+" "+w:w;if(x.measureText(test).width>maxW&&line){lines.push(line);line=w;}else{line=test;}}
    lines.push(line);
    const lh=16,startY=n.y-((lines.length-1)*lh)/2;
    lines.forEach((ln,li)=>x.fillText(ln,n.x,startY+li*lh));
  });
  x.restore();
  if(!bgReady){
    C.forEach((b,i)=>{x.fillStyle="#090c14";x.fillRect(b.x,H-b.h,b.w,b.h);x.fillStyle="rgba(245,197,24,.45)";
      if(i%2==0)x.fillRect(b.x+6,H-b.h+12,4,5);if(i%3==0)x.fillRect(b.x+14,H-b.h+26,4,5);});
  }
  x.fillStyle="#f5c518";x.beginPath();x.ellipse(lx,ly,14,6,0,0,6.3);x.fill();
  requestAnimationFrame(f);
}
f();
</script>
"""

# ---------------- STEPS ----------------
# INTRO
if S.step == "intro":
    st.markdown("""
<div class="cute-card">
  <div style="font-size:3rem">💌</div>
  <h2 style="font-size:1.2rem;color:#e57399;font-weight:500">I've no work absolutely (lie undhi anko) hehe open it when you've no pani too hahhah✨</h2>
  <p style="color:#f48fb1">The entire thing is sponsored by gemini, claude and me tweaking whatever i want and they made it work thanks to AI BUT idea was mine code ee anthaaa raadhu hehe</p>
</div>""", unsafe_allow_html=True)
    if st.button("Click to invade 🦇 (that's a bat btw)", key="btn_intro"):
        go("car")

# PICK A CAR
elif S.step == "car":
    st.markdown(f"""<div class="bat-card">{bat_logo()}
  <h2 style="font-size:1rem">Choose a Batmobile</h2>
  <p>You gotta save the world, umm but not rn sry cuz you're w me so which one? And I've got a fav one there we'll if you picked the same one</p></div>""", unsafe_allow_html=True)

    cols = st.columns(len(CARS))
    for i, (col, (name, car)) in enumerate(zip(cols, CARS.items())):
        with col:
            if os.path.exists(path(car["img"])):
                art = f'<img class="spot-pic" src="{img_uri(car["img"])}">'
            else:
                art = '<div class="car-ph">🦇</div>'
            st.markdown(
                f'<div class="spot-wrap">{art}<div class="spot-cap"><b>{name}</b><span>{car.get("tag", "Tap to ride")}</span></div></div>',
                unsafe_allow_html=True,
            )
            if st.button(f"Drive {name}", key=f"car_{i}"):
                S.car = name
                go("clip")

# CAR CLIP
elif S.step == "clip":
    car = CARS[S.car]
    if os.path.exists(path(car["clip"])):
        st.markdown(f"""<div class="bat-card" style="padding:20px">
  <h2 style="font-size:1.4rem">🦇 Good pick eh! less go out in {S.car}...</h2>
  <video autoplay muted playsinline style="width:100%;border-radius:12px;border:1.5px solid #f5c518">
    <source src="data:video/mp4;base64,{b64(car['clip'])}" type="video/mp4"></video></div>""", unsafe_allow_html=True)
        clear_below()
        time.sleep(car["wait"])
    go("cockpit")

# SPEED
elif S.step == "cockpit":
    st.markdown(f"""<div class="bat-card" style="padding:16px 20px">
  <h2 style="font-size:1.4rem;margin-bottom:4px">🎛️ {S.car} cockpit</h2>
  <p>Change the speed and watch Gotham blur past you zooommm. (side comments: looks like a kindergarten road graphics ngl so funny ok continue)</p></div>""", unsafe_allow_html=True)
    speed = st.slider("⚡ Speed (MPH)", 40, 200, 95, 5)
    components.html(DRIVE_HTML.replace("__SPEED__", str(speed)).replace("__COLOR__", CARS[S.car]["color"]), height=240)
    if st.button("Ok now take the exit so we could somewhere in the Gotham city 🌃 (no funny graphics anymore ig)", key="btn_exit_trigger"):
        go("exit")

# EXIT GRAPHICS
elif S.step == "exit":
    st.markdown("""<div class="bat-card" style="padding:16px 20px">
  <h2 style="font-size:1.4rem;margin-bottom:4px">Taking the exit...</h2>
  <p>Hold on tight.</p></div>""", unsafe_allow_html=True)
    components.html(EXIT_HTML.replace("__COLOR__", CARS[S.car]["color"]), height=270)
    clear_below()
    time.sleep(2.5)
    go("spot")

# PICK A SPOT
elif S.step == "spot":
    st.markdown("""<div class="bat-card"><h2>Pick our final stop</h2>
  <p>So where do you feel like going huh! sad its just virtual ^^ </p></div>""", unsafe_allow_html=True)
    for i, (name, spot) in enumerate(SPOTS.items()):
        if os.path.exists(path(spot["img"])):
            art = f'<img class="spot-pic" src="{img_uri(spot["img"])}">'
        else:
            art = spot["svg"]
        st.markdown(
            f'<div class="spot-wrap">{art}<div class="spot-cap"><b>{spot["short"]}</b><span>{spot["tag"]}</span></div></div>',
            unsafe_allow_html=True,
        )
        if st.button(f"Park at {spot['short']} 📍", key=f"spot_{i}"):
            S.spot = name
            go("arrive")
        st.markdown('<div class="card-gap"></div>', unsafe_allow_html=True)

# ARRIVE AT SPOT (BEFORE CLOUDS)
elif S.step == "arrive":
    spot = SPOTS[S.spot]

    if os.path.exists(path(spot["img"])):
        pic = f'<img src="{img_uri(spot["img"])}" style="width:100%;max-height:230px;object-fit:cover;border-radius:12px;margin-bottom:14px;border:1.5px solid #384358;">'
    else:
        pic = f'<div style="max-height:200px;overflow:hidden;border-radius:12px;margin-bottom:14px;">{spot["svg"]}</div>'

    if S.car == "The Tumbler":
        car_note = "You actually picked my fav car too The Tumbler hahah ilyyyy"
    else:
        car_note = f"awwww, <b>{S.car}</b> is an amazing car, but The Tumbler was my favorite"

    st.markdown(f"""<div class="bat-card" style="padding:22px 20px">
  {pic}
  <h2 style="font-size:1.3rem;margin-bottom:3px">We made it to {S.spot} 🌃</h2>
  <p style="color:#f9a8d4;font-size:1.0rem;">{car_note}</p>
</div>""", unsafe_allow_html=True)

    if st.button("We'll go and on the Bat-Signal now 🔦", key="btn_signal_start"):
        go("signal")


# SPECIAL MESSAGE NOTES
elif S.step == "signal":
    st.markdown(f"""<div class="bat-card" style="padding:16px 20px">
  <h2 style="font-size:1.4rem;margin-bottom:4px">Now we're at {S.spot} yayyyy so cute haha🦇</h2>
  <p>Sweep the Bat-Signal across the clouds.</p></div>""", unsafe_allow_html=True)

    bg_file = "skybg.webp" if os.path.exists(path("skybg.webp")) else SPOTS.get(S.spot, {}).get("img", "")
    bg_uri = img_uri(bg_file) if bg_file and os.path.exists(path(bg_file)) else ""

    html = (
        SIGNAL_HTML.replace("__NOTES__", json.dumps(CFG["notes"]))
        .replace("__BG_IMG__", bg_uri)
        .replace("__HIM__", CFG["him"])
        .replace("__FINALE__", CFG["finale"])
        .replace("__CAR__", S.car)
        .replace("__SPOT__", S.spot)
    )
    components.html(html, height=360)
    
    if st.button("Do you wanna do again? don't its the same thing just chini change lol only car video diff🔄", key="btn_replay"):
        go("car")
