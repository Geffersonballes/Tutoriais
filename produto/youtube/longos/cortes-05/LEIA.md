# Longo de cortes 05 — Melhores momentos das lives (Kick)

Status: **pasta pronta, só PRÉVIA** (não agendado, sem pedido de render). Curadoria de 07/12 com a regra nova do dono (07/12): **clipes de 60 s ou mais** (era 90), 4 a 8 peças de 60–180 s, total 8,5–11 min, no máx. 2 do mesmo canal. `kick_clipes.py escolher` (~199 min disponíveis): 32 clipes novos de 60–89 s baixados e olhados em folha de contato + transcrição (faster-whisper). Regras V37/V38 (insinuação, xingamento, cena madura e pacote dentro do jogo passam no corpo; embalagem limpa). Prévia de teste (960x540, 8 s por peça) feita na nuvem → `folha_previa.jpg`. O final aprovado é montado só no PC do dono.
Formato: igual ao cortes-04 (clipes 16:9 em tela cheia, tarja com a peça e o crédito `Clipe: kick.com/<canal>`, cartão de capítulo com o `explica`).

## Abertura (V36) e tempo até o 1º clipe
Voz do dono (eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, [excited], 1 geração, ~206 créditos), 12,36 s gerados, **sem aceleração** (1,0x), cortado só o silêncio final → `intro.mp3` 12,2 s:
> No GTA seis, ele rouba um carro do pátio da polícia e toma choque! (Promessa) Os melhores clipes da semana na Kick. (Prova) Seis peças: grau de moto, um boss que tira do sério e um carro caindo da ponte! (Plano)

`"titulo_card_s": 0` e cartão da peça 1 com `"card_s": 2.0` → **1º clipe aos ~14,2 s** (conferido na prévia). Fecho: `outro.mp3` copiado do cortes-01 (8,9 s).

## Peças (corte inicio→fim, em s)
1. **Grau de moto no GTA 6** — adolfz, GTA 6 — 0→61 (61 s). Ligação direta numa scooter, grau pela rua até cair e foto de um bichinho no celular. Primeiros 21 s sem palavrão (conferido palavra a palavra; 1º "caralho" aos 21,7 s).
2. **Boss que tira do sério** — clovaobengalalol, Aion 2 — 0→77,5 (77,5 s). A party apanha do chefe e o clovão perde a paciência explicando a tática da bomba. Corta antes do painel de criador da Kick (aparece aos ~78 s).
3. **Roubo no pátio da polícia** — adolfz, GTA 6 — 0→73 (73 s). Tenta tirar o carro do pátio de apreensão, o policial saca o taser e ele cai: tela "Perdeu, mané". Corta antes da tela preta (73–77 s). Xingamento no corpo ("pau no cu" aos 51 s).
4. **Carro cai da ponte** — skipnho, Rob Run — 0→64 (64 s). Tiroteio, o carro com a carga cai da ponte no mar ("era 300 mil, 400 mil") e ele renasce. Corta antes do inventário (72 s).
5. **O macaco hidráulico** — clovaobengalalol, Aion 2 — 0→78 (78 s). História de banheiro contada durante a masmorra (humor grosseiro, sem ofensa a grupo; passa no corpo pela V37). Palavrão aos 7 s, por isso não abre.
6. **Bonde invade a casa** — skipnho, Rob Run — 14→137,3 (123,3 s). Chegada de helicóptero, invasão, carro de 1 milhão e saque das cômodas. Começa depois da tela de carregamento (11–13 s) e do "caralho… gang bang" dos 5 s; **corta em 137,3 s, antes do "viado" (137,8 s)**. "Gang bang" é o nome do bonde (insinuação, passa no corpo).
Soma das peças: 7:57. Duração prevista do longo: **~8:44** (abertura 12,2 + cartões 2,0 + 5×4,5 + peças 476,8 + fecho ~10,3).
Variedade: 3 canais, 2 peças cada (máximo). Jogos: GTA 6 (x2, peças 1 e 3), Aion 2 (x2), Rob Run (x2). Ordem alterna os canais.

