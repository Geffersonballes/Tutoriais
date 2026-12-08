# GTA 6 por dentro — parte 3 (longo)

Status: **pasta pronta, só PRÉVIA** (não agendado, sem pedido de render). Mesmo processo do longo 4 (`games-2`): Shorts publicados do Metricool montados com `ferramentas/montar_longo.py`. Prévia de teste (960x540, 8 s por peça, `PREVIA=1`) feita na nuvem em 08/12 → `folha_previa.jpg` (ok; mp4 fora da pasta). O final é montado só no PC do dono.

**ATENÇÃO — duração: ~7:34, abaixo de 8 min** (as 6 peças somam 6:56). Para passar de 8 min falta ~1 peça. Candidatos de GTA 6 já publicados e nunca usados em longo (serie-games/historico.md): "O que mudou na nova atualização do GTA 6?" (06/12), "Dá para zerar o GTA 6 sem cometer crime?" (07/12) e "Qual é o carro mais rápido do GTA 6?" (07/12). Decisão do dono.

## Abertura (V36) e tempo até a 1ª peça
Voz do dono (eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, [excited], 1 geração, ~227 créditos, flow eKNxnPSRi3Yr9fmhmBc4) → `intro.mp3` 13,95 s, sem aceleração:
> Despistar a polícia no GTA seis tem truque, e hoje você aprende! (Promessa) Polícia é o tema do mês: tem vídeo com mais de um milhão de views. (Prova: radar 08/12 — "THE POLICE CAUGHT US" 11 mi, "Lógica policial" 2,2 mi) Seis peças: as seis estrelas, os cheats, os detalhes escondidos e mais! (Plano)

`"titulo_card_s": 0` e cartão da peça 1 com `"card_s": 1.0` → **1ª peça aos ~14,95 s** (conferido na prévia).
Fecho: voz do dono ([warmly], 1 geração, ~179 créditos, flow b0N9ngHciMgWPacGMm4L) → `outro.mp3` 10,4 s: "Essa foi a parte três do GTA seis por dentro. As partes um e dois já estão no canal, com o link na descrição. Se inscreve, que a próxima peça já está chegando!"

## Peças (corte no fim, antes do cartão "Gostou do conteúdo? Deixa o like")
1. **Como despistar a polícia no GTA 6** — Short 07/12 (Metricool 456710164, https://www.youtube.com/shorts/GN_0J35WHnE) — 0→70,3 (like aos 70,5)
2. **As 6 estrelas de procurado** — Short 01/12 (450308132, https://www.youtube.com/shorts/6Lt_OqAZMgg) — 0→75,2 (like aos 75,4)
3. **Como funcionam os cheats do GTA 6** — Short 05/12 (454904055, https://www.youtube.com/shorts/YkHawCGARI4) — 0→66,6 (like aos 66,8)
4. **Detalhes que ninguém percebe** — Short 05/12 (454919395, https://www.youtube.com/shorts/G-0RDOvyd5M) — 0→68,6 (like aos 68,8)
5. **O GTA 6 te pune por ser violento?** — Short 04/12 (454844261, https://www.youtube.com/shorts/wYB9cEmBuwE) — 0→64,7 (like aos 64,9)
6. **A trilha do GTA 6 no topo da Billboard** — Short 01/12 (450284597, https://www.youtube.com/shorts/5S3cn5mrWbU) — 0→71,0 (like aos 71,2)

Soma das peças: 6:56. Duração prevista: **~7:34** (abertura 13,95 + cartões 1,0 + 5×2,2 + peças 416,4 + fecho ~11,8).
Ficaram de fora: mocap Jason/Lucia (2016 não confirmado) e GTA 6 pirata (número contestado).
O `longo.json` usa as mídias do Metricool (mesmo vídeo do Short). Reserva para a peça 1: mp4 do Picsart https://gcdn.picsart.com/picsart-mcp/9601234e-30da-43ee-a457-dcbc14be2b57.mp4.

## Títulos (≤ 100; A vai ao ar, B e C no "Testar e comparar") — conferidos com `conferir_youtube.py` (título, capa e descricao.txt: OK)
- **A:** Como despistar a polícia no GTA 6 e as 6 estrelas de procurado | GTA 6 por dentro, parte 3 (90)
- **B:** As 6 estrelas de procurado do GTA 6, os cheats e os detalhes que ninguém percebe | Parte 3 (90)
- **C:** Polícia do GTA 6: como fugir, as 6 estrelas e por que o jogo te pune por ser violento | Parte 3 (95)

## Capas (1280x720, `capa_youtube.py`, conferidas uma a uma; só imagens oficiais da Rockstar)
- `capa_A.jpg` — peça 1 aos 1 s: viaturas e helicóptero na ponte à noite; texto "SUMA DO MAPA" à direita.
- `capa_B.jpg` — peça 2 aos 4,5 s: Jason na moto com viaturas atrás; texto "A 6ª É MILITAR" à direita (sem cobrir o rosto).
- `capa_C.jpg` — peça 2 aos 12 s: personagem ao telefone (a testemunha que liga); texto "ELE TE VIGIA" à esquerda, rosto livre.

## Descrição
`descricao.txt` com links das partes 1 e 2 e a linha de IA do games-2. **Os capítulos são previstos**: depois do render, troque pelos do `capitulos.txt`.

## Para montar no PC
`python3 ferramentas/montar_longo.py produto/youtube/longos/gta6-parte3` (baixa os Shorts das URLs do Metricool; gera final.mp4, folha.jpg e capitulos.txt).
