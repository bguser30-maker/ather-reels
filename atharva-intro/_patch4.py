import io
p = r'C:\Users\MY PC\Documents\edits\ather-reels\atharva-intro\index.html'
s = io.open(p, encoding='utf-8').read()

# 1) inject camera/track helpers after stage grab
anchor = "  const st = $('stage');\n"
helpers = anchor + """
  const cam=(id,sc,x=0,y=0,rot=0)=>{
    const el=$(id); if(!el)return;
    el.style.transform=`translate3d(${x}px,${y}px,0) scale(${sc}) rotate(${rot}deg)`;
  };
  const track=(t,keys)=>{
    if(t<=keys[0][0])return keys[0][1];
    for(let i=1;i<keys.length;i++){
      if(t<=keys[i][0]){
        const a=keys[i-1],b=keys[i];
        const pr=(t-a[0])/(b[0]-a[0]);
        const e=pr<0.5?2*pr*pr:1-Math.pow(-2*pr+2,2)/2;
        return a[1]+(b[1]-a[1])*e;
      }
    }
    return keys[keys.length-1][1];
  };
"""
assert anchor in s
s = s.replace(anchor, helpers, 1)

start = s.index("  /* S1 */")
endmark = "  } else $('flood').style.opacity=0;"
end = s.index(endmark) + len(endmark)

