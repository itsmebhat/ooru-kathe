import React from "react";
import {registerRoot, Composition, AbsoluteFill, useCurrentFrame, spring, interpolate, useVideoConfig, getInputProps} from "remotion";
// props: {lines:[{t,size,color}], chips:[..], seconds, transparent}
const P = {lines:[{t:"TITLE",size:150,color:"#ffcc33"}], chips:[], seconds:4, ...getInputProps()};
const Intro = () => {
  const f = useCurrentFrame(); const {fps, durationInFrames} = useVideoConfig();
  const out = interpolate(f, [durationInFrames-6, durationInFrames], [1, 0], {extrapolateLeft:"clamp"});
  const pop = (d) => spring({frame: f-d, fps, config:{damping:12}});
  return <AbsoluteFill style={{justifyContent:"center", alignItems:"center", gap:20, opacity:out}}>
    {P.lines.map((l,i)=>{const s=pop(i*8);
      return <div key={i} style={{fontFamily:"Inter,Arial",fontWeight:900,fontSize:l.size,color:l.color||"#fff8eb",textAlign:"center",transform:`translateY(${(1-s)*120}px) scale(${0.8+0.2*s})`,opacity:s,textShadow:"0 6px 0 #000"}}>{l.t}</div>})}
    <div style={{display:"flex",flexWrap:"wrap",gap:20,justifyContent:"center",width:900,marginTop:50}}>
      {P.chips.map((m,i)=>{const s=pop(30+i*5);
        return <div key={m} style={{transform:`scale(${s})`,background:"#ffcc33",color:"#1a0d08",fontFamily:"Inter,Arial",fontWeight:900,fontSize:56,padding:"14px 34px",borderRadius:60}}>{m}</div>})}
    </div></AbsoluteFill>;
};
registerRoot(() => <Composition id="Intro" component={Intro} durationInFrames={Math.round(P.seconds*30)} fps={30} width={1080} height={1920}/>);
