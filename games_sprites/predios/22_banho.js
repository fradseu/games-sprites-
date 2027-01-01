/* ===== casa de banho: salão de pedra com respiro no telhado, fornalha, tinas e ervas ===== */
if(!MT.aguaT_)MT.aguaT_=['#79b3bd',7];if(!MT.linho_)MT.linho_=['#e6dcc4',7];
const tinaB=(x,z,r,h=.72)=>{cil([x,0,z],r*.93,r,h,'mad',18,0);cil([x,0,z],r*.84,r*.88,h-.02,'madE',18,0);for(const y of[.14,h-.2])cil([x,y,z],r*.965,r*.975,.06,'ferro',18,0);cil([x,h-.2,z],r*.9,r*.9,.05,'aguaT_',18,1);for(let i=0;i<7;i++){const a=i*2.4,q=r*.25+(i%3)*r*.2;esfera([x+Math.cos(a)*q,h-.13,z+Math.sin(a)*q],.045,i%2?'flor':'vela',.5,4)}},
 feixeB=(x,y,z)=>{viga([x,y,z],[x,y-.14,z],.03,.03,'corda');for(let i=0;i<9;i++){const a=i*.7;esfera([x+Math.cos(a)*.07,y-.24-(i%3)*.09,z+Math.sin(a)*.07],.075,i%3?'folha':i%2?'flor':'folhaE',1.5,4)}};
AS.banho={l:'Casa de banho',c:'Serviço',r:7.4,f(){const W=3.5,D=2,zc=-1.55;box([0,.05,.2],[4,.05,3.7],'ped');
 casinha(0,zc,W,D,2.5,{par:'ped',enx:0,tel:'tel',alt:2.3});const z=zc+D;
 for(const x of[2.3])janela(x,1.75,z+.05,.42,.55,0,{luz:1,folha:'azul'});
 for(let i=0;i<2;i++)box([0,.12+i*.13,z+.75-i*.28],[.95,.09,.3],'pedE');
 /* fornalha que esquenta a água */em([2.5,0,z+1.05],0,()=>{box([0,.62,0],[.78,.62,.66],'tij');box([0,1.3,0],[.86,.07,.74],'pedE');box([0,.45,.67],[.36,.3,.03],'escuro');esfera([-.08,.3,.68],.13,'luz',.7,5);esfera([.13,.28,.68],.1,'ambar',.7,5);cil([0,1.36,0],.44,.56,.5,'ferro',14,0);cil([0,1.72,0],.5,.5,.05,'aguaT_',14,1)});chamine(2.5,1.3,z+.45,2.9,'tij');
 /* tinas no pátio, uma delas com cortina de linho */tinaB(-2.35,1.75,.92);tinaB(-.35,2.75,.78);
 for(const x of[-3.45,-1.25])viga([x,0,z+.55],[x,2.25,z+.55],.11,.11,'mad');viga([-3.6,2.2,z+.55],[-1.1,2.2,z+.55],.09,.09,'mad');for(let i=0;i<9;i++)box([-3.3+i*.24,1.45,z+.58+(i%2)*.05],[.125,.7,.02],'linho_');
 /* banco com toalhas, baldes e barril */box([1.15,.45,3.2],[.75,.05,.24],'mad');for(const s of[-.6,.6])box([1.15+s,.21,3.2],[.05,.21,.2],'madE');for(let i=0;i<3;i++)box([.85,.54+i*.09,3.2],[.24,.04,.17],i%2?'aguaT_':'linho_');box([1.45,.54,3.2],[.2,.04,.16],'linho_');
 for(const[x,z]of[[3.3,3],[2.75,3.35]]){cil([x,0,z],.19,.24,.4,'mad',10,0);cil([x,.3,z],.2,.2,.03,'aguaT_',10,1)}cil([3.3,0,1.75],.34,.34,.95,'mad',14);for(const y of[.18,.68])cil([3.3,y,1.75],.36,.36,.06,'ferro',14,0);
 /* vidraças dos lados, com chumbo e moldura de madeira */for(const q of[-1,1]){const X=q*3.86;for(const c of[.62,2.12,3.62])viga([X,0,c],[X,2.2,c],.13,.13,'mad');for(const y of[.3,2.15])viga([X,y,.62],[X,y,3.62],.11,.11,'mad');box([X,.15,2.12],[.09,.15,1.5],'ped');for(let i=1;i<8;i++)if(i!==4)viga([X,.3,.62+i*.375],[X,2.15,.62+i*.375],.028,.028,'ferro');for(const y of[.67,1.04,1.41,1.78])viga([X,y,.62],[X,y,3.62],.028,.028,'ferro')}
 /* lenha da fornalha */for(let j=0;j<3;j++)for(let i=0;i<4-j;i++)viga([3.35+0*i,.13+j*.22,-.1+i*.25+j*.12],[4,.13+j*.22,-.1+i*.25+j*.12],.2,.2,j%2?'madC':'mad');
 /* ervas penduradas e placa com a tina */for(const x of[-1.15,-.92,.95,1.2])feixeB(x,2.35,z+.16);
 em([3.45,0,3.8],0,()=>{viga([0,0,0],[0,2.4,0],.12,.12,'mad');viga([.05,2.25,0],[-1.05,2.25,0],.09,.09,'mad');for(const x of[-.3,-.85])viga([x,2.25,0],[x,2.02,0],.03,.03,'ferro');box([-.57,1.62,0],[.44,.42,.05],'vela');box([-.57,1.48,.07],[.27,.11,.03],'mad');for(const s of[-1,0,1])viga([-.57+s*.14,1.66,.07],[-.52+s*.14,1.88,.07],.035,.03,'aguaT_')})}};
/* quem toma banho: visto de costas, só cabeça e ombros acima da água */
if(!MT.pele)MT.pele=['#c79a76',11];if(!MT.cabE)MT.cabE=['#3a2618',11];if(!MT.cabR)MT.cabR=['#6e4022',11];
const ombrosB=(w)=>{for(let i=-6;i<=6;i++){const t=i/6;esfera([t*w,.1-Math.abs(t)**2.4*.09,0],.135-Math.abs(t)*.03,'pele',.95,9)}cil([0,.14,0],.075,.07,.17,'pele',12,0)};
AS.banhH={l:'No banho',c:'Povo',oculto:1,r:1.1,d:8,f(){ombrosB(.24);esfera([0,.42,.01],.135,'pele',1.12,10);esfera([0,.45,-.03],.142,'cabE',1.05,10)}};
AS.banhM={l:'No banho',c:'Povo',oculto:1,r:1.1,d:8,f(){ombrosB(.19);esfera([0,.41,.01],.128,'pele',1.12,10);esfera([0,.44,-.03],.138,'cabR',1.08,10);esfera([0,.6,-.06],.085,'cabR',.9,8);cil([0,.54,-.05],.075,.075,.03,'linho_',10,0)}};
