# Status — Corte de cabelo de R$ 40 (Negócio Peça por Peça)
| Etapa | Dono da etapa | Entrada → saída | Pronto quando | Data | Decisão | Motivo / custo |
|---|---|---|---|---|---|---|
| Pauta | pauteiro-empreendedorismo | tema → pautas/*.md | números com 2 fontes | 29/11 | aprovada | dono: "aprovo o corte de cabelo" (pauta de 27/11) |
| Roteiro (dono) | dono aprova | pauta → roteiro.md | dono escreveu "aprovado" | 29/11 | aprovado | dono: "Tá aprovado." (1ª rodada) |
| Voz de teste e legendas | nuvem | roteiro → narracao.mp3 (edge-tts), legendas.json | palavras batem com o texto | 29/11 | feita | edge-tts +15%, 74,3 s, grátis |
| Cena 3D e 2D | nuvem | roteiro → cena.py, tex/, compor.py | quadros de teste conferidos | 29/11 | feita | 6 zonas 3D + 3 fotos reais (fotos/CREDITOS.md); 2 rodadas de ajuste nos testes |
| Prévia (dono) | dono aprova | cena → previa.mp4 (540x960, nuvem) | dono aprovou | 29/11 | pendente | prévia enviada; ~1 h 50 de render na nuvem (2 processos, 8 amostras) |
| Voz final ElevenLabs | nuvem, com "ok" do dono | texto aprovado → narracao.mp3 | 1 geração, legendas realinhadas | | | créditos gastos |
| Render final (PC) | worker do PC | pedido em render_fila/ → final.mp4, capa.jpg, url | QC ok | | | min de render |
| Entrega | nuvem | final → Picsart + .txt da semana no OneDrive | links no .txt | | | |
| Postagem (dono) | dono | .txt → Reel postado | dono confirmou | | | |
| Métricas | gestor-de-processos | Windsor → indicadores | 48 h e 7 dias depois | | | |

Tempo parado esperando o dono = diferença entre a data da etapa anterior e a data da linha "(dono)".
