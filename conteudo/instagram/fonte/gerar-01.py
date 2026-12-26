import re,pathlib
R=pathlib.Path(__file__).resolve().parent
def ic(n,s=48,c='currentColor'):
    t=(R/f'icones/{n}-light.svg').read_text(); return re.sub(r'<svg ',f'<svg class="ic" style="width:{s}px;height:{s}px;color:{c}" ',t,count=1)
sym='<path d="M0 96V24Q0 4 21 4H26V76Q26 96 6 96Z M31 50L56 25L75 44L69 50L97 78Q80 95 64 81Z"/><circle cx="82" cy="16" r="14"/>'
N=6
# fio contínuo: coordenadas globais, 1080 px por tela
thread='M540 1060H1010C1080 1060 1080 690 1150 690H2090C2160 690 2160 810 2230 810H3170C3240 810 3240 640 3310 640H4250C4320 640 4320 790 4390 790H5330C5400 790 5400 1020 5470 1020H5900'
def slide(i,t,c,arrow=True):
    logo='negativa' if t=='pet' else 'principal'
    a=f'<span class="arrow {'b' if i==1 else ''}">{ic("arrow-right",56 if i==1 else 72)}</span>' if arrow else ''
    return f'''<section class="s {t}"><svg class="thread" viewBox="{(i-1)*1080} 0 1080 1350"><path d="{thread}"/></svg>{c}
<img class="logo" src="../../../marca/01_Logotipos/horizontal/Kontali_horizontal_{logo}.svg"><span class="n">0{i} / 0{N}</span>{a}</section>'''
def row(l,v,cls=''): return f'<div class="row {cls}"><span>{l}</span><b>{v}</b></div>'
s=[]
s.append(slide(1,'menta',f'''<svg class="super" viewBox="0 0 100 100">{sym}</svg>
<h1>Vendeu.<br>Já recebeu?</h1><img class="pessoa" src="img/mulher-recorte.png">
<div class="card mini" style="left:84px;top:930px"><span class="chip">{ic('receipt',44)}</span><div><small>Venda fechada</small><strong>R$ 12.000</strong></div></div>
<div class="card mini pt" style="left:84px;top:1094px"><span class="chip">{ic('bank',44)}</span><div><small>Já na conta</small><strong>R$ 3.000</strong></div></div>'''))
s.append(slide(2,'off',f'''<h2>Receita é o que<br>a empresa <i>vendeu.</i></h2>
<div class="card doc" style="left:84px;top:500px;width:392px;height:380px">{ic('receipt',52)}<h3>Nota da venda</h3><div class="sk" style="width:86%"></div><div class="sk" style="width:58%"></div><hr><small>Total</small><strong class="v">R$ 12.000</strong></div>
<div class="card tint ctr" style="left:604px;top:500px;width:392px;height:380px">{ic('storefront',96)}<strong>Receita</strong><small>Conta no mês<br>da entrega</small></div>
<span class="tip" style="left:504px;top:654px">{ic('arrow-right',48)}</span>
<p style="top:948px">Ela conta quando o produto é entregue ou o serviço é prestado.</p><p class="hi" style="top:1090px">Mesmo que o cliente pague depois.</p>'''))
par=''.join(f'<div class="ln {"ok" if k==1 else ""}">{ic("check-circle" if k==1 else "clock",52)}<span>Parcela {k} de 4<small>{"Recebida" if k==1 else f"A receber no mês {k}"}</small></span><b>R$ 3.000</b></div>' for k in range(1,5))
s.append(slide(3,'pet',f'''<h2>Caixa é o que<br>já <i>entrou na conta.</i></h2>
<div class="card list" style="left:84px;top:480px;width:912px">{par}</div>
<p style="top:1040px;width:760px">É com esse dinheiro que você paga fornecedor, salário e imposto.</p>'''))
cols=''.join(f'<div class="col"><div class="bars"><div style="height:{330 if k==1 else 4}px;background:{"var(--kontali-jade)" if k==1 else "var(--kontali-borda)"}">{"<em>12 mil</em>" if k==1 else ""}</div><div style="height:82px;background:var(--kontali-menta)"><em>3 mil</em></div></div><span>Mês {k}</span></div>' for k in range(1,5))
s.append(slide(4,'off',f'''<h2>A mesma venda,<br><i>dois ritmos.</i></h2>
<div class="card" style="left:84px;top:480px;width:912px;padding:40px 44px 32px"><div class="leg"><span><u style="background:var(--kontali-jade)"></u>Receita</span><span><u style="background:var(--kontali-menta)"></u>Caixa</span></div><div class="chart">{cols}</div></div>
<p style="top:1068px;width:860px">A venda aparece inteira no mês 1.<br>O dinheiro chega em quatro partes.</p>'''))
s.append(slide(5,'menta',f'''<h2>Dá para ter lucro e<br><i>faltar dinheiro.</i></h2>
<div class="card calc" style="left:84px;top:480px;width:444px;height:524px">{ic('trend-up',60,'var(--kontali-jade)')}<h3>Resultado<br>do mês 1</h3>{row('Receita','12.000')}{row('Custos','− 8.000')}<div class="tot"><small>Lucro</small><strong>R$ 4.000</strong></div></div>
<div class="card calc pt" style="left:552px;top:480px;width:444px;height:524px">{ic('trend-down',60,'var(--kontali-menta)')}<h3>Conta<br>no mês 1</h3>{row('Entrou','3.000')}{row('Saiu','− 8.000')}<div class="tot"><small>Falta</small><strong>R$ 5.000</strong></div></div>
<p style="top:1048px;width:780px">O lucro existe no papel.<br>O boleto depende do saldo.</p><p class="note" style="top:1206px;color:var(--fg)">Exemplo ilustrativo: custos pagos no mês 1, conta partindo de zero.</p>'''))
q=''.join(f'<div class="ln">{ic(a,52)}<span>{b}</span></div>' for a,b in [('receipt','Quanto a empresa vendeu?'),('bank','Quanto entrou na conta?'),('clock','Quanto falta receber, e quando?')])
s.append(slide(6,'pet',f'''<img class="foto" src="img/homem.jpg"><h2 style="top:590px;font-size:80px">No fechamento,<br><i>confira três números.</i></h2>
<div class="card list" style="left:84px;top:800px;width:912px">{q}</div>
<span class="cta">{ic('bookmark-simple',44)}Salve para consultar</span>''',False))
css='''@font-face{font-family:Inter;src:url(inter-latin-300-normal.woff2);font-weight:300}@font-face{font-family:Inter;src:url(inter-latin-400-normal.woff2);font-weight:400}@font-face{font-family:Inter;src:url(inter-latin-500-normal.woff2);font-weight:500}
*{box-sizing:border-box;margin:0}body{font-family:var(--kontali-font)}
.s{position:relative;width:1080px;height:1350px;overflow:hidden;background:var(--bg);color:var(--fg);--bg:var(--kontali-offwhite);--fg:var(--kontali-petroleo);--hi:var(--kontali-jade);--th:var(--kontali-jade)}
.pet{--bg:var(--kontali-petroleo);--fg:#fff;--hi:var(--kontali-menta);--th:var(--kontali-menta)}.menta{--bg:var(--kontali-menta)}
.s>*{position:absolute}.thread{inset:0}.thread path{fill:none;stroke:var(--th);stroke-width:2.5}
.logo{left:84px;top:84px;height:48px}.menta .arrow.b{right:60px;bottom:60px;width:96px;height:96px;border-radius:50%;background:var(--kontali-petroleo);color:var(--kontali-menta);display:grid;place-items:center}.n{right:84px;top:92px;font-size:30px;font-variant-numeric:tabular-nums}.arrow{right:84px;bottom:76px;height:72px}
.ic{display:block;flex:none}
h1{left:84px;top:196px;font-weight:300;font-size:148px;line-height:1;letter-spacing:-.05em}
h2{left:84px;top:212px;width:940px;font-weight:500;font-size:92px;line-height:1.08;letter-spacing:-.045em}h2 i{font-style:normal;color:var(--hi)}
p{left:84px;width:840px;font-size:44px;line-height:1.32;letter-spacing:-.02em}p.hi{color:var(--hi);font-weight:500}p.note{font-size:26px;color:var(--kontali-texto-secundario)}
.super{width:1500px;height:1500px;left:90px;top:500px;fill:#fff;opacity:.34}.pessoa{left:-130px;top:479px;width:1404px}
.card{background:#fff;color:var(--kontali-petroleo);border:1.5px solid var(--kontali-borda);border-radius:32px;padding:36px}.pet .card{border:0}
.card small{display:block;font-size:30px;color:var(--kontali-texto-secundario)}.card strong{font-weight:500;letter-spacing:-.03em}
.card.pt{background:var(--kontali-petroleo);color:#fff;border-color:var(--kontali-petroleo)}.card.pt small{color:#ffffffc0}
.mini{display:flex;align-items:center;gap:24px;padding:24px 36px 24px 24px;border:0;width:392px}.mini strong{font-size:46px}.mini small{font-size:28px}
.mini.pt{background:var(--kontali-jade)}.mini.pt small{color:#fff}
.chip{width:84px;height:84px;border-radius:22px;display:grid;place-items:center;background:var(--kontali-menta);color:var(--kontali-petroleo)}
h3{font-weight:500;font-size:40px;line-height:1.15;letter-spacing:-.03em}
.doc h3{margin:18px 0 22px}.sk{height:14px;border-radius:7px;background:var(--kontali-borda);margin-bottom:14px}hr{border:0;border-top:1.5px solid var(--kontali-borda);margin:26px 0 18px}.v{font-size:50px}
.tint{background:#d9f5e8;border-color:#a9e6cd}.ctr{display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}.ctr strong{font-size:64px;margin:20px 0 8px}
.tip{width:72px;height:72px;border-radius:50%;background:var(--kontali-jade);color:#fff;display:grid;place-items:center}
.list{padding:8px 40px}.ln{display:flex;align-items:center;gap:28px;height:126px;border-bottom:1.5px solid var(--kontali-borda);font-size:40px;letter-spacing:-.02em;color:var(--kontali-petroleo)}.ln:last-child{border:0}.ln span{flex:1}.ln small{font-size:28px;letter-spacing:0;margin-top:2px}.ln b{font-weight:400;color:var(--kontali-texto-secundario)}.ln.ok b,.ln.ok span{font-weight:500;color:var(--kontali-jade)}.ln.ok .ic{color:var(--kontali-jade)}.ln.ok small{font-weight:400}
.leg{display:flex;gap:36px;font-size:30px}.leg span{display:flex;align-items:center;gap:12px}.leg u{width:22px;height:22px;border-radius:50%}
.chart{display:flex;gap:28px;margin-top:22px}.col{flex:1;text-align:center;font-size:30px}.bars{display:flex;align-items:flex-end;gap:8px;height:346px;border-bottom:2px solid var(--kontali-petroleo);margin-bottom:14px}.bars div{flex:1;border-radius:10px 10px 0 0;position:relative}.bars em{font-style:normal;font-weight:500;font-size:28px;position:absolute;left:0;right:0;top:16px;color:var(--kontali-petroleo)}.bars div:first-child em{color:#fff}
.calc h3{margin:18px 0 26px}.row{display:flex;justify-content:space-between;font-size:34px;padding:9px 0}.row b{font-weight:400;font-variant-numeric:tabular-nums}.tot{border-top:1.5px solid currentColor;margin-top:14px;padding-top:16px}.tot strong{font-size:58px}
.foto{left:84px;top:172px;width:912px;height:380px;border-radius:32px;object-fit:cover;object-position:50% 25%}
.cta{left:84px;top:1218px;display:flex;align-items:center;gap:16px;font-size:38px;font-weight:500;color:var(--kontali-menta)}'''
(R/'01-receita-e-caixa.html').write_text('<!doctype html><html lang="pt-BR"><meta charset="utf-8"><link rel="stylesheet" href="../../../marca/03_Aplicacoes_e_Templates/02_Digital/tokens.css"><style>'+css+'</style><body>'+'\n'.join(s)+'</body></html>')
