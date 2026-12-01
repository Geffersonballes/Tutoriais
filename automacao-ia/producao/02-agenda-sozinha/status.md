| Etapa | Dono da etapa | Entrada → saída | Pronto quando | Data | Decisão | Motivo / custo |
|---|---|---|---|---|---|---|
| Pauta | nuvem | modelo "Passo a passo de tela" → roteiro.md | números com 2 fontes | 30/11 | feita | dono: "pode dar sequência" |
| Roteiro (dono) | dono aprova | pauta → roteiro.md | dono escreveu "aprovado" | 30/11 | aprovado | dono: "Esse do salão pode fazer também, tá aprovado." |
| Voz de teste e legendas | nuvem | roteiro → narracao.mp3 (edge-tts), legendas.json | palavras batem com o texto | 30/11 | feita | edge-tts Antonio +15%, 62,3 s, 173/172 palavras, grátis |
| Cena 3D e 2D | nuvem | roteiro → cena.py, tex/, compor.py | quadros de teste conferidos | 30/11 | feita | 2D, motor automacao-ia/motor/passo.py |
| Prévia (dono) | dono aprova | cena → previa.mp4 (540x960, nuvem) | dono aprovou | 30/11 | aprovado | dono: "Breve [prévia] aprovada." · 98 s de composição na nuvem |
| Voz final ElevenLabs | nuvem, com "ok" do dono | texto aprovado → narracao.mp3 | 1 geração, legendas realinhadas | 01/12 | feita | dono: "Pode gerar a voz final" · 1.050 créditos (saldo antes 72.278) · 64,2 s · flow n9sToRI81RJhXQglfVYA · legendas realinhadas · teste em narracao_teste.mp3 |
| Render final (PC) | worker do PC | pedido em render_fila/ → final.mp4, capa.jpg, url | QC ok | 01/12 | feita (2D na nuvem, liberado pelo dono 30/11) | compor.py ~2 min · 65,5 s · QC ok (folha de quadros, áudio -18 dB) |
| Entrega | nuvem | final → Picsart + .txt da semana no OneDrive | links no .txt | 01/12 | feita | Picsart (vídeo e capa) + Semana_2026-11-30.txt + PDF no OneDrive |
| Postagem (dono) | dono | .txt → Reel postado | dono confirmou | 01/12 | postado | dono: "Postado" |
| Métricas | gestor-de-processos | Windsor → indicadores | 48 h e 7 dias depois | | | |

Negócio: `automacao-ia/negocios/agenda-salao/` (regra 24).
