# Carrosséis do Instagram

Cada pasta numerada traz as artes em PNG (1080 × 1350) na ordem de publicação e a `legenda.md`, com status, legenda e texto alternativo.

Para editar, altere `fonte/carrossel_NN.py` e gere de novo, a partir da raiz do repositório:

```bash
python3 conteudo/instagram/fonte/carrossel_02.py && node conteudo/instagram/fonte/exportar.js 02-digital-pode-ser-perto
```

`fonte/sistema.py` guarda os componentes e estilos comuns. As diretrizes de conteúdo estão em `docs/voz-e-mensagens.md`.
