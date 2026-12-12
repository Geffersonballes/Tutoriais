| Etapa | Dono da etapa | Entrada → saída | Pronto quando | Data | Decisão | Motivo / custo |
|---|---|---|---|---|---|---|
| Pauta | Claude | notícias → roteiro.md | fonte oficial + 2 veículos | 12/12 | feita | rotina diária (regra 36), Fortune + Stocktwits |
| Roteiro | Claude | pauta → roteiro.md | gancho ≥ 8 | 12/12 | autonomia | autorização permanente do dono (07/12) |
| Voz final ElevenLabs | nuvem | texto → narracao.mp3 | 1 geração | 12/12 | feita | 292 (v1) + 381 (v2, pedido do dono: explicar o aparelho no início) créditos |
| Vídeo BALLES | nuvem | cena.py → final.mp4, capa.jpg | QC ok | 12/12 | feita | 47,9 s (v2) |
| Entrega | nuvem | entregas/2026-12-12 | na conversa | 12/12 | feita | |
| Postagem (dono) | dono | Reel postado | dono confirmou | | | |
| Métricas | gestor-de-processos | prints do dono → APRENDIZADO | 48 h e 7 dias | | | |

Negócio: não se aplica (notícia, regra 34).

## v3 (12/12, pedido do dono, 0 crédito — mesma voz)
- Desenho ilustrativo do aparelho (feito em código: `arte/desenho_aparelho.py` → `arte/aparelho.png`), marcado "desenho ilustrativo", no início (O que é) e em "Como deve ser" (boatos).
- Na tela, o nome de quem é a "dona do ChatGPT": OpenAI (empresa), chefe Sam Altman.
- Motor: novo tipo de cartão `imagem` em `motor/compor_balles.py` (desenho que flutua + ondas de voz + etiquetas que entram com a fala).
