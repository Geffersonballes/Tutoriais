# Modelo de status.md (P3, aprovado pelo dono em 29/11)

Copie para a pasta de cada entrega (`empreendedorismo/producao/<data>_<tema>/status.md` ou
`automacao-ia/producao/<nn>-<tema>/status.md`). Uma linha por etapa; preencha **data, decisão e motivo** sempre.
Os nomes das etapas com "(dono)" são lidos pela trava `ferramentas/conferir_portoes.py` (P2): não mude o começo.

| Etapa | Dono da etapa | Entrada → saída | Pronto quando | Data | Decisão | Motivo / custo |
|---|---|---|---|---|---|---|
| Pauta | pauteiro-empreendedorismo | tema → pautas/*.md | números com 2 fontes | | | |
| Roteiro (dono) | dono aprova | pauta → roteiro.md | dono escreveu "aprovado" | | aprovado / volta | |
| Voz de teste e legendas | nuvem | roteiro → narracao.mp3 (edge-tts), legendas.json | palavras batem com o texto | | | grátis |
| Cena 3D e 2D | nuvem | roteiro → cena.py, tex/, compor.py | quadros de teste conferidos | | | |
| Prévia (dono) | dono aprova | cena → previa.mp4 (540x960, nuvem) | dono aprovou | | aprovado / volta | h de render na nuvem |
| Voz final ElevenLabs | nuvem, com "ok" do dono | texto aprovado → narracao.mp3 | 1 geração, legendas realinhadas | | | créditos gastos |
| Render final (PC) | worker do PC | pedido em render_fila/ → final.mp4, capa.jpg, url | QC ok | | | min de render |
| Entrega | nuvem | final → Picsart + .txt da semana no OneDrive | links no .txt | | | |
| Postagem (dono) | dono | .txt → Reel postado | dono confirmou | | | |
| Métricas | gestor-de-processos | Windsor → indicadores | 48 h e 7 dias depois | | | |

Tempo parado esperando o dono = diferença entre a data da etapa anterior e a data da linha "(dono)".