new = r"""  /* ================= S1 — words build, push-in, red floods from RIGHT ================= */
  const s1on = win('s1',0,2.04,0,0.02);
  if(s1on){
    cam('c1', track(T,[[0,1.0],[2.04,1.06]]), 0, track(T,[[0,0],[2.04,-10]]));
    const ws=[$('w0'),$('w1'),$('w2'),$('w3')];
    const t0=[0.10,0.66,0.78,0.90];
    ws.forEach((el,i)=>{
      const p=inv(T,t0[i],t0[i]+0.30);
      el.style.opacity=p;
      el.style.filter=`blur(${(1-p)*9}px)`;
      el.style.transform=`translateY(${(1-p)*22}px) scale(${lerp(1.08,1,easeOut(p))})`;
    });
    const em=[['e0',1.34],['e1',1.50],['e2',1.64]];
    em.forEach(([id,t])=>{
      const p=inv(T,t,t+0.38);
      const el=$(id); el.style.opacity=p;
      el.style.transform=`scale(${lerp(0.4,1,back(p))}) rotate(${lerp(-14,0,p)}deg)`;
    });
    $('s1s').style.opacity=0.85*inv(T,1.70,1.90);
    /* red wipes in from the RIGHT edge leftwards; text persists on top */
    const rf=inv(T,1.80,2.06);
    $('rf1').style.clipPath=`inset(0 0 0 ${lerp(100,0,easeOut(rf))}%)`;
  }

  /* ================= S2 — name types letter-by-letter under continuous zoom ================= */
  const s2on = win('s2',2.02,4.55,0.0,0.0);
  if(s2on){
    cam('c2', track(T,[[2.02,1.0],[3.85,1.17],[4.55,1.09]]), 0, track(T,[[2.02,0],[3.85,-18]]));
    const grow=easeOut(inv(T,2.02,2.40));
    const bl=$('bloom');
    bl.style.transform=`scale(${lerp(0.40,1,grow)})`;
    bl.style.filter=`blur(${lerp(60,0,grow)}px)`;
    const l1=inv(T,2.06,2.34);
    const e1=$('l1'); e1.style.opacity=l1; e1.style.filter=`blur(${(1-l1)*10}px)`;
    /* typing */
    const A="Atharva", B="Khare";
    const na=Math.floor(clamp((T-2.46)/0.058,0,A.length));
    $('nm1').textContent=A.slice(0,na);
    $('nm1').style.opacity=na>0?1:0;
    const nb=Math.floor(clamp((T-2.90)/0.058,0,B.length));
    $('nm2').textContent=B.slice(0,nb);
    $('nm2').style.opacity=nb>0?1:0;
    const ag=inv(T,3.56,3.88);
    const ag1=$('age'); ag1.style.opacity=ag; ag1.style.filter=`blur(${(1-ag)*8}px)`;
    ag1.style.transform=`translateY(${(1-ag)*14}px)`;
    const sp=inv(T,3.34,3.70);
    $('sp1').style.opacity=sp; $('sp1').style.transform=`scale(${lerp(0.4,1,back(sp))}) rotate(${sp*40}deg)`;
    $('sp2').style.opacity=sp*0.9;
    /* red DRAINS away, white shows through */
    $('s2').style.opacity=1-inv(T,4.26,4.55);
  }

  /* ================= S3 — app icons ORBIT the pill, spin into the card ================= */
  const s3on = win('s3',4.55,5.45,0,0.06);
  if(s3on){
    const pin=inv(T,4.58,4.90);
    const pill=$('pill3');
    pill.style.opacity=pin;
    pill.style.transform=`translate(-50%,-50%) scale(${lerp(0.86,1,back(pin))})`;
    const orb=$('orbit3');
    const spin=(T-4.55)*30;
    orb.style.transform=`translate(50%,50%) rotate(${spin}deg)`;
    const R=360;
    const angs=[-90,-18,54,126,198];
    const ics=[$('ic0'),$('ic1'),$('ic2'),$('ic3'),$('ic4')];
    ics.forEach((el,i)=>{
      const t=4.58+i*0.13;
      const pp=inv(T,t,t+0.40);
      const a=angs[i]*Math.PI/180;
      const x=Math.cos(a)*R, y=Math.sin(a)*R;
      el.style.opacity=pp;
      el.style.transform=`translate(-50%,-50%) translate(${x}px,${y}px) scale(${lerp(0.5,1,back(pp))}) rotate(${-spin*0.5}deg)`;
    });
    $('ring').style.opacity=0.9*pin;
    const mb=inv(T,5.16,5.45);
    orb.style.filter=`blur(${mb*6}px)`;
    $('ring').style.filter=`blur(${mb*5}px)`;
    $('s3').style.opacity=1-inv(T,5.34,5.45);
  }

  /* ================= S4 — card counts + scales up, then collapses to a point ================= */
  const s4on = win('s4',5.45,7.32,0.04,0.0);
  if(s4on){
    const pin=inv(T,5.48,5.86);
    const card=$('card4');
    card.style.opacity=pin;
    const grow=track(T,[[5.48,0.88],[6.55,1.07]]);
    const zout=inv(T,6.5,7.26);
    card.style.transform=`scale(${Math.max(0.001, grow*(1-easeIn(zout)))})`;
    card.style.filter = zout>0?`blur(${zout*9}px)`:'none';
    const bl4=$('bloom4');
    const bg=inv(T,6.55,7.18);
    bl4.style.opacity=bg*0.96;
    bl4.style.transform=`scale(${lerp(0.2,1.6,easeOut(bg))})`;
    const k=inv(T,5.82,6.5);
    $('fill4').style.width=(8+46*k)+'%';
    $('knob4').style.left=(8+46*k)+'%';
    $('s4').style.opacity=1-inv(T,7.16,7.32)*0.5;
  }

  /* ================= S5 — line types while panning right, then slides off LEFT ================= */
  const s5on = win('s5',7.32,8.98,0,0.06);
  if(s5on){
    const p=inv(T,7.40,7.56);
    const el=$('type5');
    el.textContent=typedText(T,TYPE5W,TYPE5T);
    el.parentElement.style.opacity=p;
    const car=$('car5');
    car.style.opacity=(T<8.72?(0.55+0.45*Math.sin(T*9)):0);
    const px=track(T,[[7.32,0],[8.30,74],[8.52,74],[8.98,-660]]);
    cam('c5', track(T,[[7.32,1.0],[8.30,1.09],[8.98,1.09]]), px, 0);
    $('s5').style.opacity=1-inv(T,8.56,8.9);
  }

  /* ================= S6 — pill enters bottom-left, whole frame pans LEFT ================= */
  const s6on = win('s6',8.98,15.55,0,0.0);
  if(s6on){
    const qin=easeOut(inv(T,8.98,9.42));
    const search=$('search6');
    search.style.opacity=Math.min(1,inv(T,8.98,9.06)*3);
    search.style.transform=`translate(${(1-qin)*-240}px,${(1-qin)*200}px) scale(${lerp(0.66,1,qin)})`;
    const Q="What am I building?";
    const n=Math.floor(clamp((T-9.05)/0.032,0,Q.length));
    $('q6').textContent=Q.slice(0,n);
    $('crt6').style.opacity=(T<9.9?(0.5+0.5*Math.sin(T*10)):1);
    cam('c6', track(T,[[8.98,1.02],[15.55,1.08]]), track(T,[[8.98,0],[15.55,-175]]), 0);
    const sh=$('shots6'); sh.style.opacity=0.5*inv(T,9.4,10.2);
    sh.style.transform=`scale(${lerp(1.06,1.0,inv(T,9.4,15.5))})`;
    const CAPW = ["I've","been","doing","what","I","enjoy","most:","editing","videos."];
    const CAPT = [9.07,9.15,9.30,9.58,9.70,9.83,10.15,10.94,11.20];
    const cap=$('cap6');
    if(cap.dataset.built!=='1'){
      cap.innerHTML = CAPW.map((w,i)=>`<span data-i="${i}"${i>=7?' class="em"':''}>${w}</span>`).join(' ');
      cap.dataset.built='1';
    }
    const cp=inv(T,9.05,9.25);
    cap.style.opacity=cp;
    cap.style.filter=`blur(${(1-cp)*8}px)`;
    cap.querySelectorAll('span').forEach((s,i)=>{
      const pp=inv(T,CAPT[i],CAPT[i]+0.16);
      s.style.opacity=pp;
      s.style.filter=`blur(${(1-pp)*7}px)`;
      s.style.transform=`translateY(${(1-pp)*10}px)`;
    });
    const chips=[['ch0',13.25],['ch1',14.07],['ch2',14.58]];
    chips.forEach(([id,t])=>{
      const pp=inv(T,t,t+0.36);
      const el=$(id); el.style.opacity=pp;
      el.style.transform=`translateY(${(1-pp)*34}px) scale(${lerp(0.9,1,back(pp))})`;
    });
    const big=inv(T,14.62,15.0);
    $('ch2').style.transform=`scale(${lerp(1,1.55,easeOut(big))})`;
    $('ch2').style.transformOrigin='50% 50%';
    const f1=inv(T,15.05,15.34);
    const fl=$('flood');
    if(f1>0 && T<15.56){
      fl.style.opacity=1;
      fl.style.clipPath=`circle(${lerp(3,140,easeIn(f1))}% at 50% 84%)`;
    } else fl.style.opacity=0;
    $('s6').style.opacity=1-inv(T,15.3,15.55);
  } else $('flood').style.opacity=0;"""

s = s[:start] + new + s[end:]
io.open(p, 'w', encoding='utf-8').write(s)
print('seek S1-S6 rewritten; file len', len(s))
