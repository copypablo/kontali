// uso: node conteudo/instagram/fonte/exportar.js 01-receita-e-caixa
const {chromium}=require('playwright'),path=require('path'),n=process.argv[2];
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+path.join(__dirname,n+'.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForLoadState('networkidle');
const s=await p.$$('.s');for(let i=0;i<s.length;i++)await s[i].screenshot({path:path.join(__dirname,'..',n,(i?`0${i+1}-tela.png`:'01-capa.png'))});
await b.close()})();
