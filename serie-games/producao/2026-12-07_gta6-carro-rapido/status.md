# Status — 2026-12-07_gta6-carro-rapido (lote 06/12, grade nº 1; post segunda 07/12 10:00 Cuiabá = 07/12 14:00 UTC (V40: o fixo das 13:00 passou para as 10:00); COM TikTok)

Prova da pauta (V36): tema perene da grade do lote 06/12 (`serie-games/lote/2026-12-06.md`, nº 1), aprovado pelo dono ("Pode produzir os 19, com TikTok em todos"); "fastest car GTA 6" é das buscas mais cobertas por guias desde o lançamento (19/11): Red Bull, KeenGamer, games.gg, GTAScoop, OP.GG, Tab.

## Título e capa (V34, ANTES do roteiro) — 3 opções
1. **Qual é o carro mais rápido do GTA 6?** — capa: O CARRO MAIS / RÁPIDO DO GTA 6? (1º quadro: Pixel + superesportivo genérico na pista com velocímetro "?" e barra de nota)
2. **Nota 9,2: o carro mais rápido do GTA 6** — capa: NOTA 9,2 / NO GTA 6 (1º quadro: barra de nota quase cheia)
3. **O velocímetro do GTA 6 não diz qual carro é o mais rápido** — capa: SEM KM/H / NO GTA 6 (1º quadro: velocímetro com X)
- **Escolhida: opção 1**, porque é a frase buscada e o vídeo responde (Thrax do Andrew Node, nota 9,2) e explica o porquê (preparação); a 3 vira a virada do gancho ("o velocímetro não responde") e as 3 ficam para o "Testar e comparar" do Studio.
- YouTube: "Qual é o carro mais rápido do GTA 6? #shorts" (44 caracteres).

## Etapas
- [x] Pauta: grade do lote 06/12, nº 1 (aprovada pelo dono). `pauta_repetida.py`: OK (nada parecido em 14 dias nem na fila)
- [x] Checagem (checagem.md): Red Bull, KeenGamer, games.gg, GTAScoop, OP.GG, OfZen, The Tab; cada afirmação em 2+ fontes; só NOTAS do menu (o jogo não mostra km/h; mph estimados ficaram de fora). **APROVADO**. `conferir_fontes.py`: ok
- [x] Conformidade: sem arma, tiro, sangue, violência; "pichações" = coletáveis escaneados; carros genéricos sem marca na cena 3D; prints oficiais sem arma/sensual (recusados: Jason_Duval_01 por arma, Ambrosia_05 sensual, Vice_City_22 briga ao fundo)
- [x] Roteiro 8 blocos, 193 palavras; gancho 8 palavras ("Qual o carro mais rápido do GTA seis?") + falsa resposta ("O velocímetro não responde"); `conferir_gancho.py --serie games`: ok
- [x] Crítico de retenção (V33, 0–10): gancho 8, open loop 8 ("4 peças até o campeão"), especificidade 9 (8,7 / 8,9 / 9,2 / 70 mil / 10 pichações), ritmo 8, re-hooks 8 ("o rival", "Mas tem um segredo"), payoff 8 (preparação 8,7 → 9,2), CTA 8 → média 8,1; segue
- [x] Voz do dono (ElevenLabs eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, 1 geração, 1.309 créditos, flow iKs9uo9Re2qBvHDNy7KC) → narracao.mp3 (74,2 s; vídeo ≈ 78,4 s com o like) — NÃO regerar
- [x] palavras.py (189/193; corrigidas grafias do whisper: Pessa→Peça, tracks→Thrax, reboc→reboque) + alinhar.py → legendas.json (8 blocos)
- [x] Cena tiktok-geopolitica/motor/cena_gta6_carro_rapido.py (estilo C, Pixel, visual nível 2, 7 zonas; cartoon.py intocado); janela 630–1590 da tela dividida. Abertura sem tela parada (Pixel acena, faixas da pista correm, ponteiro gira e "?" surge em 0,15 s)
- [x] TELA DIVIDIDA: fundo_jogo.json (versao 4, layout dividida, 17 cortes "caber") só com prints OFICIAIS do GTAVI_Screenshots.zip (rockstargames.com/VI/media); broll/jogo/fundo_carro_v1.mp4 no Picsart (url_fundo). Nenhum print oficial mostra o Thrax (em cima: carros e ruas do jogo)
- [x] grafismos.json: capa O CARRO MAIS / RÁPIDO DO GTA 6?, 6 rótulos, 15 pílulas, 2 linhas de fontes (≈ 605 e 507 px no 1080, dentro do quadro), CTA THRAX / OUTRO, trilha "epico"
- [x] Stills na nuvem (preview PCT=50, 12 tempos) → folha_contato.jpg 6x2. Corrigido: carro do gancho atrás da barra de nota (agora ao lado) e checks cobrindo as marcas de spray
- [x] Render final SÓ no PC: render_fila/pendente/2026-12-07_gta6-carro-rapido.json (vigia: `python3 ferramentas/vigiar_render.py 2026-12-07_gta6-carro-rapido --post 2026-12-07T10:00`)
- [ ] QC do final.mp4 + `conferir_youtube.py`; agendar 07/12 10:00 (TikTok + YouTube + FB + IG, marca 8356514) + Kwai — NÃO agendado nesta sessão
- Defeitos menores (backlog): nomes THRAX/EMERUS/DE SÉRIE/PREPARADO embaixo das barras saem escuros e pequenos; "AUTÓDROMO" e "+ VELOCIDADE + ACELERAÇÃO" ainda em pop nos stills; folha montada à mão (legenda/pílulas do compor não aparecem); notas 8,7/8,9/9,2 são do menu (não velocidade medida) — dito na legenda do post

## Conferência do gestor de processos (07/12)
- Agendado no Metricool 8356514: post 456806777, post em 07/12 (fonte: `serie-games/historico.md`). Os itens `[ ]` acima ficaram abertos depois do agendamento.
- Hora do QC e do agendamento: sem registro. Saldo do ElevenLabs: sem registro (proposta G11/G12 em `docs/processos.md`).
