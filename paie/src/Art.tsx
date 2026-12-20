import React from "react";
import {AbsoluteFill,Img,staticFile,random,interpolate,spring} from "remotion";

export const ink='#09263b',deep='#061b2c', gold='#ffca54',cream='#fff1d2',orange='#fb6925',green='#60deb1';
export const ramp=(t:number,start:number,d=.35)=>interpolate(t,[start,start+d],[0,1],{extrapolateLeft:"clamp",extrapolateRight:"clamp"});
export const slide=(t:number,start:number,d=.42)=>1-(1-ramp(t,start,d))**3;
export const pop=(t:number,start:number)=>spring({frame:(t-start)*30,fps:30,config:{damping:15,stiffness:184,mass:.85}});
export const big:React.CSSProperties={fontFamily:"Anton",fontWeight:400,lineHeight:1.1,whiteSpace:"nowrap"};
export const mono:React.CSSProperties={fontFamily:"IBM Plex Mono",fontSize:34,fontWeight:600,letterSpacing:3,textTransform:"uppercase"};
export const center:React.CSSProperties={alignItems:"center",justifyContent:"center"};
export const money=(n:number)=>Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g," ")+" $";
export const Grain=()=> <AbsoluteFill style={{backgroundImage:'radial-gradient(circle,#0007 1.3px,transparent 1.6px)',backgroundSize:'6px 6px',opacity:.25}}/>;
export const Burst=({t}:{t:number})=><AbsoluteFill style={{inset:-850,width:3620,height:2780,background:'repeating-conic-gradient(from 0deg,#ffdd7200 0deg 7deg,#ffde7226 7.1deg 12deg)',transform:'rotate('+t*2+'deg)'}}/>;
export const Sticker=({children,color=gold,rotate=-4}:{children:React.ReactNode,color?:string,rotate?:number})=>
  <div style={{...mono,color:ink,background:color,display:"inline-block",padding:"11px 30px",transform:'rotate('+rotate+'deg)',boxShadow:'7px 8px 0 '+deep}}>{children}</div>;
export const Malik=({t,zoom=1,focus=0}:{t:number,zoom?:number,focus?:number})=><AbsoluteFill style={{transform:'translateX('+focus+'px) scale('+zoom+')'}}>
  <Img src={staticFile('malik.png')} style={{height:1080,width:1920,objectFit:'cover'}}/>
  <AbsoluteFill style={{background:'radial-gradient(ellipse 360px 225px at 59% 68%, #ffc450,transparent)',mixBlendMode:"screen",opacity:.16+.055*Math.sin(t*5)+.12*Math.exp(-(((t-3.8)*3)**2))}}/>
  <div style={{position:'absolute',top:0,left:1575,width:345,height:460,overflow:'hidden'}}>
    {Array.from({length:44},(_,i)=>{const r=2+random(i)*5;return <div key={i} style={{position:'absolute',width:r,height:r,left:random(i+60)*345+14*Math.sin(t*.85+i),top:(random(i+202)*490+t*r*10)%490-10,borderRadius:8,background:'#fff',opacity:r*.102}}/>})}
  </div>
</AbsoluteFill>;
export function Drawing({kind}:{kind:number}){
 return <svg width="330" height="260" viewBox="0 0 330 260" fill="none" stroke={ink} strokeWidth="9" strokeLinejoin="round" strokeLinecap="round">
 {kind===0?<g transform="rotate(-8 165 130)">
   <rect x="54" y="48" width="190" height="132" rx="19" fill={orange}/>
   <path d="M77 96L109 15L243 67L218 122Z" fill={green}/><circle cx="169" cy="77" r="28" fill={cream}/>
   <rect x="50" y="82" width="226" height="147" rx="20" fill={gold}/><path d="M75 112H249M75 201H249" strokeDasharray="10 14" strokeWidth="5"/>
   <path d="M286 125H227A29 29 0 0 0 227 183H286Z" fill={orange}/><circle cx="230" cy="154" r="7" fill={ink}/>
 </g>:kind===1?<g transform="rotate(9 165 130)">
   <rect x="46" y="62" width="240" height="154" rx="19" fill={orange}/><path d="M48 99H284" strokeWidth="29"/>
   <path d="M75 178H118M141 178H160"/><circle cx="250" cy="173" r="53" fill={green}/><path d="M224 174L243 192L278 151"/>
   <path d="M78 34L64 17M119 31L121 9M162 33L172 19"/>
 </g>:<g>
   {[0,1,2].map(i=><rect key={i} x={60+71*i} y={168-40*i} width="49" height={55+40*i} rx="5" fill={[orange,gold,green][i]}/>)}
   <path d="M39 129L115 77L160 94L263 18M217 18H263V61M34 224H289"/>
 </g>}
 </svg>
}
export const Coin=({size=340,turn=0}:{size?:number,turn?:number})=><div style={{...big,...center,display:"flex",fontSize:size*.58,color:ink,background:gold,borderRadius:'50%',width:size,height:size,border:size*.03+'px solid '+ink,boxShadow:'inset 0 0 0 '+size*.045+'px '+gold+', inset 0 0 0 '+size*.06+'px '+orange+',0 '+size*.045+'px 0 '+orange+',0 '+size*.075+'px 0 '+ink,transform:'rotate('+turn+'deg)'}}>$</div>;
