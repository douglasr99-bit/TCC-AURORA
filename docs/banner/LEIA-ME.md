# Figuras das etapas da metodologia (banner)

| Arquivo | Uso | Tamanho em 300 dpi |
|---|---|---|
| `metodologia-horizontal.pdf` / `.png` | Faixa com as 6 etapas lado a lado (banner deitado ou faixa no rodapé) | 80 × 18,7 cm |
| `metodologia-grade.pdf` / `.png` | Grade 3 × 2 (banner em pé) | 60 × 58 cm |
| `etapas/etapa-1` a `etapa-6` (`.pdf` / `.png`) | Um cartão por etapa, para distribuir pelo banner | 15 × 21 cm cada |

- **Para a gráfica, prefira o PDF.** É vetorial, pode ser ampliado sem perder qualidade e tem o texto convertido em curvas, então não depende das fontes instaladas na gráfica.
- O PNG tem fundo branco e 300 dpi no tamanho indicado. Reduzir não perde qualidade; ampliar muito além desse tamanho pode perder.
- Cores: preto (`#111111`) com cinza-claro nos cartões. Fonte: Noto Sans.
- Para alterar textos ou cores, edite `fonte/gerar_banner.py` e gere de novo:

```bash
python3 docs/banner/fonte/gerar_banner.py docs/banner/fonte
```

Depois exporte os SVGs de `fonte/` com o Inkscape. Os textos resumem a seção 8 (Metodologia) do TCC.