## Prova da pauta (views dos clipes na Kick, 07/12)
adolfz "GTA 6 pela primeira vez" (moto) **165** · clovaobengalalol "macaco hidráulico" **88** · adolfz GTA 6 (pátio) 87 · clovaobengalalol "clovao no tilt" 78 · skipnho "kkkk" 33 · skipnho "de prima" 10. GTA 6 na frente (regra da rotina).

## Títulos (≤ 100; A vai ao ar, B e C no "Testar e comparar") — conferidos com `conferir_youtube.py` (título, capa e descricao.txt: OK)
- **A:** Jason toma choque da polícia roubando carro no GTA 6 + grau de moto | Cortes #05 (80)
- **B:** Carro com 300 mil cai da ponte no Rob Run e boss tira o streamer do sério | Cortes #05 (86)
- **C:** Grau de moto no GTA 6, macaco hidráulico no Aion 2 e invasão no Rob Run | Cortes #05 (84)

## Capas (1280x720, `capa_youtube.py`, conferidas uma a uma; texto sem cobrir o rosto)
- `capa_A.jpg` — peça 3 aos 56 s: policial apontando o taser para o Jason na porta do carro, adolfz na câmera; texto "PERDEU, MANÉ" à esquerda.
- `capa_B.jpg` — peça 4 aos 24 s: a picape caindo da ponte, skipnho no canto; texto "300 MIL NO MAR" à direita.
- `capa_C.jpg` — peça 1 aos 35 s: Jason empinando a scooter vermelha; texto "EMPINOU ATÉ CAIR" à direita.

## Descartados (rodada de 07/12, clipes de 60–89 s)
- **Já avaliados (07/12):** adolfz FC 27 "Pina" servia, mas ficou fora pelo limite de 2 por canal (adolfz já tem as 2 de GTA 6, prioridade); fica de reserva (palavrão aos ~4 s, não abre).
- adolfz GTA 6 "V98SP1" — 50–73 s no menu de pausa: só ~45 s de jogo.
- minerva R.E.P.O. "VIDA DE PATRICIA" — fala homofóbica ("gay nasceu pra ser chacota").
- revolta Deadlock "mirage sendo rulado" — "viado" aos ~55 s; cortado sobra menos de 60 s. revolta Phantom Blade "random" — menus e telas de texto.
- cadzin CS 1.6 "5kzin" — "viado" aos 53 s no meio do lance. cadzin "BALITA" — quase sem fala (fraco).
- skipnho Rob Run "bora la" — "viado" três vezes. skipnho "KKKKKK" (Lambo no deserto) — fraco, só planejamento.
- ayellol LoL "primo estarrecido" — react a vídeo e "retardado"; ayellol "pouca dopamina" — navegador/sites por cima do jogo.
- carpentieri FC 27 "moore" — só 38 s de jogo (depois tela de imagem); "rua" — piada nojenta de doação + menu.
- coringa "gta 6 expec" — react a vídeo; gaules CS2 x2 — entrevista, sem jogo (o Gaules é dos Shorts).
- aegislol1 "!sexualidade", biscoitao WoW, dersin2k "dersinmítico", fifalize x2 (menus/táticas), shawvlr "setup brunin" e "jesus", patopapao2 (tela parada) — navegador/menu/tela parada.
- brtt x3 (Minecraft/WoW) — fracos, com QR de doação fixo na tela; ookina8 LoL "janna" — placar e QR, fraco; miratortatv WoW "power" — quase sem fala (fraco).
- absoluttlol x3 — react à transmissão do CBLOW (não baixados).
- Os barrados em 07/12 e nos cortes 02–04 continuam fora (lista no pedido da rodada).

## Nota técnica
`ferramentas/montar_longo.py`: na prévia (`PREVIA=1`) o fim de cada peça passou a ser `inicio + 8 s` (antes era `min(fim, 8)`, que quebrava em peça com `inicio` > 8, como a peça 6). Não muda o render final.

## Para montar no PC
`python3 ferramentas/montar_longo.py produto/youtube/longos/cortes-05` (baixa os clipes m3u8; gera final.mp4, folha.jpg e capitulos.txt).
