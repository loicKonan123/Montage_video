import React from 'react';
import {anchors,frames,fps} from './rythme.json';
import {AbsoluteFill as Fill,Img,Audio,Composition,staticFile,registerRoot,useCurrentFrame,useVideoConfig,interpolate,random} from 'remotion';
import '@fontsource/ibm-plex-mono/latin-600.css';
const gold='#ffb259', paper='#ffefd4',night='#090b0d';
const ctr:React.CSSProperties={alignItems:'center',justifyContent:'center',textAlign:'center'};
const cap:React.CSSProperties={font:'600 32px IBM Plex Mono',letterSpacing:7,textTransform:'uppercase',color:gold};
const fade=(x:number,d=.5)=>Math.max(0,Math.min(1,x/d));
function Plate({t,crowd=false,zoom=1}:{t:number,crowd?:boolean,zoom?:number}){
 return <Fill style={{transform:'scale('+zoom+')',transformOrigin:crowd?'35% 52%':'82% 55%'}}>
   <Img src={staticFile(crowd?'foule.png':'lanterne.png')} style={{width:1920,height:1080,objectFit:'cover'}}/>
   {!crowd&&<Fill style={{background:'radial-gradient(circle at 82% 55%,#ff9200,transparent 19%)',mixBlendMode:'screen',opacity:.4+.13*Math.cos(t*7)+.06*Math.cos(t*19)}}/>}
 </Fill>
}
function Compass({t}:{t:number}){
 const spin=12*Math.sin(t*6)+480*fade(t-30,6)**2;
 return <svg viewBox="0 0 1000 1000" style={{position:'absolute',left:460,top:40,width:1000,height:1000}}>
 <g stroke={gold} fill="none">{[350,396,415].map(r=><circle key={r} cx="500" cy="500" r={r}/>)}
 {Array.from({length:120},(_,i)=><path key={i} strokeWidth={i%5?1:3} d={'M500 105V'+(i%5?118:142)} transform={'rotate('+i*3+' 500 500)'}/>)}</g>
 <g transform={'rotate('+spin+' 500 500)'}><path fill="#bd3f15" d="M500 162L471 500H529Z"/><path fill={paper} d="M500 838L471 500H529Z"/><circle cx="500" cy="500" r="24" fill={gold}/></g>
 </svg>
}
function Prologue(){
 const seconds=useCurrentFrame()/useVideoConfig().fps;
 // Recaler les plans sur les prises en conservant la vitesse native du son.
 const t=interpolate(seconds,anchors.map(a=>a[0]),anchors.map(a=>a[1]));
 const show=(s:number,e:number)=>fade(t-s,.42)*fade(e-t,.34);
 const q=t<2.48?0:t<4.55?1:2;
 const start=[.45,2.48,4.55][q];
 return <Fill style={{background:night,color:paper,fontFamily:'Georgia,serif',overflow:'hidden'}}>
 {t<8?<Fill style={{...ctr,opacity:show(start,[2.48,4.55,7.8][q])}}>
   <div style={{fontSize:q===2?127:158,transform:'scale('+(1+(t-start)*.016)+')'}}>{q===0?'Dieu est mort !':q===1?<>Dieu <i style={{color:gold}}>reste</i> mort !</>:<>Et c’est <i style={{color:gold}}>nous</i> qui l’avons tué !</>}</div>
   <div style={{...cap,position:'absolute',bottom:200}}>Le Gai Savoir &nbsp; / &nbsp; § 125</div>
 </Fill>:t<19.5?<Fill>
    <Plate t={t} zoom={t<12?1.16-.04*(t-8):1.02+(t-12)*.078}/>
    <Fill style={{background:'linear-gradient(90deg,#080a0eef,#080a0ebd 38%,transparent 71%)'}}/>
    <div style={{position:'absolute',bottom:165,left:139,opacity:show(8,11.98)}}><div style={cap}>Le Gai Savoir</div><div style={{fontSize:237}}>1882</div></div>
    <div style={{position:'absolute',bottom:246,left:138,opacity:show(16.49,19.48),fontSize:137,fontStyle:'italic'}}>« Je cherche<br/><span style={{color:gold}}>Dieu ! »</span></div>
 </Fill>:t<26.5?<Fill>
  <Plate t={t} crowd zoom={1.24-(t-19.5)*.032}/>
  <Fill style={{background:'linear-gradient(90deg,transparent 49%, #080909ee 69%)'}}/>
  <div style={{position:'absolute',right:120,top:397,textAlign:'right',fontSize:94,textShadow:'0 3px 18px #000',lineHeight:1.1,opacity:show(22.24,26.45)}}>Ils n’y croient<br/><i style={{color:gold}}>déjà plus.</i></div>
 </Fill>:t<30?<Fill style={{...ctr}}>
   <Plate t={t} zoom={1.68+(t-26.5)*.06}/>
   <Fill style={{background:'linear-gradient(90deg,#080909ec 8%,#08090922)',opacity:1}}/>
   <div style={{position:'absolute',left:148,fontSize:149,opacity:show(26.56,29.98)}}>Pourquoi <i style={{color:gold}}>eux ?</i></div>
 </Fill>:t<36.45?<Fill style={{...ctr,opacity:show(30,36.45)}}>
   <Compass t={t}/>
   <div style={{position:'relative',padding:'22px 50px',background:night,fontSize:113,fontStyle:'italic'}}>{t<33.87?'Nos valeurs':'Sur quoi reposent-elles ?'}</div>
 </Fill>:t<41.6?<Fill style={{...ctr,opacity:show(36.45,41.6)}}>
   <Plate t={t} zoom={1.08+(t-36.45)*.02}/>
   <Fill style={{background:'#090b0dbe'}}/>
   <div style={{...cap,position:'relative'}}>Chapitre I</div>
   <div style={{fontSize:147,marginTop:34,position:'relative'}}>L’enfant de <i style={{color:gold}}>pasteur</i></div>
 </Fill>:<Fill style={{...ctr,opacity:show(41.6,45),background:'radial-gradient(ellipse,#482008,#0a0909 67%)'}}>
   <div style={cap}>Friedrich</div><div style={{fontSize:235,letterSpacing:6*fade(t-41.6,3),lineHeight:1.35}}>NIETZSCHE</div>
   <div style={{fontSize:63,fontStyle:'italic',color:gold}}>Le philosophe qui a fait trembler le monde</div>
 </Fill>}
 <Fill style={{background:'radial-gradient(ellipse,transparent 48%,#0007 100%)'}}/>
 {Array.from({length:45},(_,i)=><div key={i} style={{position:'absolute',width:3,height:3,borderRadius:'50%',background:gold,opacity:random(i)*.66*fade(t-1)*fade(45-t),left:random(i+100)*1920+16*Math.sin(t+i),top:1080-((random(i+200)*1100+t*(14+random(i+300)*35))%1100)}}/>)}
 <Audio src={staticFile('voix.wav')}/><Audio src={staticFile('bande.wav')}/>
 </Fill>
}
registerRoot(()=><Composition id="Nietzsche" width={1920} height={1080} fps={fps} durationInFrames={frames} component={Prologue}/>);
