/* estátuas douradas: cada cidade mostra na praça o símbolo do que ela faz */
{const PEDRA=new Set(['ped','pedE','agu','agua','vid','espuma']);
const dour=f=>{const s={};for(const k in MT)if(!PEDRA.has(k)){s[k]=MT[k];const c=hx(MT[k][0]),l=.3*c[0]+.59*c[1]+.11*c[2],q=.62+.5*Math.min(1,l*1.25),h=v=>('0'+Math.round(Math.min(255,v*q)).toString(16)).slice(-2);MT[k]=['#'+h(240)+h(178)+h(52),9]}try{f()}finally{Object.assign(MT,s)}};
const base=(w=1.3,h=1.3)=>{box([0,.14,0],[w+.4,.14,w+.4],'pedE');box([0,.42,0],[w+.2,.14,w+.2],'ped');box([0,.56+h/2,0],[w,h/2,w],'ped');box([0,.62+h,0],[w+.16,.09,w+.16],'pedE');dour(()=>box([0,.56+h*.5,w+.02],[w*.62,h*.24,.03],'ouro'));return .71+h};
const E_=(l,r,f)=>({l,c:'Monumento',mon:1,r,f});
const sim=(k,f,y0=0,a=0)=>()=>{const y=base();em([0,y+y0,0],a,()=>dour(f),k)};
const antiga=(k,l,r)=>{const a=AS[k];return{...a,l,r:r||a.r,f(){dour(()=>a.f())}}};
const bic=k=>()=>BICHO[k][1](4);
const q2=(a,b,c,d,m)=>{quad(a,b,c,d,m);quad(d,c,b,a,m)};
const haste=(a,b,w,m='mad')=>viga(a,b,w,w,m);
Object.assign(AS,{
 mon0:antiga('mon0','Onça Dourada'),mon1:antiga('mon1','Colmeia Dourada'),mon3:antiga('mon3','Ânfora Dourada'),mon13:antiga('mon13','Baobá Dourado'),
 mon2:E_('Picareta Dourada',5.2,sim(1,()=>{for(let i=0;i<7;i++){const a=i*.9,r=.75;box([Math.cos(a)*r,.22,Math.sin(a)*r],[.32,.24,.28],'pedra' in MT?'pedra':'cinza',a)}haste([-.55,.1,0],[.5,3,0],.24);const P=t=>[.5+Math.cos(1.22)*0+t*1.35*Math.cos(-.35),2.75+t*1.35*Math.sin(-.35)-Math.abs(t)**2*.45,0];for(let i=-6;i<6;i++){const w=.36*(1-Math.abs(i+.5)/7.5)+.06;viga(P(i/6),P((i+1)/6),w,w,'espuma2' in MT?'espuma2':'vela')}})),
 mon4:E_('Peixe Dourado',5.4,()=>{const y=base();dour(()=>{for(let i=0;i<9;i++){const a=i*.7,r=i%2?.8:.4;esfera([Math.cos(a)*r*1.1,y+.12,Math.sin(a)*r],.34,i%2?'ouro':'vela',.7,6)}haste([0,y,0],[0,y+1.3,0],.26);em([0,y+.35,0],.6,()=>IC.peixe[1](),1.75)})}),
 mon5:antiga('mon5','Barco Dourado'),
 mon6:E_('Bode Dourado',5.6,sim(2.35,bic('bode'),0,.0)),
 mon7:E_('Arco e Flechas Dourados',5.6,sim(1.45,()=>{ICA.arcos[1]();em([.32,0,0],0,()=>{haste([-.75,1.08,.05],[1.1,1.08,.05],.07);viga([1.1,1.08,.05],[1.38,1.08,.05],.2,.06,'vela')})})),
 mon8:E_('Túnica Dourada',5.2,sim(1.12,()=>{haste([0,0,0],[0,.6,0],.2);const Y=[[.5,.95],[1,.86],[1.6,.62],[2.2,.72],[2.6,.66],[2.75,.36]];for(let i=0;i<Y.length-1;i++){const[a,w]=Y[i],[b,v]=Y[i+1];for(const s of[-1,1]){const z=.3;quad([-w*s,a,z*s],[w*s,a,z*s],[v*s,b,z*s*.9],[-v*s,b,z*s*.9],'vela');quad([w*s,a,z*s],[w*s,a,-z*s],[v*s,b,-z*s*.9],[v*s,b,z*s*.9],'vela')}}for(const s of[-1,1]){viga([s*.5,2.5,0],[s*1.35,1.75,0],.5,.44,'vela');viga([s*1.27,1.82,0],[s*1.45,1.66,0],.6,.54,'escuro')}viga([-.7,1.6,0],[.7,1.6,0],.7,.17,'escuro');viga([-.95,.55,0],[.95,.55,0],.68,.14,'escuro');viga([0,.6,.32],[0,2.7,.3],.12,.05,'escuro');quad([-.28,2.76,.05],[.28,2.76,.05],[.2,2.76,-.2],[-.2,2.76,-.2],'escuro')})),
 mon9:E_('Trigo Dourado',5.4,sim(1.55,()=>IC.trigo[1]())),
 mon10:E_('Boi Dourado',6,sim(1.6,bic('boi'))),
 mon11:E_('Carneiro Dourado',5.6,sim(2.25,bic('carneiro'))),
 mon12:E_('Novelo Dourado',5.4,sim(1,()=>{for(const s of[-1,1]){haste([s*.35,1.2,-.1],[s*1.25,3.1,-.2],.13,'escuro');esfera([s*1.3,3.2,-.2],.2,'vela',1,6)}const R=1.12;esfera([0,R,0],R*.95,'escuro',1,9);for(const[ax,q]of[[0,5],[1,5],[2,4]])for(let k=0;k<q;k++){const o=(k-(q-1)/2)*.32,r=Math.sqrt(R*R-o*o);for(let i=0;i<18;i++){const f=j=>{const a=j/18*6.283,u=Math.cos(a)*r,v=Math.sin(a)*r,w=[[u,v,o],[o,u,v],[u*.7+o*.7,v,-u*.7+o*.7]][ax];return[w[0],w[1]+R,w[2]]};viga(f(i),f(i+1),.17,.1,k%2?'vela':'ouro')}}})),
 mon14:E_('Espada Dourada',6.4,sim(1,()=>{for(let i=0;i<6;i++){const a=i*1.05;box([Math.cos(a)*.62,.2,Math.sin(a)*.62],[.32,.22,.3],'cinza',a)}for(const s of[-1,1])for(const u of[-1,1])quad(...(s*u>0?[[0,.2,.1*s],[.27*u,.2,0],[.27*u,2.75,0],[0,2.75,.1*s]]:[[.27*u,.2,0],[0,.2,.1*s],[0,2.75,.1*s],[.27*u,2.75,0]]),'vela');box([0,2.85,0],[.85,.12,.15],'ouro');for(const s of[-1,1])esfera([s*.9,2.85,0],.18,'ouro',1,6);cil([0,2.95,0],.12,.12,.75,'escuro',10);esfera([0,3.85,0],.24,'ouro',1,8)})),
 mon15:E_('Pote de Mel Dourado',5.2,sim(1.6,()=>IC.mel[1]())),
 mon16:E_('Escudo e Lanças Dourados',5.8,sim(1.15,()=>{for(const s of[-1,1]){haste([s*1.05,0,-.15],[-s*.85,3.1,-.15],.11,'escuro');viga([-s*.82,3.05,-.15],[-s*1,3.35,-.15],.3,.08,'vela');viga([-s*.99,3.33,-.15],[-s*1.14,3.6,-.15],.16,.06,'vela')}/* escudo comprido de couro, como os do Congo */for(let i=0;i<14;i++){const f=j=>{const a=j/14*6.283;return[Math.cos(a)*.78,1.55+Math.sin(a)*1.3,.12]};const m=[0,1.55,.42];tri(m,f(i),f(i+1),[0,0],[1,0],[1,1],'vela');viga(f(i),f(i+1),.17,.2,'ouro')}viga([0,.4,.32],[0,2.7,.32],.13,.13,'escuro');esfera([0,1.55,.42],.24,'ouro',1,7);for(const y of[.95,2.15])for(const s of[-1,1])viga([s*.12,y,.34],[s*.5,y+.02,.25],.12,.06,'escuro')})),
 mon18:E_('Anzol Dourado',6,sim(1,()=>{/* argola, haste, curva e farpa */for(let i=0;i<14;i++){const f=j=>{const a=j/14*6.283;return[.62+Math.cos(a)*.3,3.75+Math.sin(a)*.3,0]};viga(f(i),f(i+1),.15,.15,'ouro')}viga([.62,3.46,0],[.62,1.15,0],.24,.24,'vela');let p=[.62,1.2,0];for(let i=1;i<=16;i++){const a=-i/16*3.1416,q=[-.18+Math.cos(a)*.8,1.2+Math.sin(a)*.82,0];viga(p,q,.24,.24,'vela');p=q}viga(p,[-1,2.1,0],.2,.2,'vela');for(const s of[-1,1]){tri([-1,2.45,0],[-1.16,1.95,s*.02],[-.78,1.62,s*.02],[0,0],[1,0],[0,1],'ouro');tri([-1,2.45,0],[-.78,1.62,s*.02],[-1.16,1.95,s*.02],[0,0],[1,0],[0,1],'ouro')}em([.62,2.35,.16],0,()=>{for(let i=0;i<5;i++)viga([-.2,-.3+i*.15,0],[.2,-.22+i*.15,0],.09,.08,'escuro')})})),
 mon19:E_('Cesta de Legumes Dourada',5.6,sim(1.35,()=>ICX.legumes[1]())),
 mon17:E_('Uvas Douradas',5.4,sim(1.65,()=>ICX.uva[1]()))
});}
