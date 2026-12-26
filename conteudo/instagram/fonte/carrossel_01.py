from sistema import *
s=[]
s.append(('menta',f'''<svg class="super" viewBox="0 0 100 100">{sym}</svg>
<h1>Vendeu.<br>Já recebeu?</h1><img class="pessoa" src="img/mulher-recorte.png">
<div class="card mini" style="left:84px;top:930px"><span class="chip">{ic('receipt',44)}</span><div><small>Venda fechada</small><strong>R$ 12.000</strong></div></div>
<div class="card mini pt" style="left:84px;top:1094px"><span class="chip">{ic('bank',44)}</span><div><small>Já na conta</small><strong>R$ 3.000</strong></div></div>'''))
s.append(('off',f'''<h2>Receita é o que<br>a empresa <i>vendeu.</i></h2>
<div class="card doc" style="left:84px;top:500px;width:392px;height:380px">{ic('receipt',52)}<h3>Nota da venda</h3><div class="sk" style="width:86%"></div><div class="sk" style="width:58%"></div><hr><small>Total</small><strong class="v">R$ 12.000</strong></div>
<div class="card tint ctr" style="left:604px;top:500px;width:392px;height:380px">{ic('storefront',96)}<strong>Receita</strong><small>Conta no mês<br>da entrega</small></div>
<span class="tip" style="left:504px;top:654px">{ic('arrow-right',48)}</span>
<p style="top:948px">Ela conta quando o produto é entregue ou o serviço é prestado.</p><p class="hi" style="top:1090px">Mesmo que o cliente pague depois.</p>'''))
par=''.join(f'<div class="ln {"ok" if k==1 else ""}">{ic("check-circle" if k==1 else "clock",52)}<span>Parcela {k} de 4<small>{"Recebida" if k==1 else f"A receber no mês {k}"}</small></span><b>R$ 3.000</b></div>' for k in range(1,5))
s.append(('pet',f'''<h2>Caixa é o que<br>já <i>entrou na conta.</i></h2>
<div class="card list" style="left:84px;top:480px;width:912px">{par}</div>
<p style="top:1040px;width:760px">É com esse dinheiro que você paga fornecedor, salário e imposto.</p>'''))
cols=''.join(f'<div class="col"><div class="bars"><div style="height:{330 if k==1 else 4}px;background:{"var(--kontali-jade)" if k==1 else "var(--kontali-borda)"}">{"<em>12 mil</em>" if k==1 else ""}</div><div style="height:82px;background:var(--kontali-menta)"><em>3 mil</em></div></div><span>Mês {k}</span></div>' for k in range(1,5))
s.append(('off',f'''<h2>A mesma venda,<br><i>dois ritmos.</i></h2>
<div class="card" style="left:84px;top:480px;width:912px;padding:40px 44px 32px"><div class="leg"><span><u style="background:var(--kontali-jade)"></u>Receita</span><span><u style="background:var(--kontali-menta)"></u>Caixa</span></div><div class="chart">{cols}</div></div>
<p style="top:1068px;width:860px">A venda aparece inteira no mês 1.<br>O dinheiro chega em quatro partes.</p>'''))
s.append(('menta',f'''<h2>Dá para ter lucro e<br><i>faltar dinheiro.</i></h2>
<div class="card calc" style="left:84px;top:480px;width:444px;height:524px">{ic('trend-up',60,'var(--kontali-jade)')}<h3>Resultado<br>do mês 1</h3>{row('Receita','12.000')}{row('Custos','− 8.000')}<div class="tot"><small>Lucro</small><strong>R$ 4.000</strong></div></div>
<div class="card calc pt" style="left:552px;top:480px;width:444px;height:524px">{ic('trend-down',60,'var(--kontali-menta)')}<h3>Conta<br>no mês 1</h3>{row('Entrou','3.000')}{row('Saiu','− 8.000')}<div class="tot"><small>Falta</small><strong>R$ 5.000</strong></div></div>
<p style="top:1048px;width:780px">O lucro existe no papel.<br>O boleto depende do saldo.</p><p class="note" style="top:1206px;color:var(--fg)">Exemplo ilustrativo: custos pagos no mês 1, conta partindo de zero.</p>'''))
q=''.join(f'<div class="ln">{ic(a,52)}<span>{b}</span></div>' for a,b in [('receipt','Quanto a empresa vendeu?'),('bank','Quanto entrou na conta?'),('clock','Quanto falta receber, e quando?')])
s.append(('pet',f'''<img class="foto" src="img/homem.jpg"><h2 style="top:590px;font-size:80px">No fechamento,<br><i>confira três números.</i></h2>
<div class="card list" style="left:84px;top:800px;width:912px">{q}</div>
<span class="cta">{ic('bookmark-simple',44)}Salve para consultar</span>'''))
salvar('01-receita-e-caixa',s,[1060,690,810,640,790,1020])
