# Status — Automação 01: WhatsApp às 22h (modelo docs/modelo_status.md)

| Etapa | Dono da etapa | Entrada → saída | Pronto quando | Data | Decisão | Motivo / custo |
|---|---|---|---|---|---|---|
| Pauta | nuvem | tema → roteiro.md | 2 fontes por número | 28/11 | pronta | CX Trends 2026, Opinion Box, MLabs |
| Teste de qualidade | dono | demo simples x realista | dono aprovou | 28/11 | aprovado | "esta bom de teste"; 1ª comparação sem diferença visível |
| Roteiro (dono) | dono aprova | pauta → roteiro.md | "aprovado" | 28/11 | aprovado | 1ª rodada |
| Voz de teste e legendas | nuvem | roteiro → narracao.mp3, legendas.json | palavras batem | 28/11 | feita | edge-tts, 50,3 s, grátis |
| Cena 3D e 2D | nuvem | cena.py, tex/, compor.py | quadros conferidos | 28/11 | feita | |
| Prévia (dono) | dono aprova | previa.mp4 (540x960) | dono aprovou | 29/11 | aprovado | dono: "Pode gerar a voz." (29/11), depois de ver a prévia; ~3 h de render na nuvem |
| Correções da prévia | nuvem | cena.py | quadros de teste ok | 29/11 | feitas | encaixes na bancada, notebook fora do título, vidro sem refração |
| Voz final ElevenLabs | nuvem, com "ok" do dono | narracao.mp3 | 1 geração | 29/11 | feita | 874 créditos (saldo antes: ~79 mil); 49,9 s; legendas realinhadas; voz de teste guardada em narracao_teste.mp3 |
| Render final (PC) | worker do PC | pedido em render_fila/ | QC ok | | | python3 ferramentas/pedir_render_pc.py automacao-ia/producao/01-whatsapp-22h |
| Entrega | nuvem | Picsart + .txt | links no .txt | | | |
| Postagem (dono) | dono | Reel | dono confirmou | 07/12 | postado | dono confirmou na conversa (07/12) |

Negócio: `automacao-ia/negocios/atendimento-ia-whatsapp/` (regra 24).

01/12 20:21Z: o dono escolheu renderizar no PC (formatado e reinstalado) na qualidade do PC. A nuvem parou em 1363/1534 (qualidade padrão; quadros guardados em frames/ como plano B). Pedido: render_fila/pendente/2026-12-01_01-whatsapp-22h.json.

02/12 01:10Z: PC (BALLESTECH) montou o final na qualidade do PC (51,1 s, 1534 quadros). QC ok (folha de quadros, áudio -18 dB médio). Entrega no Semana_2026-11-30.txt (vídeo e capa no Picsart). Aguardando postagem do dono.
