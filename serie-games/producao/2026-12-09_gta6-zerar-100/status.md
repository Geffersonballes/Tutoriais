# Status — 2026-12-09_gta6-zerar-100 (lote semanal 06/12, VÍDEO 8; post quarta 09/12 15:30 Cuiabá = 09/12 19:30 UTC; COM TikTok)

Prova da pauta (V36): grade do lote `serie-games/lote/2026-12-06.md` (nº 8, aprovada pelo dono: "Pode produzir os 19, com TikTok em todos"); tema perene de busca ("quanto tempo para zerar", pico depois do lançamento em 19/11). Ângulo diferente do "zerar sem infringir lei" (07/12): aqui é tempo, lista do 100% e comparação.

## Título e capa (V34, ANTES do roteiro) — 3 opções
1. **Quanto tempo leva para zerar o GTA 6 100%?** — capa: GTA 6 EM 100% / QUANTAS HORAS? (1º quadro: Pixel acenando, relógio girando e barra "100%" começando a encher)
2. **O 100% do GTA 6 não é 100%** — capa: O 100% / NÃO É TUDO (1º quadro: barra de 100% com o cartão "100 DE 255")
3. **GTA 6, GTA 5 ou RDR2: qual leva mais tempo?** — capa: QUAL É O / MAIS LONGO? (1º quadro: três colunas de relógios de alturas diferentes)
- **Escolhida: opção 1**, porque é a frase buscada da grade e o vídeo responde em 4 peças (história, lista, truque, relógio). A 2 vira a peça 3 (o truque) e a 3 a peça 4 (comparação); as 3 ficam para o "Testar e comparar" do Studio.
- YouTube: "Quanto tempo leva para zerar o GTA 6 100%? #shorts" (50 caracteres).

## Etapas
- [x] Pauta: grade do lote (nº 8). `pauta_repetida.py "Quanto tempo leva para zerar o GTA 6 100%?"`: AVISO (bate "gta6, zerar" com 2026-12-07_gta6-zerar-sem-crime e "gta6, tempo" com 24/11 audiência). Conferido: ângulo diferente (tempo, lista do 100%, comparação); nada do desafio sem crime. Segue
- [x] Checagem (checagem.md): Engadget, TechRadar (NYT), Dexerto e GTA BOOM (HLTB), games.gg, FinalBoss, Sportskeeda, Game Informer, Of Zen and Computing, Player.One; cada afirmação em 2+ fontes; Rob Nelson dito "segundo"; ~200 h dito "estimativa". O site do HowLongToBeat não abre daqui (números do HLTB via imprensa). **APROVADO**. `conferir_fontes.py`: ok
- [x] Conformidade: sem arma, tiro, sangue, droga ou crime; itens do 100% ligados a crime/droga/arma ficaram fora; cena só com objetos genéricos (relógio, barras, quadro, cartões, lupa, bichinhos de desenho, rampa, carrinho, troféu)
- [x] Roteiro 6 blocos, 193 palavras; gancho 11 palavras ("Quanto tempo leva para zerar o GTA seis cem por cento?"); `conferir_gancho.py --serie games`: ok (1ª versão com 214 palavras foi enxugada)
- [x] Crítico de retenção (V33, nota 0–10): gancho 9 (frase buscada + "se pensou 80 horas, errou"), open loop 8 ("a última engana todo mundo"), especificidade 9 (80/32/50 h, 35 itens, 100 de 255, 300 de 397, +80/+170/~200 h), ritmo 8, re-hooks 8 (peças 1–4 a cada ~11 s), payoff 8 ("pode passar do dobro"), CTA 8 → média 8,3; segue
- [x] Voz do dono (ElevenLabs eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, 1 geração, ~1.233 créditos, flow 0qvWhf4cxC56dndu2lns) → narracao.mp3 (70,1 s; vídeo ≈ 74,2 s com o like) — NÃO regerar
- [x] palavras.py (177/194; o Whisper escreve números em algarismos: "600%" no gancho = "seis cem por cento", "voo" = "vou") → palavras.json com os números por extenso + alinhar.py → legendas.json (6 blocos, 0 não casadas). Conferir no QC do final o "GTA seis cem por cento" do gancho e o "vou" do fim
- [x] Cena tiktok-geopolitica/motor/cena_gta6_zerar_100.py (estilo C, Pixel, visual nível 2, 5 zonas; base cena_gta6_keys_reais.py; cartoon.py intocado); tudo na janela 630–1590 da tela dividida. Abertura sem tela parada (Pixel acena, relógio gira, barra enche e "?" em 0,15 s)
- [x] TELA DIVIDIDA: fundo_jogo.json (versao 4, layout dividida, 15 cortes "caber", 14 prints) só com prints OFICIAIS do pacote GTAVI_Screenshots.zip (rockstargames.com/VI/media), sem arma/droga/sensual (recusados listados no `_sobre`); `broll/jogo/fundo_zerar100_v1.mp4` no Picsart (url_fundo). Linha de fontes em `posicoes.fontes` 0.94 (rodapé, dentro do quadro) para não cruzar relógio, colunas e quadro
- [x] grafismos.json: capa GTA 6 EM 100% / QUANTAS HORAS?, 4 rótulos, 13 pílulas, 3 linhas de fontes medidas (582 a 893 px, dentro dos 1080), CTA VOU / NUNCA, trilha "curioso"
- [x] Stills na nuvem (preview PCT=50, 12 tempos) → folha_contato.jpg 6x2 (em cima = fundo oficial no mesmo tempo + crédito; embaixo = recorte da cena + linha de fontes)
- [x] Render final SÓ no PC: render_fila/pendente/2026-12-09_gta6-zerar-100.json (vigia: `python3 ferramentas/vigiar_render.py 2026-12-09_gta6-zerar-100 --post 2026-12-09T15:30`)
- [ ] QC do final.mp4 + `conferir_youtube.py`; agendar 09/12 15:30 (TikTok + YouTube + FB + IG, marca 8356514) + Kwai — NÃO agendado nesta sessão
- Defeitos menores (backlog): stills em 270x480 deixam rótulos das colunas pequenos (GTA 5/RDR2/valores; no 1080 do PC devem ler bem); bichinhos da peça 3 pequenos; folha montada à mão (legenda/pílulas do compor não aparecem); a linha de fontes no rodapé passa sobre as pernas do Pixel

## Conferência do gestor de processos (07/12)
- Agendado no Metricool 8356514: post 457009038, post em 09/12 (fonte: `serie-games/historico.md`). Os itens `[ ]` acima ficaram abertos depois do agendamento.
- Hora do QC e do agendamento: sem registro. Saldo do ElevenLabs: sem registro (proposta G11/G12 em `docs/processos.md`).
