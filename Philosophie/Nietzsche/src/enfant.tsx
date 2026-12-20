import React, {CSSProperties, ReactNode} from 'react';
import {AbsoluteFill as Fill, Audio, Composition, Img, random, registerRoot, staticFile, useCurrentFrame} from 'remotion';
import {start, frames, fps} from './enfant.json';
import '@fontsource/ibm-plex-mono/latin-600.css';

const gold='#ffb259', paper='#ffefd4', ink='#090b0d';
const mid:CSSProperties={alignItems:'center',justifyContent:'center',textAlign:'center'};
const cap:CSSProperties={font:'600 33px IBM Plex Mono',letterSpacing:6,textTransform:'uppercase',color:gold};
const ease=(n:number)=>{const x=Math.min(1,Math.max(0,n));return x*x*(3-2*x)};
const cut=(i:number)=>i===0?0:i===start.length?frames/fps:start[i]-.18;
const accent=(s:string)=><i style={{color:gold}}>{s}</i>;

function Still({name,shade='left',strength=1}:{name:string,shade?:'left'|'right'|'full'|'none',strength?:number}){
  const mask=shade==='none'?'transparent':shade==='full'?'#080a0cd4':
    'linear-gradient('+(shade==='left'?90:270)+'deg,#080a0efa,#080a0eaa 32%,transparent 66%)';
  return <Fill><Img src={staticFile(name+'.png')} style={{width:'100%',height:'100%',objectFit:'cover'}}/>
    <Fill style={{background:mask,opacity:strength}}/></Fill>
}

function Sheet({time}:{time:number}){
  const show=(i:number)=>ease((time-cut(i))/.55);
  const focus=show(19);
  return <Fill style={{...mid,background:'radial-gradient(ellipse at center,#452516,#100f0e 70%)'}}>
    <div style={{...cap,position:'absolute',top:116}}>Exemple fictif · Deux copies</div>
    {[0,1].map(k=><div key={k} style={{position:'absolute',left:173,top:247+k*290,width:1574,height:250,
      display:'flex',alignItems:'center',color:'#29190f',boxShadow:'0 8px 42px #090401',
      background:'linear-gradient(105deg,#cfaa73,#f6e5bf 26%,#ffedc8 74%,#dfbc89)',
      transform:'translateY('+(38*(1-ease((time-cut(18)-k*.36)/.65)))+'px) rotate('+(k?.6:-.6)+'deg)'}}>
      <span style={{...cap,color:'#774c32',width:300}}>Copie {k?'B':'A'}</span>
      <span style={{borderLeft:'2px solid #84542866',paddingLeft:75,fontStyle:'italic',fontSize:95,
        opacity:show(k?20:18)}}>Il faut {k===0&&<span style={{position:'relative',color:focus>.5?'#a0300b':undefined}}>parfois
        <svg width="100%" height="22" viewBox="0 0 260 22" style={{position:'absolute',left:0,bottom:-14}}>
          <path d="M1 17 Q100 0 258 10" stroke="#ac3a14" strokeWidth="6" fill="none" pathLength="1" strokeDasharray="1" strokeDashoffset={1-focus}/>
        </svg>{' '}</span>}désobéir.</span>
    </div>)}
    <div style={{position:'absolute',bottom:134,fontSize:62,fontStyle:'italic',opacity:show(21)}}>
      {time<cut(22)?'Qui l’a ajouté ?':time<cut(23)?'Qui l’a effacé ?':'Le sens a-t-il changé ?'}</div>
  </Fill>
}

