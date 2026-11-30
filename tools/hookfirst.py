#!/usr/bin/env python3
"""Convert a hybrid Short page (src.html or built short.html) to hook-first: no Phil intro, bold pop captions, 3.6 s Phil end card with George CTA "Like and subscribe" (assets/cta/cta.mp3).
Usage: hookfirst.py in.html out.html"""
import re,sys
s=open(sys.argv[1]).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a));s=s.replace(a,b)
rep("OFF=7.0","OFF=0.0");rep("T1=6.15,T2=7.05","T1=-9,T2=-8")
s=re.sub(r"(VO=OFF\+0\.15(?:,B=[^,]+)?,D=)([^;]+);",lambda m:m.group(1)+"("+m.group(2)+")+3.6;",s,count=1)
rep("ALI.characters.forEach","[].forEach");rep("s2.start(0)","0")
rep("bus.gain.setValueAtTime(.08,0);bus.gain.setValueAtTime(.08,4.9);bus.gain.linearRampToValueAtTime(.42,T2);","")
rep("for(let t=4.9;","for(let t=0;");rep("for(let t=4.9+beat*2;","for(let t=beat*2;")
rep("nz(T1+.05,.75,.22,'bandpass',500,4200);nz(T1+.55,.25,.12,'highpass',2500);osc(80,T2-.05,.35,.25,45);","")
rep("cu.length>=5","cu.length>=3")
i=s.index("function captions(t){");j=s.index("\n",i)
s=s[:i]+r"""function endcard(t){const T0=D-3.6,k=ease(seg(t,T0,T0+.35));x.save();x.globalAlpha=k;x.fillStyle='#ece3cc';x.fillRect(0,0,W,H);x.restore();x.save();x.globalAlpha=k;x.translate(W/2,640);x.rotate(-.03);const pw=400,ph=pw*1458/1088;x.fillStyle='#faf7ef';x.fillRect(-pw/2-22,-ph/2-22,pw+44,ph+110);x.drawImage(PH[PH.length-1],-pw/2,-ph/2,pw,ph);hand('The Efficiency Edge',0,ph/2+66,46,INK);x.restore();
 x.save();x.globalAlpha=k;hand('LIKE & SUBSCRIBE',W/2,1110,92,RED);hand('for more case files like this',W/2,1190,54,INK);x.restore();
 const lk=spring(t-T0-.5,14,.45);if(t>T0+.5){x.save();x.translate(330,1400);x.scale(lk,lk);x.fillStyle='#fff';x.strokeStyle=INK;x.lineWidth=5;x.beginPath();x.roundRect(-120,-70,240,140,70);x.fill();x.stroke();x.fillStyle=t>T0+1.1?'#2a6df4':INK;x.font='900 70px Sans';x.textAlign='center';x.fillText('\u{1F44D}',-50,24);x.font='900 46px Sans';x.fillText('LIKE',40,16);x.restore();}
 const sk=spring(t-T0-1.2,14,.45);if(t>T0+1.2){const on=t>T0+2.0;x.save();x.translate(730,1400);x.scale(sk,sk);x.fillStyle=on?'#888':'#e62117';x.beginPath();x.roundRect(-190,-70,380,140,70);x.fill();x.fillStyle='#fff';x.font='900 50px Sans';x.textAlign='center';x.fillText(on?'SUBSCRIBED':'SUBSCRIBE',0,18);x.restore();}
 if(t>T0+1.9&&t<T0+2.4){const c=ease(seg(t,T0+1.9,T0+2.1));x.save();x.translate(lerp(980,760,c),lerp(1600,1430,c));x.fillStyle='#fff';x.strokeStyle=INK;x.lineWidth=4;x.beginPath();x.moveTo(0,0);x.lineTo(0,70);x.lineTo(18,52);x.lineTo(34,84);x.lineTo(46,78);x.lineTo(30,46);x.lineTo(54,46);x.closePath();x.fill();x.stroke();x.restore();}}
function captions(t){if(t<VO||t>D-3.6)return;let ci=-1;CH.forEach((c,i)=>{if(t>=c[0].t)ci=i;});if(ci<0)return;const c=CH[ci];if(t>c[c.length-1].t+1.0)return;x.save();x.font='900 80px Sans';x.textAlign='center';x.lineJoin='round';const ws=c.map(o=>o.w.toUpperCase());const sp=x.measureText(' ').width+26;const tot=ws.map(w=>x.measureText(w).width+sp).reduce((a,b)=>a+b,0)-sp;const sc=Math.min(1,960/tot);x.translate(W/2,1690);x.scale(sc,sc);let px=-tot/2;
 ws.forEach((w,i)=>{const ww=x.measureText(w).width;const cur=t>=c[i].t&&(i==c.length-1||t<c[i+1].t);const num=/[0-9%$]|PERCENT|TRILLION|ONE|TWO|THREE|FOUR|FIVE|SIX|SEVEN|EIGHT|NINE|TEN|TWENTY|THIRTY|FORTY|FIFTY|SIXTY|SEVENTY|EIGHTY|NINETY|BILLION|MILLION|HUNDRED|THOUSAND/.test(w);const col=num?'#5df07a':(cur?'#ffd84a':'#ffffff');const pop=cur?1+.14*(1-clamp((t-c[i].t)/.15)):1;x.save();x.translate(px+ww/2,0);x.scale(cur?1.1*pop:1,cur?1.1*pop:1);x.strokeStyle='#111';x.lineWidth=16;x.strokeText(w,0,0);x.fillStyle=col;x.fillText(w,0,0);x.restore();px+=ww+sp;});x.restore();}"""+s[j:]
k=s.rindex(" captions(t)");s=s[:k]+" if(t>D-3.6)endcard(t);captions(t)"+s[k+12:]
import base64,os
CTA=base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','cta','cta.mp3'),'rb').read()).decode()
k=s.index("if(stem!=='bg'){")
s=s[:k]+"if(stem!=='bg'){const bc=await ctx.decodeAudioData(Uint8Array.from(atob('"+CTA+"'),c=>c.charCodeAt(0)).buffer);const sc=ctx.createBufferSource();sc.buffer=bc;sc.connect(out);sc.start(D-3.35);}"+s[k:]
open(sys.argv[2],'w').write(s)
