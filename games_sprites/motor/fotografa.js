/* Fotografa um modelo 3D de vários lados e devolve os quadros, todos do mesmo tamanho e com o pé no mesmo ponto. */
const C30=Math.cos(Math.PI/6);
window.tela_=document.createElement('canvas');
const ESTUDIO=estudio(tela_);
const sobe_=g=>ESTUDIO.sobe(g);
/* quadros: lista de quadros, cada um com a lista de malhas; giros: ângulos em radianos */
const fotografa=(quadros,{S,R,alvo=0,raio,ceu=40,agua=0,neve=0,giros,ss=2})=>{
  const W=Math.ceil(R*S)*2,s=Math.max(1,Math.min(ss,Math.floor(4096/W)||1)),al=[0,alvo,0],c=document.createElement('canvas'),x=c.getContext('2d');c.width=c.height=W;
  const passa=(l,nv)=>{tela_.width=tela_.height=W*s;ESTUDIO.render({l,al,ex:R,ey:R,w:W*s,h:W*s,raio,ceu:nv?12:ceu,corte:agua?1:0,neve:nv});x.drawImage(tela_,0,0,W,W)};
  return{pe:[W/2,(R+alvo*C30)*S],lado:W,q:giros.map(ro=>quadros.map(ms=>{const l=ms.map(m=>({m,ro,of:[0,0,0]}));x.clearRect(0,0,W,W);x.imageSmoothingQuality='high';passa(l,0);if(neve)passa(l,1);return c.toDataURL('image/png')}))}};
/* sombra projetada no chão, na mesma medida e no mesmo ponto de apoio da foto */
const CHAO_={p:[-150,0,-150,-150,0,150,150,0,150,-150,0,-150,150,0,150,150,0,-150],n:Array(6).fill([0,1,0]).flat(),u:Array(12).fill(0),c:Array(24).fill(0)};let chao_=null;
const sombreia=(quadros,{S,R,alvo=0,raio,giros})=>{chao_=chao_||sobe_(CHAO_);const W=Math.ceil(R*S)*2,c=document.createElement('canvas'),x=c.getContext('2d');c.width=c.height=W;
  return giros.map(ro=>quadros.map(ms=>{tela_.width=tela_.height=W;ESTUDIO.render({l:ms.map(m=>({m,ro,of:[0,0,0]})),al:[0,alvo,0],ex:R,ey:R,w:W,h:W,raio:raio*1.15,ceu:28,corte:2,chao:{m:chao_,ro:0,of:[0,0,0]}});x.clearRect(0,0,W,W);x.drawImage(tela_,0,0);return c.toDataURL('image/png')}))};
const gira=(ds,n,ini=0)=>ds.map(d=>(d+ini)*Math.PI*2/n);
const prepara=k=>{window.POCO=AS[k].poco;window.KK=k;if(window.EST){corK(k);tetoY=1e9}};
const malha=(k,f)=>{prepara(k);return sobe_(monta(f||AS[k].f))};
const revela=(quadros,o,sombra)=>{const r=fotografa(quadros,o);if(sombra)r.s=sombreia(quadros,o);return r};

/* prédio pronto, com os acréscimos de cada nível */
const fPredio=({k,S,nivel,dirs,neve,sombra,dentro})=>{const a=AS[k],ms=[malha(k)];let R=a.r*1.45,alvo=a.r*.42;
  if(nivel>1){prepara(k);const I=montaObra(k,3);prepara(k);const soma=(A,B)=>{const o={};for(const q of['p','n','u','c'])o[q]=A[q].concat(B[q]);return o};let G=monta(a.f),P=sondaM(G);for(let L=2;L<=nivel;L++){if(window.EST)tetoY=1e9;const m=monta(()=>nivelM4(k,L,I,P));ms.push(sobe_(m));G=soma(G,m);P=sondaM(G)}R+=2.2;alvo+=2.2}
  if(dentro&&a.mesa){prepara(k);ms.length=0;ms.push(sobe_(monta(a.mesa)))}
  return revela([ms],{S,R,alvo,raio:a.r*1.5,agua:a.agua,neve,giros:a.d===8?gira(dirs,8,1):gira(dirs,4)},sombra)};
/* as quatro etapas da obra e, por último, o prédio pronto */
const fObra=({k,S,dirs,neve,sombra})=>{const a=AS[k],R=a.r*1.45+(PORTE[k]===3?1.6:.5),Q=[];for(let e=1;e<5;e++){prepara(k);Q.push([sobe_(montaObra(k,e).g)])}Q.push([malha(k)]);return revela(Q,{S,R,alvo:a.r*.42,raio:R*1.1,ceu:24,neve,giros:gira(dirs,4)},sombra)};
/* hélice do moinho: o prédio e as velas em oito posições */
const fMoinho=({k,S,dirs,neve,sombra})=>{const a=AS[k],b=malha(k),Q=[];for(let f=0;f<8;f++)Q.push([b,sobe_(monta(a.velas,f*Math.PI/16))]);return revela(Q,{S,R:a.r*1.45,alvo:a.r*.42,raio:a.r*1.5,ceu:24,neve,giros:gira(dirs,4)},sombra)};
const fBicho=({k,S,dirs,sombra})=>{const[LG,f]=BICHO[k],R=LG/2,Q=[];for(let i=0;i<6;i++)Q.push([sobe_(monta(()=>f(i)))]);return revela(Q,{S,R,alvo:Math.min(.7,LG*.22),raio:R*1.6,ceu:24,giros:gira(dirs,8,1),ss:3},sombra)};
const fTracao=({k,S,dirs,sombra})=>{const V=VEI[k],R=V.LG/2,Q=[];for(let i=0;i<V.q;i++)Q.push([sobe_(monta(V.f,i))]);return revela(Q,{S,R,alvo:.7,raio:R*1.6,ceu:24,giros:gira(dirs,8,1),ss:3},sombra)};
/* peça solta: cerca, cocho, canteiro, barraca de cerco… */
const fPeca=({grupo,k,r,S,dirs,sombra})=>{const g={PECA,CULT2,CERCO}[grupo],f=grupo==='PECA'?g[k][1]:g[k],R=(grupo==='PECA'?g[k][0]:r)*1.45;return revela([[sobe_(monta(f))]],{S,R,alvo:R*.25,raio:R*1.3,giros:gira(dirs,4)},sombra)};
const fIcone=({k,lado})=>{const g=k in IC?IC:k in ICX?ICX:ICA,[r,f]=g[k],R=r*1.02;const m=sobe_(monta(f));return fotografa([[m]],{S:lado/2/R,R,alvo:g===IC?.86:g===ICX?.7:1.08,raio:R*1.8,giros:[0],ss:4})};
const catalogo=()=>({AS:Object.fromEntries(Object.entries(AS).map(([k,a])=>[k,{nome:a.l,d:a.d||4,velas:a.velas?1:0,dentro:a.mesa?1:0,r:a.r,obra:k in PORTE?1:0,nivel:NIV_K.includes(k)?1:0}])),IC:Object.keys(IC),ICX:Object.keys(ICX),ICA:Object.keys(ICA),BICHO:Object.keys(BICHO),VEI:Object.fromEntries(Object.entries(VEI).map(([k,v])=>[k,v.q])),PECA:Object.keys(PECA),CULT2:Object.keys(CULT2),CERCO:Object.keys(CERCO)});
