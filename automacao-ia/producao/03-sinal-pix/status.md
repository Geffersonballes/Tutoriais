| Etapa | Dono da etapa | Entrada → saída | Pronto quando | Data | Decisão | Motivo / custo |
|---|---|---|---|---|---|---|
| Pauta | roteirista-magnetico | negocios/agenda-salao/pautas.md nº 4 → roteiro.md | números com 2 fontes | 02/12 | feita | dono: "volta a rotina normalmente" |
| Roteiro (dono) | dono aprova | pauta → roteiro.md | dono escreveu "aprovado" | 02/12 | aprovado | dono: "sim" (com o corte a R$ 50) |
| Voz de teste e legendas | nuvem | roteiro → narracao.mp3 (edge-tts), legendas.json | palavras batem com o texto | 04/12 | feita | edge-tts Antonio +15%, 64,2 s, grátis |
| Storyboard (dono) | dono aprova | compor.py storyboard → storyboard.jpg (9 quadros) | dono aprovou | 04/12 | pendente (enviado) | regra 27 |
| Cena 3D e 2D | nuvem | roteiro → cena.py, tex/, compor.py | quadros de teste conferidos | | | |
| Prévia (dono) | dono aprova | cena → previa.mp4 (540x960, nuvem) | dono aprovou | | | |
| Voz final ElevenLabs | nuvem, com "ok" do dono | texto aprovado → narracao.mp3 | 1 geração, legendas realinhadas | | | |
| Render final (PC) | worker do PC | pedido em render_fila/ → final.mp4, capa.jpg, url | QC ok | | | |
| Entrega | nuvem | final → Picsart + .txt da semana no OneDrive | links no .txt | | | |
| Postagem (dono) | dono | .txt → Reel postado | dono confirmou | | | |
| Métricas | gestor-de-processos | Windsor → indicadores | 48 h e 7 dias depois | | | |

Negócio: `automacao-ia/negocios/agenda-salao/` (regra 24).
