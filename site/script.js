{
const $ = id => document.getElementById(id);
const calmo = matchMedia('(prefers-reduced-motion: reduce)').matches;
const brl = v => 'R$ ' + Math.round(v).toLocaleString('pt-BR');

// Abertura: os mesmos 58 pontos saem da bagunça e formam três colunas.
const grupos = [[24, 'Já entrou', 'R$ 24 mil'], [16, 'Falta receber', 'R$ 16 mil'], [18, 'Contas do mês', 'R$ 18 mil']];
const palco = $('palco'), clareza = $('clareza');
let semente = 7;
const acaso = () => (semente = semente * 16807 % 2147483647) / 2147483647;
const pontos = grupos.flatMap(([n], g) => Array.from({ length: n }, (_, i) => ({ g, i, x: acaso(), y: acaso(), e: .5 + acaso() * 1.1 })));
let geo = [];

function medir() {
  const L = palco.clientWidth, A = palco.clientHeight, estreito = L < 700;
  const larg = Math.min(L * .9, 1240), col = larg / 3, x0 = (L - larg) / 2, teto = 96;
  const base = A - (estreito ? 170 : 176), porLinha = estreito ? 4 : 6;
  const linhas = Math.ceil(24 / porLinha);
  const passo = Math.min((base - teto) / linhas, col * .86 / porLinha), r = passo * .4;
  geo = pontos.map(p => ({
    ...p, r,
    ax: 20 + p.x * (L - 40), ay: 96 + p.y * (A - 200),
    bx: x0 + p.g * col + r + (p.i % porLinha) * passo, by: base - r - Math.floor(p.i / porLinha) * passo
  }));
  const f = estreito ? 24 : Math.min(54, col * .16);
  const rotulos = grupos.map(([, a, b], g) => `<text x="${x0 + g * col}" y="${base + f + 12}" font-size="${f}" font-weight="300" letter-spacing="${-f * .045}">${b}</text><text x="${x0 + g * col}" y="${base + f + 38}" font-size="${estreito ? 14 : 16}">${a}</text>`).join('');
  const cor = (p, claro) => claro ? (p.g === 0 ? '#102F32' : p.g === 1 ? '#fff' : '#007359') : (p.g === 1 ? '#fff' : '#54E6AE');
  for (const [id, claro] of [['antes', 0], ['depois', 1]]) {
    $(id).setAttribute('viewBox', `0 0 ${L} ${A}`);
    $(id).innerHTML = geo.map(p => `<circle r="${r}" fill="${cor(p, claro)}"/>`).join('') + (claro ? rotulos : '');
  }
  mover();
}
function mover() {
  const t = clareza.value / 100, s = t * t * (3 - 2 * t);
  const a = $('antes').children, b = $('depois').children;
  geo.forEach((p, i) => {
    const e = p.e + (1 - p.e) * s;
    const m = `translate(${p.ax + (p.bx - p.ax) * s} ${p.ay + (p.by - p.ay) * s}) scale(${e})`;
    a[i].setAttribute('transform', m); b[i].setAttribute('transform', m);
  });
  $('claro').style.clipPath = `inset(0 ${100 - t * 100}% 0 0)`;
  clareza.style.color = t > .5 ? '#102F32' : '#fff';
  clareza.style.setProperty('--bola', t > .5 ? '#102F32' : '#fff');
}
let animando = false;
clareza.addEventListener('input', () => { animando = false; mover(); });
clareza.addEventListener('pointerdown', () => { animando = false; });
const roPalco = new ResizeObserver(medir);
medir(); roPalco.observe(palco);
if (!calmo) {
  animando = true; clareza.value = 0; mover();
  let ini;
  const quadro = agora => {
    if (!animando) return;
    ini ??= agora + 700;
    const k = Math.min(1, Math.max(0, (agora - ini) / 2600));
    clareza.value = 100 * (k < .5 ? 4 * k ** 3 : 1 - (2 - 2 * k) ** 3 / 2); mover();
    if (k < 1) requestAnimationFrame(quadro); else animando = false;
  };
  requestAnimationFrame(quadro);
}

// Simulador de venda parcelada
function simular() {
  const v = +$('venda').value, n = +$('parc').value, c = +$('contas').value, p = v / n, d = p - c;
  $('o-venda').textContent = brl(v); $('o-parc').textContent = n === 1 ? 'À vista' : n + ' vezes'; $('o-contas').textContent = brl(c);
  $('r-venda').textContent = brl(v); $('r-entra').textContent = brl(p);
  const topo = Math.max(p, c) * 1.12;
  $('linha').style.bottom = 100 * c / topo + '%';
  $('meses').innerHTML = Array.from({ length: n }, () => `<i style="height:${Math.max(1, 100 * p / topo)}%"></i>`).join('');
  $('fim').textContent = n === 1 ? '' : 'Mês ' + n;
  $('fala').textContent = Math.round(d) < 0
    ? `Para as contas deste mês, ainda faltam ${brl(-d)}.`
    : `As contas deste mês cabem, com folga de ${brl(d)}.`;
}
for (const id of ['venda', 'parc', 'contas']) $(id).addEventListener('input', simular);

// Conversa
document.querySelectorAll('[data-m]').forEach(a => a.addEventListener('click', () => { $('m-' + a.dataset.m).checked = true; }));
$('form').addEventListener('submit', async e => {
  e.preventDefault();
  const m = document.querySelector('[name=m]:checked').value, t = $('texto').value.trim();
  const msg = `Olá, Kontali! Meu momento: ${m.toLowerCase()}.${t ? ' ' + t : ''}`;
  try { await navigator.clipboard.writeText(msg); $('aviso').textContent = 'Mensagem copiada. Agora é só colar no direct.'; }
  catch { $('aviso').textContent = 'Não deu para copiar. Sua mensagem: ' + msg; }
});

// Na prévia do Claude, preserva o que foi preenchido quando uma nova versão é publicada.
const campos = ['venda', 'parc', 'contas', 'texto'];
const hot = self.claude?.hot;
hot?.snapshot?.(() => ({ v: campos.map(i => $(i).value), m: document.querySelector('[name=m]:checked').id }));
const voltar = d => { d?.v?.forEach((v, i) => { $(campos[i]).value = v; }); if (d?.m && $(d.m)) $(d.m).checked = true; simular(); };
simular();
hot?.ready ? hot.ready(voltar) : voltar(hot?.data);
}
