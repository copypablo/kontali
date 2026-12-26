# Sistema visual dos carrosséis: molde das telas, componentes e estilos.
import re,pathlib
R=pathlib.Path(__file__).resolve().parent
def ic(n,s=48,c='currentColor',w='light'):
    t=(R/f'icones/{n}-{w}.svg').read_text(); return re.sub(r'<svg ',f'<svg class="ic" style="width:{s}px;height:{s}px;color:{c}" ',t,count=1)
sym='<path d="M0 96V24Q0 4 21 4H26V76Q26 96 6 96Z M31 50L56 25L75 44L69 50L97 78Q80 95 64 81Z"/><circle cx="82" cy="16" r="14"/>'
def fio(ys):
    """Fio contínuo: uma altura por tela, em coordenadas globais (1080 px por tela)."""
    d=f"M540 {ys[0]}"
    for i in range(1,len(ys)):
        e=i*1080; d+=f"H{e-70}C{e} {ys[i-1]} {e} {ys[i]} {e+70} {ys[i]}"
    return d+f"H{(len(ys)-1)*1080+500}"
def slide(i,n,t,c,thread):
    logo='negativa' if t=='pet' else 'principal'
    a='' if i==n else f'<span class="arrow {"b" if i==1 else ""}">{ic("arrow-right",56 if i==1 else 72)}</span>'
    return f'''<section class="s {t}"><svg class="thread" viewBox="{(i-1)*1080} 0 1080 1350"><path d="{thread}"/></svg>{c}
<img class="logo" src="../../../marca/01_Logotipos/horizontal/Kontali_horizontal_{logo}.svg"><span class="n">0{i} / 0{n}</span>{a}</section>'''
def cta(icone,texto,top=1218): return f'<span class="cta" style="top:{top}px">{ic(icone,44)}{texto}</span>'
def ln(icone,texto,sub='',v='',cls=''): return f'<div class="ln {cls}">{ic(icone,52)}<span>{texto}{f"<small>{sub}</small>" if sub else ""}</span>{f"<b>{v}</b>" if v else ""}</div>'
def lista(itens,top,h=126): return f'<div class="card list" style="left:84px;top:{top}px;width:912px;--h:{h}px">{"".join(ln(*x) for x in itens)}</div>'
def bloco(x,y,w,h,icone,titulo,texto='',cls=''): return f'<div class="card bl {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{ic(icone,64)}<div><h3>{titulo}</h3>{f"<small>{texto}</small>" if texto else ""}</div></div>'
def mini(x,y,icone,rotulo,valor,cls='',w=392): return f'<div class="card mini {cls}" style="left:{x}px;top:{y}px;width:{w}px"><span class="chip">{ic(icone,44)}</span><div><small>{rotulo}</small><strong>{valor}</strong></div></div>'
def row(l,v,cls=''): return f'<div class="row {cls}"><span>{l}</span><b>{v}</b></div>'
CSS='''@font-face{font-family:Inter;src:url(inter-latin-300-normal.woff2);font-weight:300}@font-face{font-family:Inter;src:url(inter-latin-400-normal.woff2);font-weight:400}@font-face{font-family:Inter;src:url(inter-latin-500-normal.woff2);font-weight:500}
*{box-sizing:border-box;margin:0}body{font-family:var(--kontali-font)}
.s{position:relative;width:1080px;height:1350px;overflow:hidden;background:var(--bg);color:var(--fg);--bg:var(--kontali-offwhite);--fg:var(--kontali-petroleo);--hi:var(--kontali-jade);--th:var(--kontali-jade)}
.pet{--bg:var(--kontali-petroleo);--fg:#fff;--hi:var(--kontali-menta);--th:var(--kontali-menta)}.menta{--bg:var(--kontali-menta)}
.s>*{position:absolute}.thread{inset:0}.thread path{fill:none;stroke:var(--th);stroke-width:2.5}
.logo{left:84px;top:84px;height:48px}.arrow.b{right:60px;bottom:60px;width:96px;height:96px;border-radius:50%;background:var(--kontali-petroleo);color:var(--kontali-menta);display:grid;place-items:center}.n{right:84px;top:92px;font-size:30px;font-variant-numeric:tabular-nums}.arrow{right:84px;bottom:76px;height:72px}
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
.list{padding:8px 40px}.ln{display:flex;align-items:center;gap:28px;height:var(--h,126px);border-bottom:1.5px solid var(--kontali-borda);font-size:40px;letter-spacing:-.02em;color:var(--kontali-petroleo)}.ln:last-child{border:0}.ln span{flex:1}.ln small{font-size:28px;letter-spacing:0;margin-top:2px}.ln b{font-weight:400;color:var(--kontali-texto-secundario)}.ln.ok b,.ln.ok span{font-weight:500;color:var(--kontali-jade)}.ln.ok .ic{color:var(--kontali-jade)}.ln.ok small{font-weight:400}
.leg{display:flex;gap:36px;font-size:30px}.leg span{display:flex;align-items:center;gap:12px}.leg u{width:22px;height:22px;border-radius:50%}
.chart{display:flex;gap:28px;margin-top:22px}.col{flex:1;text-align:center;font-size:30px}.bars{display:flex;align-items:flex-end;gap:8px;height:346px;border-bottom:2px solid var(--kontali-petroleo);margin-bottom:14px}.bars div{flex:1;border-radius:10px 10px 0 0;position:relative}.bars em{font-style:normal;font-weight:500;font-size:28px;position:absolute;left:0;right:0;top:16px;color:var(--kontali-petroleo)}.bars div:first-child em{color:#fff}
.calc h3{margin:18px 0 26px}.row{display:flex;justify-content:space-between;font-size:34px;padding:9px 0}.row b{font-weight:400;font-variant-numeric:tabular-nums}.tot{border-top:1.5px solid currentColor;margin-top:14px;padding-top:16px}.tot strong{font-size:58px}
.foto{left:84px;top:172px;width:912px;height:380px;border-radius:32px;object-fit:cover;object-position:50% 25%}
.cta{left:84px;top:1218px;display:flex;align-items:center;gap:16px;font-size:38px;font-weight:500;color:var(--kontali-menta)}
.bl{display:flex;flex-direction:column;justify-content:space-between}.bl .ic{color:var(--kontali-jade)}.bl.pt .ic{color:var(--kontali-menta)}.bl small{margin-top:10px;line-height:1.3}
.bub{background:#fff;color:var(--kontali-petroleo);border-radius:36px 36px 36px 8px;padding:28px 36px;font-size:38px;line-height:1.25;letter-spacing:-.02em}.bub.me{border-radius:36px 36px 8px 36px;background:var(--kontali-menta)}.bub.jd{background:var(--kontali-jade);color:#fff}
.menta .cta{color:var(--kontali-petroleo)}.off .cta{color:var(--kontali-jade)}
.list.pt .ln{color:#fff;border-color:#ffffff33}.list.tint{background:#d9f5e8}
.pet .arrow.b{background:var(--kontali-menta);color:var(--kontali-petroleo)}.mini small,.mini strong{white-space:nowrap}
.ph{object-fit:cover;border-radius:32px}'''
def salvar(nome,telas,ys):
    f=fio(ys); n=len(telas)
    corpo='\n'.join(slide(i,n,t,c,f) for i,(t,c) in enumerate(telas,1))
    (R/f'{nome}.html').write_text('<!doctype html><html lang="pt-BR"><meta charset="utf-8"><link rel="stylesheet" href="../../../marca/03_Aplicacoes_e_Templates/02_Digital/tokens.css"><style>'+CSS+'</style><body>'+corpo+'</body></html>')
def montar(nome,telas,css=''):
    """Carrossel com conceito próprio. Cada tela: (tema, html). O fio é exclusivo do carrossel 01."""
    n=len(telas); corpo=''
    for i,(t,c) in enumerate(telas,1):
        logo='negativa' if t=='pet' else 'principal'
        a='' if i==n else f'<span class="arrow">{ic("arrow-right",72)}</span>'
        corpo+=f'<section class="s {t} t{i}">{c}<img class="logo" src="../../../marca/01_Logotipos/horizontal/Kontali_horizontal_{logo}.svg"><span class="n">0{i} / 0{n}</span>{a}</section>\n'
    (R/f'{nome}.html').write_text('<!doctype html><html lang="pt-BR"><meta charset="utf-8"><link rel="stylesheet" href="../../../marca/03_Aplicacoes_e_Templates/02_Digital/tokens.css"><style>'+CSS+css+'</style><body>'+corpo+'</body></html>')
