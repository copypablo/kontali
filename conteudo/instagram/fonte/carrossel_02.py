# Conceito: o carrossel inteiro é uma conversa. Os balões são o layout.
from sistema import *
def b(x,y,w,h,cor,txt,lado,fs=100,cls=''):
    r='90px 90px 90px 0' if lado=='e' else '90px 90px 0 90px'
    return f'<div class="b {cor} {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{r};font-size:{fs}px">{txt}</div>'
css='''.b{white-space:nowrap;padding:80px 68px;line-height:1.1;letter-spacing:-.045em;font-weight:300;background:#fff;color:var(--kontali-petroleo)}.b.m{background:var(--kontali-menta)}.b.j{background:var(--kontali-jade);color:#fff}.b.p{background:var(--kontali-petroleo);color:#fff}
.b.c{display:flex;align-items:center;padding:0 48px;border-radius:52px!important;font-weight:400;letter-spacing:-.025em}
.pts{display:flex;gap:22px;margin-top:56px}.pts u{width:30px;height:30px;border-radius:50%;background:currentColor}.pts u+u{opacity:.6}.pts u+u+u{opacity:.3}
.t4 .arrow{display:none}.t1 .logo{top:1218px}.t1 .n{top:92px;display:none}.t1 .arrow{bottom:60px}
.cen{position:absolute;left:68px;right:68px;border-top:1.5px solid #ffffff55;padding-top:30px;font-size:40px;letter-spacing:-.02em;font-weight:400;display:flex;justify-content:space-between}'''
s=[('pet',f'''<img src="img/conversa.jpg" style="left:0;top:0;width:1080px;height:790px;object-fit:cover;object-position:72% 50%"><h1 style="top:880px;font-size:132px">Digital também<br><span style="color:var(--hi)">pode ser perto.</span></h1>'''),
('off',b(84,470,912,600,'p','Quero abrir<br>outra unidade.<br><span style="color:var(--kontali-menta)">Será que dá?</span>','d',122)),
('menta',b(84,210,912,600,'','Depende.<br>Antes, me conta<br>três coisas.','e',112)+'<div class="pts" style="left:110px;top:850px"><u></u><u></u><u></u></div>'),
('pet',b(84,200,640,150,'c','Qual é o objetivo?','e',52)+b(286,374,710,150,'m c','Vender em outro bairro.','d',52)+b(84,564,776,150,'c','Quanto dá para investir?','e',52)+b(436,738,560,150,'m c','Uns R$ 80 mil.','d',52)+b(84,928,776,150,'c','Até quando quer decidir?','e',52)+b(536,1102,460,150,'m c','Até março.','d',52)),
('off',b(84,210,912,890,'j','Agora dá para<br>comparar.<div class="cen" style="top:400px"><span>Abrir em março</span><b style="font-weight:500">caixa mais apertado</b></div><div class="cen" style="top:530px"><span>Abrir em agosto</span><b style="font-weight:500">caixa mais folgado</b></div><div class="cen" style="top:660px"><span>Testar antes</span><b style="font-weight:500">risco menor</b></div>','e',112)),
('pet',f'''<h1 style="top:250px;font-size:132px;line-height:1.04">Digital na rotina.<br><span style="color:var(--hi)">Humana nas<br>decisões.</span></h1><div style="left:84px;top:930px;width:912px;height:150px;border-radius:75px;background:#fff;color:var(--kontali-texto-secundario);display:flex;align-items:center;justify-content:space-between;padding:0 24px 0 52px;font-size:44px;letter-spacing:-.02em"><span>Qual decisão está na sua mesa?</span><span style="width:104px;height:104px;border-radius:50%;background:var(--kontali-menta);color:var(--kontali-petroleo);display:grid;place-items:center">{ic('paper-plane-tilt',52)}</span></div><p style="top:1130px;color:var(--hi);font-weight:500">Converse com a Kontali</p>''')]
montar('02-digital-pode-ser-perto',s,css)
