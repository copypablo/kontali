{
const $ = id => document.getElementById(id);

// O ponto final do título cresce com a rolagem até ocupar a tela.
// Sem movimento (preferência do sistema), as duas telas aparecem uma abaixo da outra.
const abre = $('inicio'), cena = abre.firstElementChild, verde = $('verde'), ponto = $('ponto');
if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
  abre.classList.add('vivo');
  let x, y, r0, r1, pedido;
  const mover = () => {
    pedido = 0;
    const k = Math.min(1, Math.max(0, -abre.getBoundingClientRect().top / ((abre.offsetHeight - cena.offsetHeight) * .72)));
    verde.style.clipPath = `circle(${r0 + (r1 - r0) * k ** 2.4}px at ${x}px ${y}px)`;
    verde.firstElementChild.style.opacity = Math.min(1, Math.max(0, (k - .7) / .25));
  };
  const medir = () => {
    const c = cena.getBoundingClientRect(), p = ponto.getBoundingClientRect();
    r0 = p.width / 2; x = p.left - c.left + r0; y = p.top - c.top + r0;
    r1 = Math.hypot(Math.max(x, c.width - x), Math.max(y, c.height - y)) + 2;
    mover();
  };
  addEventListener('scroll', () => { pedido ||= requestAnimationFrame(mover); }, { passive: true });
  const ro = new ResizeObserver(medir);
  ro.observe(cena); medir();
  document.fonts?.ready.then(medir);
}

// Dúvida escolhida: troca o painel e já prepara a mensagem.
const assunto = $('assunto');
const escolher = k => {
  if (!$('q-' + k)) return;
  $('q-' + k).checked = true;
  document.querySelectorAll('[data-p]').forEach(u => { u.hidden = u.dataset.p !== k; });
};
document.querySelectorAll('[name=q]').forEach(i => i.addEventListener('change', () => { escolher(i.value); assunto.value = i.value; }));

$('form').addEventListener('submit', async e => {
  e.preventDefault();
  const msg = `Olá, Kontali. Quero entender ${assunto.selectedOptions[0].textContent}.`;
  try { await navigator.clipboard.writeText(msg); $('aviso').textContent = 'Mensagem copiada. Agora é só colar no direct.'; }
  catch { $('aviso').textContent = 'Não deu para copiar. Sua mensagem: ' + msg; }
});

// Na prévia do Claude, mantém as escolhas quando uma nova versão é publicada.
const hot = self.claude?.hot;
hot?.snapshot?.(() => ({ q: document.querySelector('[name=q]:checked').value, a: assunto.value }));
const voltar = d => { if (d?.q) escolher(d.q); if (d?.a) assunto.value = d.a; };
hot?.ready ? hot.ready(voltar) : voltar(hot?.data);
}
