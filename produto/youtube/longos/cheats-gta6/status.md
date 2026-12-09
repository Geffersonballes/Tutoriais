# Status — longo 3D original "Como os Cheats do GTA 6 Quebram o Jogo por Dentro (em 3D)" — dom 13/12/2026 19:00 (Cuiabá)

Pedido e aprovação do dono na conversa de games (08/12, "Execute o pacote… inicie a produção do longo de domingo"), incluindo o gasto de voz.
Prova da pauta: aprofunda o Short 3D vencedor "Como funcionam os cheats do GTA 6?" (05/12, ~1,5 mil views).
Título/capa: A e B do dono (titulos.txt); capa feita por outro agente em `capa/`.

## Etapas
- [x] Checagem (`checagem.md`): 11 trocas mínimas no texto do dono (GTA 6 sem invencibilidade/super pulo/gravidade → "como no GTA 5"; save no GTA 6 fica bloqueado com cheat; 5 min de invencibilidade = GTA 5; "dez vezes" sem fonte saiu; "explosão nos socos" → "carro escorregadio" por conformidade; motivos da peça 4 = análise, não declaração da Rockstar). Portão APROVADO. Texto final em `roteiro_final.md` (6 blocos).
- [x] Voz do dono (ElevenLabs eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, generations_count 1, 1 geração por bloco, nenhuma repetida; flow 50fZcGiBkdlE76fdlBta): 621 + 1.070 + 972 + 887 + 1.114 + 611 = **5.275 créditos**. Saldo depois: **12.455 créditos** (08/12 ~17:30 UTC; renova 25/12). Originais em `voz/b0..b5.mp3` — NÃO regerar.
- [x] narracao.mp3 = 6 blocos + respiros de 1,6 s → **4 min 56 s de fala** (296,3 s). palavras.py (841/835) + alinhar.py + `ajustar_legendas.py` (início exato de cada bloco) → legendas.json e blocos.json.
- [x] Cena 3D `cena.py` (estilo C, Pixel, visual nível 2, cartoon.py intocado, 1920x1080, 6 zonas, ~55 tomadas com corte a cada 4–8 s). Vídeo total **5 min 11 s** (311,5 s; últimos 20 s = pôr do sol limpo para a tela final) = **9.345 quadros**.
- [x] Compor 16:9 `compor.py`: legenda palavra a palavra embaixo, título de cada peça, 8 cartões (cartoes.py numa faixa à direita), chips de fonte/"explicação simplificada", selo IA, trilha "curioso" + efeitos + voz tratada (-14 LUFS conferido), sem like vertical; CRF 22 com teto de 6 Mbps (final.mp4 < ~240 MB).
- [x] Prévia na nuvem (V27): 35 stills PCT 33 + teste do compor (previa.mp4 de 12 s em 960x540, áudio completo); `folha_contato.jpg` 6x2 com o compor aplicado. Correções feitas: medidor de RAM saiu da frente do painel, plano do interruptor, pôr do sol aparecendo (prédios baixos no fecho), cartão "60 t" sem cortar.
- [x] Pedido no PC: `render_fila/pendente/longo-cheats-gta6.json` (tipo parte1, 9.345 quadros, criado 2026-12-08T17:13:39Z). Estimativa ~2 h de Blender (0,74 s/quadro medido nos Shorts) + ~40 min de compor.
- [x] descricao.txt (capítulos pelos tempos reais), titulos.txt, comentario_fixado.txt. `conferir_youtube.py --titulo` A e B: OK (57 caracteres).
- [ ] Vigia: `python3 ferramentas/vigiar_render.py longo-cheats-gta6 --post 2026-12-13T19:00`
- [x] QC do final.mp4 (`conferir_youtube.py --titulo … --video final.mp4`) e agendamento no Metricool — NÃO feito aqui (outra etapa).

## Riscos / avisos ao dono
- **Duração:** o texto do dono, na voz dele, dá ~5 min de fala (não 8,5); o vídeo fica com 5 min 11 s. Para passar de 8 min (anúncio no meio) seria preciso ~400 palavras a mais (novo texto do dono + ~4,5 mil créditos).
- **Saldo ElevenLabs baixo:** 12.455 créditos até 25/12; o lote de sábado 12/12 pede ~43 mil (passo 0 do lote vai acusar).
- **Disco no PC:** quadros PNG 1920x1080 (~1,5–2,5 MB cada) ≈ 15–20 GB em frames/.

## Render no PC e QC (09/12)
- PRONTO no PC BALLESTECH (com 1 alerta de batimento às 00:40 UTC; voltou sozinho). url: https://gcdn.picsart.com/picsart-mcp/8d584c56-9a97-4a1e-a409-6907733ab6c9.mp4
- QC: 1920x1080 30 fps, 5:11 (311,4 s), -14,2 LUFS, pico -1,4 dBFS, 114 MB; conferir_youtube.py OK (título A, 57 caracteres); folha_final.jpg; cartão 60 t confere com a fala.
- Falta: decisão do dono sobre a duração (5 min x ampliar) antes de agendar dom 13/12 19:00.

## Agendamento (fechar_status.py)
- post 460238015 | data do post 2026-12-13T19:00 (Cuiabá) | agendado em 2026-12-09 02:48 UTC | marca 8356514 | redes: youtube | flags de IA: isAiGeneratedContent
