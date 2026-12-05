# Longo de cortes 02 — Melhores momentos das lives (Kick)

Status: **pasta pronta, só PRÉVIA** (não agendado, sem pedido de render). Curadoria de 05/12 com clipes de 90 s ou mais (`kick_clipes.py escolher`, 28 clipes olhados). Prévia de teste (960x540, 8 s por peça) feita na nuvem → `folha_previa.jpg`. O final aprovado é montado só no PC do dono.
Formato: igual ao cortes-01 (clipes 16:9 em tela cheia, tarja com a peça e o crédito `Clipe: kick.com/<canal>`, cartão de capítulo com o `explica`).

## Abertura (V36) e tempo até o 1º clipe
Voz do dono (eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, [excited], 1 geração, ~223 créditos), 13,8 s gerados, acelerada para 1,1x (atempo, sem mudar o tom) → `intro.mp3` 12,6 s:
> Um assalto no GTA seis que vira fuga da polícia! (Promessa) Esses são os clipes que o chat mais disparou nas lives da Kick. (Prova) São quatro peças: o GTA seis, dois duelos de DDTank e uma batalha Pokémon no Minecraft! (Plano)

Para o 1º clipe entrar até 15 s: `"titulo_card_s": 0` (sem cartão de título; a abertura já mostra os 4 clipes) e cartão da peça 1 com `"card_s": 2.4` (chaves novas e opcionais do `montar_longo.py`; sem elas fica como antes). **1º clipe aos ~14,96 s** (conferido na prévia). Fecho: `outro.mp3` copiado do cortes-01 (8,9 s).

## Peças (corte inicio→fim, em s)
1. **Assalto e fuga no GTA 6** — absoluttlol, GTA 6 (categoria marcada como LoL na Kick) — 0→126 (126 s). Corta os 7 s finais: tela de morte do jogo com o texto "se fodeu" e um palavrão do streamer.
2. **Escolha errada no DDTank** — jukes, DDTank — 0→175 (175 s), termina na tela de resultado.
3. **Outro duelo no DDTank** — jukes, DDTank — 0→139,5 (139,5 s).
4. **Pokémon no Minecraft** — brtt, Minecraft (mod Cobblemon) — 0→104 (104 s). Fica só a batalha; os 76 s finais são menus (party/PC box), tela de menu barrada pela regra.
Soma das peças: 9:04,5. Duração prevista do longo: ~9:43 (abertura 12,6 + cartões 2,4 + 3×4,5 + peças + fecho 10,3).
Variedade: 3 canais (jukes com 2, o máximo). Material bom foi pouco nesta rodada: sem a peça do brtt não chegava a 8,5 min.

## Prova da pauta (views dos clipes na Kick, 05/12)
jukes "JENIO" 44 · absoluttlol "geracional" 38 · jukes "jukes" 26 · brtt "calyrex incident" 16. GTA 6 na frente (regra da rotina).

## Títulos (≤ 100; A vai ao ar, B e C no "Testar e comparar")
- **A:** Assalto no GTA 6 vira fuga da polícia + duelos no DDTank e Pokémon no Minecraft | Cortes #02
- **B:** A escolha errada no DDTank, fuga da polícia no GTA 6 e Pokémon no Minecraft | Cortes #02
- **C:** Fuga da polícia no GTA 6 e o duelo perdido no DDTank | Cortes #02

## Capas (1280x720, `capa_youtube.py`)
- `capa_A.jpg` — absoluttlol rindo (clipe GTA 6, 114 s), texto "ATÉ O ÚLTIMO TIRO" à esquerda.
- `capa_B.jpg` — jukes gargalhando (DDTank, 122 s), texto "ERA DANO!" (fala dele no clipe) à esquerda.
- `capa_C.jpg` — absoluttlol com a viatura ao fundo (118 s), texto "CERCADO NO ESTACIONAMENTO" à esquerda.

## Descartados (rodada de 05/12)
- paivinha GTA 6 "início capítulo 1" — react da live de outro streamer (câmera e gameplay de terceiro, sem autorização dele).
- paivinha GTA 6 "início gta" e FC 27 "kkkk…" — fila de espera, menus, tela "offline", sem jogo.
- fifalize FC 27 "Quer leitinho quer?" — insinuação sexual e xingamentos pesados contínuos (misoginia).
- revolta LoL "kkkk…" — react de transmissão oficial de campeonato (risco de strike); revolta "draft cblow" — piada com PcD, "gordo" e palavrões (ofensa); revolta "Revolta." — bate-papo de estúdio.
- dersin2k x3, biscoitao x3, axt WoW — painéis/menus de jogo de navegador, tela de conta banida, quase sem ação.
- miratortatv WoW x3 — farm sem fala do streamer e servidor privado anunciado na tela.
- ayellol "FODELANCIA REACT" — vídeo IRL e menu principal parado.
- rodil LoL — lobby e Discord, sem partida.
- tck10 GTA 6 x2 — cenas íntimas/biquíni (como no cortes-01); adolfz FC 27 x2 — abertura de pacote pago; minerva x2 — conversa sem jogo e xingamentos.

## Para montar no PC
`python3 ferramentas/montar_longo.py produto/youtube/longos/cortes-02` (baixa os clipes m3u8; gera final.mp4, folha.jpg e capitulos.txt).
