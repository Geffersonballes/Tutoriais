| Etapa | Dono da etapa | Entrada → saída | Pronto quando | Data | Decisão | Motivo / custo |
|---|---|---|---|---|---|---|
| Pauta | roteirista-magnetico | série Muse → roteiro.md | números com 2 fontes | 07/12 | feita | dono: "mais dois vídeos sobre o Muse pra amanhã" |
| Roteiro (dono) | dono aprova | pauta → roteiro.md | dono escreveu "aprovado" | | | |
| Voz de teste e legendas | nuvem | roteiro → narracao.mp3 (edge-tts), legendas.json | palavras batem com o texto | | | |
| Storyboard (dono) | dono aprova | compor.py storyboard | dono aprovou | | | |
| Cena 3D e 2D | nuvem | roteiro → cena.py, tex/, compor.py | quadros de teste conferidos | | | |
| Prévia (dono) | dono aprova | cena → previa.mp4 (540x960, nuvem) | dono aprovou | | | |
| Voz final ElevenLabs | nuvem, com "ok" do dono | texto aprovado → narracao.mp3 | 1 geração, legendas realinhadas | | | |
| Render final (PC) | worker do PC | pedido em render_fila/ → final.mp4, capa.jpg, url | QC ok | | | |
| Entrega | nuvem | final → Picsart + .txt da semana no OneDrive | links no .txt | | | |
| Postagem (dono) | dono | .txt → Reel postado | dono confirmou | | | |
| Métricas | gestor-de-processos | Windsor → indicadores | 48 h e 7 dias depois | | | |

Negócio: não se aplica (vídeo de notícia e tutorial).
