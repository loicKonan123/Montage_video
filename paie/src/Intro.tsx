import React from 'react';
import {AbsoluteFill,Audio,staticFile,useCurrentFrame} from 'remotion';
import {ink,deep,cream,gold,green,orange,mono,big,center,slide,pop,ramp,Malik,Sticker,Coin,Drawing,Grain,Burst,money} from './Art';
type Shot={t:number};
function Open({t}:Shot){
 const leave=slide(t,2.23,.52), enter=slide(t,.09);
 return <AbsoluteFill>
   <Malik t={t} zoom={1.33-.23*leave+.028*t} focus={245*(1-leave)}/>
   <AbsoluteFill style={{background:'linear-gradient(90deg,#041927 0%,#041927ef 24%, #061b2c00 62%)',opacity:1-leave}}/>
   <div style={{position:'absolute',left:128,top:276,transform:'translateX('+(-920*leave+Math.sin(t*84)*7*(1-ramp(t,.1,.32)))+'px) rotate(-4deg)'}}>
     <div style={{opacity:enter,transform:'translateY('+(1-enter)*-90+'px)'}}><Sticker color={orange} rotate={0}>Vendredi</Sticker></div>
     {['JOUR DE','PAIE.'].map((s,i)=><div key={s} style={{...big,fontSize:i?298:182,letterSpacing:1,color:i?gold:cream,marginTop:i?-8:18,textShadow:'9px 11px '+deep,transform:'scale('+pop(t,.25+.32*i)+')',transformOrigin:'left center'}}>{s}</div>)}
   </div>
   <AbsoluteFill style={{background:deep,opacity:1-ramp(t,0,.3)}}/>
 </AbsoluteFill>
}
function Ledger({t}:Shot){
 const e=slide(t,5.07),d=slide(t,11.43,.34);
 return <AbsoluteFill>
   <Malik t={t} zoom={1.52+(t-5)*.02} focus={433}/>
   <AbsoluteFill style={{background:'linear-gradient(90deg,#04192799,transparent 74%)'}}/>
   <div style={{position:'absolute',top:115,left:118,width:795,height:1060,background:ink,border:'13px solid '+deep,boxShadow:'0 0 0 5px #a6b6bd, 10px 24px 0 #051722',borderRadius:89,overflow:'hidden',transform:'translateY('+(1180*(1-e)+1180*d)+'px) rotate(-3deg)'}}>
    <div style={{margin:'33px auto 58px',background:deep,borderRadius:30,width:190,height:38}}/>
    <div style={{paddingLeft:64}}>
     <div style={{...mono,color:cream}}>Compte courant</div>
     <div style={{...big,fontSize:145,color:green,margin:'22px 0 54px',transform:'scale('+pop(t,5.33)+')',transformOrigin:'left'}}>+ 2 000 $</div>
    </div>
    <div style={{background:cream,color:ink,borderRadius:49,padding:'46px 62px',height:710}}>
     <div style={{...mono,fontSize:28,marginBottom:21}}>Paiements</div>
     {['Loyer','Épicerie','Factures'].map((s,i)=>{
        const k=pop(t,[8.08,9.1,10.33][i]);
        return <div key={s} style={{height:104,display:'flex',alignItems:'center',justifyContent:'space-between',fontSize:52,borderBottom:'3px solid #152c4044',opacity:k,transform:'translateX('+(1-k)*-72+'px)'}}>
         {s}<svg width="57" height="57" viewBox="0 0 60 60"><circle cx="30" cy="30" r="29" fill={green}/><path d="M15 30L25 41L45 19" fill="none" stroke={ink} strokeWidth="6"/></svg></div>
     })}
    </div>
   </div>
   <div style={{position:'absolute',right:142,bottom:162,transform:'rotate(4deg) scale('+pop(t,10.65)*(1-d)+')',background:orange,color:deep,padding:'18px 36px',boxShadow:'10px 12px '+deep}}>
    <div style={{...big,fontSize:112}}>− 1 800 $</div>
   </div>
 </AbsoluteFill>
}
function Reveal({t}:Shot){
 const show=t>=14;
 return <AbsoluteFill style={{...center,background:show?orange:ink}}>
   {show?<Burst t={t}/>:<>
    <Malik t={t} zoom={1.67+(t-11.8)*.09} focus={0}/>
    <AbsoluteFill style={{background:'linear-gradient(transparent 35%,#011524f5)',opacity:.88}}/>
    <div style={{position:'absolute',bottom:119,fontSize:99,letterSpacing:-3,opacity:slide(t,11.83)}}>Il lui reste<span style={{color:gold}}>{'.'.repeat(Math.floor(3*ramp(t,12.25,.85)))}</span></div>
   </>}
   {show&&<div style={{...center,display:'flex',flexDirection:'column',transform:'rotate(-5deg) scale('+(.74+.26*pop(t,14)+(t-14)*.035)+')'}}>
     <Sticker color={cream} rotate={0}>Solde disponible</Sticker>
     <div style={{...big,fontSize:441,color:cream,textShadow:'16px 20px '+ink,WebkitTextStroke:'9px '+ink,marginTop:38}}>200 $</div>
   </div>}
 </AbsoluteFill>
}
function Choices({t}:Shot){
 return <AbsoluteFill style={{background:ink,...center}}>
  <div style={{position:'absolute',top:101,transform:'scale('+pop(t,15.5)+')',...big,fontSize:124}}>QUE FAIRE DES <span style={{color:gold}}>200 $</span> ?</div>
  {['Les garder','Payer sa carte','Investir'].map((s,i)=>{
    const a=[16.81,19.45,21.99][i],b=[19.45,21.99,24.6][i];
    const k=pop(t,a),active=k-slide(t,b,.3);
    return <div key={s} style={{position:'absolute',left:133+i*568,top:356,width:514,height:550,display:'flex',...center,flexDirection:'column',background:cream,color:ink,boxShadow:'12px 15px '+[gold,orange,green][i],transform:'translateY('+(22-40*active+980*(1-slide(t,15.63+i*.085)))+'px) rotate('+((i-1)*3)+'deg) scale('+(.95+active*.065)+')'}}>
     <div style={{position:'absolute',top:24,left:28,...mono}}>0{i+1}</div>
     <div style={{transform:'scale('+k+') rotate('+(1-k)*18+'deg)'}}><Drawing kind={i}/></div>
     <div style={{...big,fontSize:72,marginTop:36,opacity:k}}>{s}</div>
     {t<a&&<div style={{...big,fontSize:232,position:'absolute',color:orange}}>?</div>}
    </div>
  })}
 </AbsoluteFill>
}
function Trail({t}:Shot){
 const k=slide(t,24.45,.79);
 return <AbsoluteFill style={{background:gold,...center}}>
  <svg width="1920" height="1080" style={{position:'absolute'}}>
   <path d="M-90 1000Q340 550 610 885T1220 917Q1660 685 2080 992" stroke={ink} strokeWidth="8" strokeDasharray="25 24" strokeDashoffset={-t*113} fill="none"/>
  </svg>
  <div style={{position:'absolute',left:232,top:270,transform:'translateX('+(k-1)*900+'px) rotate('+(k-1)*205+'deg)'}}><Coin size={475} turn={-13}/></div>
  <div style={{position:'absolute',left:818,top:287,transform:'translateY('+(1-slide(t,24.78))*150+'px)',opacity:slide(t,24.78)}}>
   <Sticker color={cream}>À la trace</Sticker>
   <div style={{...big,fontSize:315,color:ink,marginTop:24}}>200 $</div>
  </div>
 </AbsoluteFill>
}
function Compare({t}:Shot){
 const progress=ramp(t,28.02,2.54),result=t>=32.72;
 return <AbsoluteFill style={{...center,background:result?orange:ink}}>
  {result?<><Burst t={t}/>
    <div style={{textAlign:'center',transform:'scale('+(.83+.17*pop(t,32.72))+') rotate(-3deg)'}}>
     <Sticker rotate={0}>Écart simulé à 65 ans</Sticker>
     <div style={{...big,fontSize:267,marginTop:45,textShadow:'13px 17px '+deep,WebkitTextStroke:'5px '+ink}}>+ {money(280000*slide(t,32.72,.71))}</div>
     <div style={{fontSize:55,marginTop:32,color:ink}}>en commençant 10 ans plus tôt</div>
    </div>
  </>:<>
    <div style={{position:'absolute',top:155,...big,fontSize:152,opacity:slide(t,27.23)}}>ET SI TU ATTENDS <span style={{color:gold}}>10 ANS ?</span></div>
    <div style={{position:'absolute',top:513,width:1400,height:12,background:cream}}>
     <div style={{width:progress*100+'%',background:gold,height:'100%'}}/>
     {Array.from({length:11},(_,i)=><div key={i} style={{background:i<=10*progress?gold:cream,width:8,height:i%5?45:75,position:'absolute',top:-8,left:i*140}}/>)}
     {[25,35].map((age,i)=><div key={i} style={{position:'absolute',left:i*1400-190,top:110,textAlign:'center',width:380,...big,fontSize:110,color:i?gold:cream,transform:'scale('+pop(t,27.48+i*2.81)+')'}}>{age} ans</div>)}
     <div style={{position:'absolute',left:progress*1400-76,top:-152}}><Coin size={143} turn={360*progress}/></div>
    </div>
    <div style={{position:'absolute',bottom:128,fontSize:51,opacity:slide(t,30.66)}}>200 $ par mois jusqu’à 65 ans</div>
   </>}
   {result&&<div style={{position:'absolute',bottom:0,width:'100%',background:deep,textAlign:'center',padding:'26px 0',fontSize:32,fontWeight:600}}>200 $/mois à 7 % nominal, capitalisation mensuelle • Hors frais, impôts et inflation • Rendement non garanti</div>}
 </AbsoluteFill>
}
export const Intro=()=>{
 const t=useCurrentFrame()/30;
 const Scene=t<5.08?Open:t<11.74?Ledger:t<15.5?Reveal:t<24.48?Choices:t<27.24?Trail:Compare;
 return <AbsoluteFill style={{fontFamily:'Archivo Variable',fontWeight:800,background:deep,color:cream,overflow:'hidden'}}>
  <Scene t={t}/>
  <Grain/>
  {[5.08,11.74,15.5,24.48,27.24].map(cut=>Math.abs(t-cut)<.25?<AbsoluteFill key={cut} style={{background:cut===24.48?green:gold,width:2330,height:1550,top:-240,transform:'translateX('+((ramp(t,cut-.22,.44)-.5)*5200-215)+'px) rotate(-9deg)'}}/>:null)}
  <AbsoluteFill style={{background:deep,opacity:ramp(t,35.52,.44)}}/>
  <Audio src={staticFile('voix.wav')}/>
  <Audio src={staticFile('bande.wav')}/>
 </AbsoluteFill>
}
