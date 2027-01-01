/* ===== celeiro: espigueiro de madeira sobre pés de pedra, para o rato não subir ===== */
AS.celeiro={l:'Celeiro',c:'Estoque',r:7.4,f(){const Y=1.45,w=2,d=3.9,h=2.5;
 for(const x of[-1.55,1.55])for(const z of[-3.2,-1.07,1.07,3.2]){cil([x,0,z],.42,.3,1,'ped',10);cil([x,1,z],.62,.66,.16,'pedE',14)}
 for(const x of[-1.55,1.55])viga([x,1.26,-d-.15],[x,1.26,d+.15],.26,.24);for(const z of[-3.2,-1.07,1.07,3.2])viga([-w-.1,1.38,z],[w+.1,1.38,z],.2,.18);
 paredes(Y,w-.08,d-.08,h,'madC');
 for(const s of[-1,1]){for(let i=0;i<20;i++){const z=-d+.12+i*(2*d-.24)/19;box([s*w,Y+h/2,z],[.05,h/2-.12,.115],i%3?'mad':'madC')}for(const y of[Y+.1,Y+h*.5,Y+h-.08])viga([s*(w+.06),y,-d],[s*(w+.06),y,d],.12,.16)}
 for(const s of[-1,1]){for(let i=0;i<11;i++){const x=-w+.12+i*(2*w-.24)/10;if(s>0&&Math.abs(x)<.7)continue;box([x,Y+h/2,s*d],[.115,h/2-.12,.05],i%3?'mad':'madC')}for(const y of[Y+.1,Y+h-.08])viga([-w,y,s*(d+.06)],[w,y,s*(d+.06)],.12,.16)}
 for(const x of[-w,w])for(const z of[-d,d])viga([x,Y-.05,z],[x,Y+h,z],.24,.24);
 telhado(Y+h,w,d,2.1,'tel',.55,.55,'madC');porta(0,Y,d+.04,.55,1.95,0,'madE');
 for(let i=0;i<5;i++)box([0,.15+i*.27,d+1.75-i*.33],[.72,.15+i*.0,.2],'ped');for(let i=1;i<5;i++)box([0,(.15+i*.27)/2-.07,d+1.75-i*.33],[.7,(.15+i*.27)/2-.07,.2],'pedE');
 em([0,Y+h+.95,d+.08],0,()=>{viga([0,0,.05],[0,0,1.05],.13,.13);viga([0,-.02,.95],[0,-1.7,.95],.05,.05,'corda');sacoG(0,-2.45,.95,.95)});
 sacoG(-1.5,0,d+1,1);sacoG(-.95,0,d+1.45,.9);sacoG(-1.55,.0,d+1.75,.95);cil([1.55,0,d+1.2],.42,.52,.42,'pal',12,1,'trigo');for(let i=0;i<22;i++){const a=i*2.4,q=.36*Math.sqrt(i/22);esfera([1.55+Math.cos(a)*q,.45+.09*(1-q),d+1.2+Math.sin(a)*q],.07,'trigo',1,4)}
 for(let i=0;i<4;i++)em([2.75,0,-2+i*.55],0,()=>{cil([0,.0,0],.2,.09,.5,'trigo',8);cil([0,.45,0],.09,.24,.45,'trigo',8)})}};PORTE.celeiro=2;
