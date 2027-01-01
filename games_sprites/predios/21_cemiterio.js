/* ===== cemitério, túmulo, corpo, mortalha e maca ===== */
if(!MT.pele)MT.pele=['#c79a76',11];if(!MT.linho_)MT.linho_=['#e6dcc4',7];
const cruzM=(x,z,h,m,e=.13)=>{viga([x,0,z],[x,h,z],e,e,m);viga([x-h*.3,h*.68,z],[x+h*.3,h*.68,z],e,e,m)};
AS.cemiterio={l:'Cemitério',c:'Povo',r:7.6,f(){const W=5.1,Z=4.1;box([0,.04,0],[W,.04,Z],'terra');for(let i=0;i<90;i++){const x=(rnd()-.5)*W*1.9,z=(rnd()-.5)*Z*1.9;if(Math.abs(x)<.8&&z>-1)continue;planta(x,z,.22+rnd()*.15,rnd()>.4?'folha':'folhaE',3)}
 /* caminho de pedra */for(let i=0;i<9;i++)box([(rnd()-.5)*.16,.1,3.8-i*.62],[.5+rnd()*.12,.035,.25],i%3?'ped':'pedE',(rnd()-.5)*.1);
 /* muro baixo de pedra */const mu=(x,z,a,b)=>{const n=Math.round(Math.max(a,b)*2/.62);for(let i=0;i<n;i++)for(let j=0;j<2;j++){const t=-1+(i+.5+(j?.25:0))*2/n;if(t>1)continue;box([x+(a>b?t*a:0),.27+j*.36,z+(a>b?0:t*b)],[a>b?.29:.2,.17,a>b?.2:.29],(i+j)%4?'ped':'pedE',(rnd()-.5)*.05)}box([x,.86,z],[a>b?a:.26,.06,a>b?.26:b],'pedE')};
 mu(0,-Z,W,.2);mu(-W,0,.2,Z);mu(W,0,.2,Z);mu(-3.15,Z,1.95,.2);mu(3.15,Z,1.95,.2);
 /* portão com arco e cruz */for(const s of[-1,1]){box([s*1.12,1.2,Z],[.26,1.2,.3],'ped');box([s*1.12,2.46,Z],[.34,.08,.38],'pedE')}for(let i=0;i<8;i++){const a=i/8*3.1416,b=(i+1)/8*3.1416;viga([Math.cos(a)*1.12,2.5+Math.sin(a)*.62,Z],[Math.cos(b)*1.12,2.5+Math.sin(b)*.62,Z],.3,.24,'pedE',[0,0,1])}em([0,3.05,Z],0,()=>cruzM(0,0,.95,'ferro',.09));
 for(const s of[-1,1])em([s*.86,.1,Z],s*1.1,()=>{for(let i=0;i<5;i++)viga([-s*(.1+i*.17),0,0],[-s*(.1+i*.17),1.5-i*.06,0],.05,.05,'ferro');for(const y of[.3,1.2])viga([-s*.05,y,0],[-s*.85,y,0],.05,.05,'ferro')});
 /* cruzeiro no fundo */box([0,.16,-2.5],[1,.16,1],'pedE');box([0,.44,-2.5],[.68,.14,.68],'ped');em([0,.56,-2.5],0,()=>cruzM(0,0,2.6,'ped',.3));
 /* casinha do coveiro com a pá */em([-3.7,0,-2.8],0,()=>{paredes(0,.95,.85,1.7,'tab');telhado(1.7,.95,.85,.8,'tab',.25,.2,'madE');porta(0,0,.87,.36,1.25,0);viga([1.1,0,.6],[1,1.5,.3],.05,.05,'mad');box([1.12,.2,.62],[.14,.2,.02],'ferro')});
 /* ciprestes */for(const[x,z]of[[4.3,-3.3],[-4.4,3.2]]){cil([x,0,z],.12,.1,.6,'madE',7);for(let i=0;i<5;i++)folhas([x,1+i*.62,z],.62-i*.1,26,i%2?'folhaE':'folha',.2,1)}
 /* bancos */for(const s of[-1,1]){box([s*1.7,.38,-2.5],[.16,.05,.7],'ped');for(const z of[-3,-2])box([s*1.7,.17,z],[.13,.17,.1],'pedE')}}};
AS.tumba={l:'Túmulo',c:'Povo',oculto:1,r:1.7,f(){box([0,.1,.1],[.42,.1,.85],'terra');for(let i=0;i<20;i++)esfera([(rnd()-.5)*.7,.2+rnd()*.06,.1+(rnd()-.5)*1.5],.12+rnd()*.05,'terra',.6,4);em([0,0,-.85],0,()=>cruzM(0,0,1.25,'mad',.12));for(let i=0;i<4;i++)esfera([-.15+i*.1,.32,.35+(i%2)*.1],.07,i%2?'flor':'vela',1,4)}};
const capM_=(a,b,r,r2,m)=>{const n=9;for(let i=0;i<=n;i++){const t=i/n;esfera([a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t],r+(r2-r)*t,m,.85,7)}};

const mortalhaM=y=>{capM_([0,y+.16,-.8],[0,y+.18,-.45],.13,.22,'linho_');capM_([0,y+.18,-.45],[0,y+.16,.35],.22,.17,'linho_');capM_([0,y+.16,.35],[0,y+.12,.85],.17,.11,'linho_');for(const[z,r]of[[-.5,.215],[-.1,.215],[.32,.18]])cil([0,y+.17,z],r,r,.03,'corda',12,0)};
AS.mortalha={l:'Mortalha',c:'Povo',oculto:1,r:1.7,d:8,f(){mortalhaM(0)}};
AS.maca={l:'Maca',c:'Povo',oculto:1,r:2.4,d:8,f(){for(const s of[-1,1])viga([s*.34,.86,-1.55],[s*.34,.86,1.55],.07,.07,'mad');quad([-.34,.84,1],[.34,.84,1],[.34,.84,-1],[-.34,.84,-1],'vela');quad([.34,.83,1],[-.34,.83,1],[-.34,.83,-1],[.34,.83,-1],'vela');mortalhaM(.86)}};PORTE.cemiterio=1;
