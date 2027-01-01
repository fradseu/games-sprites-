/* ===== forca: estrado de madeira com escada e trave. Obra do prefeito ===== */
AS.forca={l:'Forca',c:'Defesa',r:3.6,f(){const H=1.55;for(const x of[-1.7,0,1.7])for(const z of[-1.5,0,1.5])viga([x,0,z],[x,H,z],.2,.2,'madE');for(const z of[-1.5,1.5])for(const s of[-1,1])viga([s*1.7,.15,z],[0,H-.1,z],.1,.1,'mad');for(const x of[-1.7,1.7])viga([x,.15,-1.5],[x,H-.1,1.5],.1,.1,'mad');
 for(let i=0;i<11;i++)box([-1.8+i*.36,H+.06,0],[.165,.06,1.75],i%3?'mad':'madC');box([.45,H+.13,.1],[.5,.02,.5],'madE');for(const s of[-1,1])box([.45+s*.36,H+.16,.1],[.05,.02,.46],'ferro');
 for(const x of[-1.45,1.55]){viga([x,H,-1.2],[x,H+3.5,-1.2],.24,.24,'madE');viga([x,H+.9,-1.2],[x+(x<0?.8:-.8),H+.1,-1.2],.12,.12,'mad');viga([x,H+2.7,-1.2],[x+(x<0?.75:-.75),H+3.4,-1.2],.13,.13,'mad')}viga([-1.8,H+3.55,-1.2],[1.9,H+3.55,-1.2],.26,.28,'madE');
 for(const x of[-1.75,1.75]){viga([x,H,.4],[x,H+.95,.4],.1,.1,'mad');viga([x,H,1.65],[x,H+.95,1.65],.1,.1,'mad');viga([x,H+.95,.3],[x,H+.95,1.7],.1,.1,'madC')}
 for(let i=0;i<5;i++)box([-.9,.15+i*.31,3.1-i*.32],[.55,.07,.2],i%2?'mad':'madC');for(const s of[-1,1])viga([-.9+s*.55,.05,3.3],[-.9+s*.55,H,1.7],.09,.2,'madE');
 barril(2.5,0,1.1,.3,.75);for(let i=0;i<4;i++)viga([-2.6+i*.16,.1,-1.2],[-2.6+i*.16,.1,.6],.13,.13,i%2?'mad':'madC')}};PORTE.forca=1;