function Enfant(){
  const t=useCurrentFrame()/fps;
  const show=(a:number,b:number)=>ease((t-cut(a))/.48)*ease((cut(b)-t)/.34);
  const u=(a:number,b:number)=>ease((t-cut(a))/(cut(b)-cut(a)));
  const label=(a:number,b:number,tag:string,title:ReactNode,where:'left'|'center'|'right'='left',size=131)=>
    <Fill style={{...mid,alignItems:where==='left'?'flex-start':where==='right'?'flex-end':'center',textAlign:where,
      padding:'0 138px',opacity:show(a,b),textShadow:'0 4px 30px #000',transform:'translateY('+(22*(1-ease((t-cut(a))/.7)))+'px)'}}>
      <div style={cap}>{tag}</div>
      <div style={{fontSize:size,lineHeight:1.12,marginTop:28}}>{title}</div>
    </Fill>;
  const scene=(a:number,b:number,content:ReactNode)=>t>=cut(a)&&t<cut(b)?
    <Fill style={{opacity:ease((t-cut(a))/.36)*ease((cut(b)-t)/(b===42?1:.24))}}>{content}</Fill>:null;
  return <Fill style={{background:ink,color:paper,fontFamily:'Georgia,serif',overflow:'hidden'}}>
    {scene(0,3,<><Still name="village"/>
      {label(0,3,'Prusse',<>Röcken<div style={{fontStyle:'italic',color:gold,fontSize:65,marginTop:22,opacity:show(1,3)}}>15 octobre 1844</div></>, 'left',170)}
    </>)}
    {scene(3,7,<><Still name="village" shade="full"/>
      <svg viewBox="0 0 1920 1080" style={{position:'absolute'}}>
        <path d="M956 389V685" stroke={gold} strokeWidth="2" pathLength="1" strokeDasharray="1" strokeDashoffset={1-u(4,6)}/>
        {[384,690].map((y,i)=><path key={y} d={'M956 '+(y-10)+'l10 10 -10 10 -10 -10Z'} fill={gold} opacity={i?show(5,7):1}/>)}
      </svg>
      {[['Le roi de Prusse','Frédéric-Guillaume IV'],['Le fils du pasteur','Friedrich Wilhelm']].map(([a,b],i)=>
        <div key={a} style={{position:'absolute',width:1920,textAlign:'center',top:137+i*575,opacity:show(i?5:3,7)}}>
          <div style={cap}>{a}</div><div style={{fontSize:111,marginTop:18,color:i?gold:paper}}>{b}</div>
        </div>)}
    </>)}
    {scene(7,10,<><Still name="village" shade="none"/>
      <Fill style={{background:'linear-gradient(0deg,#070808dc,transparent 38%)'}}/>
      <svg viewBox="0 0 1920 1080" style={{position:'absolute'}}>
        <path d="M1660 754Q1375 857 1060 756" stroke="#17100d" strokeWidth="11" fill="none" pathLength="1" strokeDasharray="1" strokeDashoffset={1-u(7,8)}/>
        <path d="M1660 754Q1375 857 1060 756" stroke={gold} strokeWidth="5" fill="none" pathLength="1" strokeDasharray="1" strokeDashoffset={1-u(7,8)}/>
      </svg>
      <div style={{position:'absolute',bottom:130,right:310,fontSize:74,fontStyle:'italic',opacity:show(8,10)}}>Quelques pas.</div>
    </>)}
    {scene(10,13,<><Still name="village" shade="full"/>
      {label(10,12,'30 juillet 1849',<>Son {accent('père')}</>,'center',148)}
      {label(12,13,'4 janvier 1850',<>Son petit {accent('frère')}</>,'center',148)}
    </>)}
    {scene(13,15,<><Still name="village"/>{label(13,15,'1850 · Départ pour','Naumburg','left',119)}
      <div style={{position:'absolute',left:142,top:676,height:3,background:gold,width:600*u(13,14)}}/>
    </>)}
    {scene(15,18,<><Still name="livre" shade="full"/>
      <Fill style={{...mid}}><div style={cap}>Université de Bonn · 1864</div>
      <div style={{display:'flex',alignItems:'center',gap:80,marginTop:40,fontSize:119}}>
        <span style={{opacity:1-.46*u(16,17),transform:'translateX('+(325*(1-u(16,17)))+'px)'}}>Théologie</span>
        <div style={{background:gold,width:2,height:150*u(16,17)}}/>
        <span style={{color:gold,fontStyle:'italic',opacity:show(17,18)}}>Philologie</span></div></Fill>
    </>)}
    {scene(18,24,<Sheet time={t}/>)}
    {scene(24,25,<Fill style={mid}><div style={cap}>Trois mots</div>
      <div style={{fontSize:160,marginTop:48}}>{['Dieu','est','mort.'].map((word,i)=>
        <span key={word} style={{opacity:ease((t-cut(24)-.9-i*.62)/.45),color:i===2?gold:paper}}>{word} </span>)}</div></Fill>)}
    {scene(25,28,<><Still name="livre"/>{label(25,28,'1865','Leipzig','left',157)}
      <div style={{position:'absolute',left:145,top:696,fontSize:64,color:gold,fontStyle:'italic',opacity:show(26,28)}}>Les poètes grecs</div></>)}
    {scene(28,30,<><Still name="livre" shade="full"/>
      {label(28,30,'Arthur Schopenhauer',<i>Le Monde comme volonté<br/>et comme représentation</i>,'center',103)}</>)}
    {scene(30,35,<><Still name="piano" shade="right" strength={.67}/>
      <svg viewBox="0 0 1920 1080" style={{position:'absolute',opacity:show(30,33)}}>
        {[0,1,2,3,4].map(i=><path key={i} d={'M1140 '+(456+28*i)+'h640'} stroke={paper} opacity=".6" strokeWidth="2"/>)}
        {[4,2,0,1,3,2,4].map((h,i)=><g key={i} fill={gold} opacity={ease((t-cut(30)-.5-i*.84)/.21)} transform={'translate('+(1200+i*84)+' '+(456+h*28)+')'}>
          <ellipse rx="20" ry="13" transform="rotate(-22)"/><rect x="15" y="-93" width="4" height="94"/></g>)}
      </svg>
      {label(33,35,'Leipzig · 1868',<>Richard<br/>{accent('Wagner')}</>,'right',115)}</>)}
    {scene(35,37,<><Still name="livre" shade="full"/>
      {label(35,36,'Bâle · 1869',<>Professeur à {accent('24 ans')}</>,'center',132)}
      {label(36,37,'Philologie classique',<>Apprendre à {accent('lire')}</>,'center',141)}</>)}
    {scene(37,39,<><Still name="lanterne"/>{label(37,39,'1882 · Le Gai Savoir',<span style={{opacity:show(38,39)}}>§ 125</span>,'left',196)}</>)}
    {scene(39,41,<><Still name={t<cut(39)+1.25?'lanterne':t<cut(39)+2.6?'foule':'lanterne'} shade="none"/>
      <Fill style={{background:'#06070aaf',opacity:show(40,41)}}/>{label(40,41,'','Lis jusqu’au bout.','center',118)}</>)}
    {scene(41,42,<><Still name="lanterne"/>
      {label(41,42,'Le Gai Savoir · § 125',<>Pourquoi<br/>{accent('trop tôt ?')}</>,'left',143)}</>)}
    <Fill style={{background:'radial-gradient(ellipse,transparent 54%,#0008 100%)'}}/>
    {Array.from({length:39},(_,i)=><div key={i} style={{position:'absolute',width:3,height:3,borderRadius:'50%',background:gold,
      opacity:random(i)*.49*show(0,42),left:random(100+i)*1920+13*Math.sin(t+i),top:1080-((random(200+i)*1100+t*(12+random(300+i)*22))%1100)}}/>)}
    <Audio src={staticFile('voix-enfant.wav')}/><Audio src={staticFile('musique-enfant.wav')}/>
  </Fill>
}
registerRoot(()=><Composition id="Enfant" width={1920} height={1080} fps={fps} durationInFrames={frames} component={Enfant}/>);
