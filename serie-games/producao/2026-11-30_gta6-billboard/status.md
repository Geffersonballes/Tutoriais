# Status — 2026-11-30_gta6-billboard (games A, notícia, post 30/11 15:30 Cuiabá = 19:30 UTC; SEM TikTok, teste V24)
- [x] Pauta: pedido direto do dono = item 1 do radar `serie-games/radar/2026-11-30_noticias.md` (nota 9,0). `pauta_repetida.py`: aviso fraco com 24/11 "Como 3 milhões assistiram GTA 6" (audiência do trailer, palavras gta6/trilha) — tema diferente, segue
- [x] Checagem (checagem.md; papel do verificador-de-fatos feito na sessão, sem ferramenta Agent): Billboard + GameRant + Inven Global + Wccftech. Corrigido o radar: o 26º era de BTS World (2019), não Halo 4/Clair Obscur. Proporção oficial stream→álbum NÃO citada (mudou em 2026, sem fonte atual): "mais de mil plays" é cálculo 80,79 mi ÷ 78 mil. **APROVADO**. `ferramentas/conferir_fontes.py`: ok
- [x] Conformidade: sem áudio do álbum, sem nome de música/artista, cena 3D só com objetos genéricos (discos sem arte), imagens oficiais só na metade de cima com crédito "Imagens: Rockstar Games"; evitadas a arte de close de rosto e a de armas
- [x] Roteiro 8 blocos, 192 palavras (roteiro.md, tabela "## Números e fontes"); CTA JÁ OUVI / NA FILA + like automático (curtir.mp3 = produto/vozes/curtir_gefferson.mp3)
- [x] Voz do dono (ElevenLabs eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, 1 geração, 1.231 créditos, flow 3lmg7SR8YZY1jmZvw7pA) → narracao.mp3 (71,2 s; vídeo ≈ 75,4 s com o like)
- [x] palavras.py (182/194; números juntos no Whisper) + alinhar.py → legendas.json (8 blocos conferidos)
- [x] Cena tiktok-geopolitica/motor/cena_gta6_billboard.py (estilo C, Pixel, visual nível 2, 6 zonas, FRAMES 2263; cartoon.py intocado); tudo na janela 630–1590 da tela dividida
- [x] Backlog aplicado: objetos de cada zona já no corte, nada nasce na capa, texto 3D x ≤ alvo+1,2 e z ≤ 4,15; rótulos de painel abaixo do título 3D (corrigido nos stills)
- [x] TELA DIVIDIDA: fundo_jogo.json ("versao" 4, "layout" "dividida", 19 cortes "caber") só com material OFICIAL de rockstargames.com/VI/music (capa do álbum, vinis, CD duplo, fundos mobile das rádios/seções). fundo_v1_topo.mp4 no Picsart (url_fundo). Nada do YouTube
- [x] Prévia na nuvem (cópia no scratchpad, PCT=50 AMOSTRAS=2 PASSO=3, 755 quadros, ~40 min) → previa.mp4 (75,6 s, -14,3 LUFS; fora do git) e folha_contato.jpg (12 quadros 6x2: objeto oficial inteiro em cima, Pixel embaixo, legenda acima da emenda, like no fim). Corrigido no compor: rótulo "COMO A BILLBOARD CONTA" estourava a largura → "COMO ELA CONTA"
- Defeitos menores (backlog): "Nº 1" em texto 3D parece "Nº I" na fonte padrão do Blender em baixa resolução; rótulos 3D pequenos ("80 MI PLAYS", valores das barras) ficam miúdos em 540x960
- [ ] Dono aprova a prévia (formato novo → aprovação obrigatória antes de agendar)
- [ ] Render final SÓ no PC: render_fila/pendente/2026-11-30_gta6-billboard.json (vigia: `python3 ferramentas/vigiar_render.py 2026-11-30_gta6-billboard --post 2026-11-30T15:30`)
- [ ] QC do final.mp4 quando o PC devolver a url; agendar 30/11 15:30 (YouTube + FB + IG, marca 8356514, SEM TikTok) + Kwai só depois do ok do dono — NÃO agendado nesta sessão (pedido do dono)

## Conferência do gestor de processos (07/12)
- Agendado no Metricool 8356514: post 450284597, post em 01/12 (fonte: `serie-games/historico.md`). Os itens `[ ]` acima ficaram abertos depois do agendamento.
- Hora do QC e do agendamento: sem registro. Saldo do ElevenLabs: sem registro (proposta G11/G12 em `docs/processos.md`).
