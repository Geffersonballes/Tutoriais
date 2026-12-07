# Status — 2026-11-30_rdr2-recorde-steam (games C, post 30/11 13:00 Cuiabá = 17:00 UTC; MANTÉM TikTok)
- [x] Pauta: radar 29/11 noite (`serie-games/radar/2026-11-29_tendencias.md`), item 1, nota 8,0 — Red Dead Redemption 2 bate recorde de 105 mil simultâneos na Steam (29/11). Radar feito pelo próprio subagente (sem a ferramenta Agent nesta sessão, o `cacador-de-tendencias` não pôde ser disparado)
- [x] Checagem (checagem.md): RDR2.org + Gaming Route (PC Gamer/SteamDB) + gta6.house (IGN/PC Gamer); 89 mi: RDR2.org + Esquire India/GamingBolt. **APROVADO**
- [x] Roteiro 8 blocos, 189 palavras; CTA ZEREI / NA FILA + like automático (curtir.mp3 = produto/vozes/curtir_gefferson.mp3)
- [x] Voz do dono (ElevenLabs eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, 1 geração, ~1.145 créditos, flow rexs6vzBZju2RfKGjPku) → narracao.mp3 (62,6 s; vídeo ≈ 67 s com o like)
- [x] palavras.py (174/190; números em algarismo no Whisper) + alinhar.py → legendas.json (conferido por bloco)
- [x] Cena tiktok-geopolitica/motor/cena_rdr2_recorde.py (estilo C, Pixel, visual nível 2, 6 zonas, objetos genéricos; FRAMES 2009); tudo dentro da janela 630–1590 da tela dividida
- [x] Backlog aplicado: objetos da zona já no corte (item matchmaking 26/11), nada nasce na capa, texto 3D x ≤ alvo+1,2 (mocap 28/11)
- [x] Formato TELA DIVIDIDA: fundo_jogo.json ("versao" 4, "layout" "dividida") com 23 cortes de material OFICIAL da página Steam do jogo (appid 1174180: 4 prints da Rockstar + Launch Trailer e 60 FPS Trailer, só imagem). Sem armas/tiros, sem tela de título/logo/ESRB, faixas de cinema cortadas. Crédito "Imagens: Rockstar Games (Steam)". fundo_v1_topo.mp4 montado na nuvem e no Picsart (url_fundo). Nada do YouTube
- [x] Prévia na nuvem (cópia no scratchpad, PCT=50 AMOSTRAS=2 PASSO=3, 670 quadros, ~28 min) → folha_contato.jpg (12 quadros 6x2: metade de cima com objeto/personagem inteiro, Pixel inteiro embaixo, legenda legível acima da emenda, like no fim) e previa.mp4 (67,0 s, -14,1 LUFS; fora do git). Fundo v2 (fundo_v2_topo.mp4): troquei o close de rosto assustado do trailer (40,8–42,4 s) pelas ruínas na mata + torre de petróleo
- Defeitos menores (backlog): texto 3D "DIA NORMAL 40–60 MIL" pequeno demais na faixa (a pílula diz o mesmo); manchas escuras desfocadas (sombra) ao lado do PC (gancho) e atrás do gráfico (bloco 4)
- [ ] Dono aprova a prévia (formato novo → aprovação obrigatória antes de agendar)
- [ ] Render final SÓ no PC: render_fila/pendente/2026-11-30_rdr2-recorde-steam.json
- [ ] QC do final.mp4 (folha de contato, LUFS, like no fim) quando o PC devolver a url; agendar 30/11 13:00 (TikTok + YouTube + FB + IG, marca 8356514) só depois do ok do dono

## Conferência do gestor de processos (07/12)
- Agendado no Metricool 8356514: post 447087549, post em 30/11 (fonte: `serie-games/historico.md`). Os itens `[ ]` acima ficaram abertos depois do agendamento.
- Hora do QC e do agendamento: sem registro. Saldo do ElevenLabs: sem registro (proposta G11/G12 em `docs/processos.md`).
