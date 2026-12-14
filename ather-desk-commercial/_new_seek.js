function seek(T){
  /* ---------- camera: push, punch-in, zoom-through, impact shake ---------- */
  let cam, shx=0, shy=0;
  if(T<9.73){
    const open=eo(inv(T,0.0,2.0));
    const punch=Math.sin(Math.PI*inv(T,2.90,3.75));
    const fz=eo(inv(T,7.10,7.95));
    cam=1.0+0.02*open+0.075*punch+0.12*fz;
  } else if(T<10.4){
    cam=lerp(1.15,1.02,eo(inv(T,9.73,10.4)));
    const amp=7*(1-inv(T,9.73,9.97));
    shx=Math.sin(T*74)*amp; shy=Math.cos(T*61)*amp;
  } else if(T<13.3){
    cam=lerp(1.02,1.05,eo(inv(T,10.4,13.3)));
    shx=Math.sin(T*0.7)*3; shy=Math.cos(T*0.6)*3;
  } else {
    cam=lerp(1.05,1.0,eo(inv(T,13.3,14.77)));
  }
  $('stage').style.transform=`translate(${shx}px,${shy}px) scale(${cam})`;

  /* ---------- background glow ---------- */
  const calmdim=eio(inv(T,7.10,7.90));
  $('bgGlow').style.transform=`translate(${Math.sin(T*.22)*12}px,${Math.cos(T*.19)*10}px) scale(${1.03+.04*Math.sin(T*.33)})`;
  $('bgGlow').style.opacity=String((1-0.6*calmdim));
  $('dim').style.opacity=String(calmdim);

  /* ---------- open phrase ---------- */
  const phraseOut=eo(inv(T,0.85,1.75));
  const pScale=lerp(1,1.08,eo(inv(T,0.0,0.45)))+0.22*phraseOut;
  const pOp=inv(T,0.0,0.26)*(1-inv(T,0.95,1.70));
  $('phrase').style.opacity=String(pOp);
  $('phrase').style.transform=`scale(${pScale}) translateY(${lerp(0,-30,phraseOut)}px)`;
  const ws=[...$('phrase').querySelectorAll('.w')];
  ws.forEach((w,i)=>{
    const a=eo(inv(T,0.02+i*0.09,0.32+i*0.09));
    w.style.clipPath=`inset(${(1-a)*100}% 0 0 0)`;
    w.style.transform=`translateY(${lerp(34,0,a)}px) translateX(${lerp(i===2?40:-18,0,a)}px)`;
  });

  /* ---------- orbit cards ---------- */
  const implode=ein(inv(T,2.97,3.60));
  cardEls.forEach((el,i)=>{
    const spawn=eo(inv(T,0.30+i*0.085,1.25+i*0.085));
    const ang=(i*60 + (T*22)) * D2R;
    const r=BASE*(spawn)*(1-implode);
    const x=Math.cos(ang)*r, y=Math.sin(ang)*r;
    const sc=(0.30+0.70*spawn)*(1-implode);
    const rot=Math.sin(T*0.7+i)*5;
    el.style.transform=`translate(-50%,-50%) translate(${x}px,${y}px) scale(${sc}) rotate(${rot}deg)`;
    el.style.opacity=String(clamp(spawn)*(1-implode*1.02));
    const glow=clamp(spawn)*(0.4+implode);
    el.style.boxShadow=`0 0 ${16+44*glow}px rgba(43,78,255,${0.24+0.5*glow})`;
  });
  odias.forEach((el,i)=>{
    const spawn=eo(inv(T,0.6+i*0.2,1.5+i*0.2));
    const ang=((i*120+70) + T*30)*D2R;
    const r=(BASE*0.72)*spawn*(1-implode);
    const x=Math.cos(ang)*r, y=Math.sin(ang)*r;
    el.style.transform=`translate(-50%,-50%) translate(${x}px,${y}px) rotate(${45+T*40}deg) scale(${(0.7+0.3*Math.sin(T*3+i))*(1-implode)})`;
    el.style.opacity=String(clamp(spawn)*(1-implode));
  });

  /* ---------- core: mark -> square -> caret -> pill ---------- */
  const mg=eo(inv(T,3.42,3.66));
  const sq=eio(inv(T,3.62,3.82));
  const ca=eio(inv(T,3.80,3.95));
  const pl=eio(inv(T,3.95,4.35));
  const flood=eio(inv(T,7.20,7.90));
  const panelHold=eo(inv(T,7.90,8.30));
  const recede=eio(inv(T,9.45,9.72));

  let w=96*mg, h=96*mg, rad=26;
  w=lerp(w,26,sq); h=lerp(h,26,sq); rad=lerp(rad,6,sq);
  w=lerp(w,4,ca);  h=lerp(h,36,ca); rad=lerp(rad,3,ca);
  w=lerp(w,560,pl); h=lerp(h,90,pl); rad=lerp(rad,999,pl);

  const submit=clickP(T,6.50,6.92);
  const cyOff=lerp(0,-210,panelHold);
  let coreScale=(1-0.03*submit);
  coreScale*=(1-0.12*recede);
  const breathe=1+0.012*Math.sin((T-8)*2.0)*pl;

  const visible=T<9.73;
  const core=$('core');
  core.style.display=visible?'flex':'none';
  if(visible){
    core.style.width=w+'px'; core.style.height=h+'px'; core.style.borderRadius=rad+'px';
    core.style.left='50%'; core.style.top=(CY+cyOff)+'px';
    core.style.transform=`translate(-50%,-50%) scale(${coreScale*breathe})`;
    core.style.background=mix(mix('#2B4EFF','#131824',pl),'#2B4EFF',flood);
    core.style.boxShadow= pl>0.5 ? `0 18px 50px rgba(0,0,0,${0.4*pl}), 0 0 0 1px rgba(43,78,255,${0.5*(1-flood)})` : `0 0 26px rgba(43,78,255,.55)`;
    const dm=clamp(mg*(1-sq));
    $('diamond').style.opacity=String(dm);
    $('diamond').style.transform=`translate(-50%,-50%) scale(${0.6+0.4*mg})`;
    const pillShow=pl;
    $('pillText').style.opacity=String(pillShow);
    const typedN=clamp(Math.floor((T-4.30)/0.066),0,TYPED.length);
    $('typed').textContent=TYPED.slice(0,typedN);
    const phOp=(typedN===0 && pillShow>0.2)?1:0;
    $('ph').style.opacity=String(phOp);
    $('ph').style.display=typedN===0?'inline':'none';
    const blink=(Math.sin(T*Math.PI*2.4)>-0.2)?1:0;
    const caretOn=(T>4.25&&T<6.52)?blink:0;
    $('caret').style.opacity=String(caretOn*pillShow);
    $('typed').style.color=mix('#e9edf3','#ffffff',flood);
    const chk=spring(inv(T,6.52,6.92));
    $('checkMark').style.opacity=String(chk);
    $('checkMark').style.transform=`translateY(-50%) scale(${0.4+0.6*chk})`;
  }

  /* ---------- mission panel ---------- */
  const panel=$('panel');
  const panelIn=eo(inv(T,7.95,8.45));
  const pShow=T>=7.95 && T<9.72;
  panel.style.display=pShow?'block':'none';
  if(pShow){
    panel.style.left=`${CX-362}px`;
    panel.style.top=`360px`;
    const psc=lerp(1.04,1,panelIn)*(1-0.06*recede);
    panel.style.transform=`translateY(${lerp(40,0,panelIn)}px) scale(${psc})`;
    panel.style.opacity=String(panelIn*(1-recede));
    const climbP=eo(inv(T,8.20,9.05));
    $('climb').style.height=(climbP*100)+'%';
    const rows=[...panel.querySelectorAll('.row')];
    rows.forEach((r,i)=>{
      r.style.top=(i*88)+'px';
      const th=(i+1)/3.0;
      const a=clamp((climbP-(th-0.16))/0.16);
      r.style.clipPath=`inset(${(1-a)*100}% 0 0 0)`;
      r.style.transform=`translateY(${lerp(10,0,a)}px)`;
    });
    const roll=eo(inv(T,8.35,9.25));
    $('toknum').textContent=String(Math.round(roll*360));
  }

  /* ---------- bloom + hard cut ---------- */
  let bloom=0;
  if(T>=9.73){
    const a=inv(T,9.73,9.82), b=eo(inv(T,9.82,10.35));
    bloom=a*(1-b*0.85);
    if(T>10.45) bloom=0.12*(1-inv(T,10.45,10.8));
  }
  $('bloom').style.opacity=String(bloom);

  /* ---------- constellation ---------- */
  const constShow=T>=9.78 && T<13.35;
  spokes.style.opacity=constShow?'1':'0';
  if(!constShow){ nodeEls.forEach(el=>el.style.opacity='0'); diaEls.forEach(el=>el.style.opacity='0'); }
  if(constShow){
    const burst=spring(inv(T,9.82,10.45));
    const collapse=eio(inv(T,12.72,13.30));
    const R=392*burst*(1-collapse);
    const rot=(T-9.78)*0.28;
    const nodeScale=(0.4+0.6*burst)*(1-collapse);
    nodeEls.forEach((el,i)=>{
      const ang=(i*(360/NODES.length)+rot*22)*D2R;
      const x=Math.cos(ang)*R, y=Math.sin(ang)*R;
      el.style.transform=`translate(-50%,-50%) translate(${x}px,${y}px) scale(${nodeScale})`;
      el.style.opacity=String(clamp(burst)*(1-collapse));
      const ln=lineEls[i]; ln.setAttribute('x2',CX+x); ln.setAttribute('y2',CY+y); ln.setAttribute('opacity',String(clamp(burst)*(1-collapse)));
    });
    diaEls.forEach((el,i)=>{
      const ang=(i*(360/NODES.length)+rot*22)*D2R;
      const rr=R*0.55; const x=Math.cos(ang)*rr, y=Math.sin(ang)*rr;
      el.style.transform=`translate(-50%,-50%) translate(${x}px,${y}px) rotate(45deg) scale(${(0.5+0.7*Math.abs(Math.sin(T*1.8+i)))})`;
      el.style.opacity=String(clamp(burst)*(1-collapse)*0.9);
    });
    $('core2').style.display=T<13.25?'flex':'none';
    $('core2').style.transform=`translate(-50%,-50%) rotate(${(T-9.78)*16}deg) scale(${1+0.05*Math.sin(T*2)})`;
  } else {
    $('core2').style.display='none';
  }

  /* ---------- wordmark ---------- */
  const wordShow=T>=13.28;
  const word=$('word');
  word.style.display=wordShow?'flex':'none';
  if(wordShow){
    const dotGrow=eo(inv(T,13.28,13.62));
    $('mark2').style.transform=`rotate(${(T-13.28)*46}deg) scale(${lerp(0.2,1,dotGrow)})`;
    $('mark2').style.opacity=String(dotGrow);
    let ci=0;
    letterSpans.forEach(({el,space})=>{
      if(space) return;
      const t0=13.50+ci*0.062; ci++;
      const a=eo(inv(T,t0,t0+0.4));
      el.style.clipPath=`inset(${(1-a)*100}% 0 0 0)`;
      el.style.transform=`translateY(${lerp(24,0,a)}px)`;
      el.style.color=mix('#8891a3','#e9edf3',a);
    });
    const tagA=eo(inv(T,14.05,14.58));
    $('tag').style.opacity=String(tagA);
    $('tag').style.transform=`translateY(${lerp(12,0,tagA)}px)`;
    const tail=eo(inv(T,14.55,14.77));
    word.style.transform=`scale(${1+0.01*Math.sin((T-14)*2.2)+0.05*tail})`;
  }
}
