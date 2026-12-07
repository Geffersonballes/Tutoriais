# Status — 2026-12-13_gta6-tatica (lote semanal 06/12, VÍDEO 21; post domingo 13/12 21:30 Cuiabá = 14/12 01:30 UTC; COM TikTok)

Prova da pauta (V36): tema da grade do lote 06/12 (nº 21, aprovado pelo dono: "Pode produzir os 19, com TikTok em todos"); embalagem inspirada no viral do Swagg "Meet the Smartest Player" (só o TEMA "o jogador mais esperto"; nada do vídeo, arte ou personagem). Perene: os guias de dicas do GTA 6 (Kotaku 18/11, Push Square 20/11, Thumb Wars 22/11, GTA Zone 29/11) seguem entre os mais lidos depois do lançamento (19/11/2026).

## Título e capa (V34, ANTES do roteiro) — 3 opções
1. **Qual é o jogador mais esperto do GTA 6?** — capa: ZERO VIAGEM / RÁPIDA? (1º quadro: Pixel ao lado de um mapa de desenho com um X vermelho sobre um raio de "viagem rápida", e um relógio)
2. **5 atalhos do jogador esperto no GTA 6** — capa: 5 ATALHOS (1º quadro: Pixel com 5 cartões numerados)
3. **Como chegar antes no GTA 6 sem viagem rápida** — capa: CHEGA ANTES (1º quadro: Pixel cruzando uma linha de chegada antes de um carrinho)
- **Escolhida: opção 1 como título, com a capa da opção 1 (ZERO VIAGEM / RÁPIDA?)**, porque o título é a pergunta da grade e a capa traz o contraste checado (não há viagem rápida pelo mapa) que o vídeo resolve com 5 atalhos legítimos + a virada ("vá com calma", Kotaku e Thumb Wars). A 2 e a 3 ficam para o "Testar e comparar" do Studio.
- YouTube: "Qual é o jogador mais esperto do GTA 6? #shorts" (47 caracteres).
- Ângulo: ECONOMIA DE TEMPO E USO DO MAPA (atalho do direcional, troca de personagem, ônibus e trem, piloto automático, relógio/dormir). NÃO repete: despistar a polícia (07/12), furtividade (08/12), assalto (08/12), carro mais rápido (07/12), dinheiro (11/12), zerar 100% (09/12). Também fica fora o que o celular (11/12) já mostrou: app de carona (RydeMe) e app que entrega o carro (Scooter Bros).

## Etapas
- [x] Pauta: grade do lote 06/12, nº 21. `pauta_repetida.py "Qual é o jogador mais esperto do GTA 6? táticas"`: só aviso por palavra ("gta6", "qual") com o carro mais rápido (07/12), tema diferente → APROVADO, sem troca pelo reserva
- [x] Checagem (checagem.md): Kotaku, Push Square, Thumb Wars, GTA Zone, GTAinfoHub, PowerPyx, Leonida Verse (guias de 18 a 29/11/2026); cada afirmação em 2+ fontes. Fora: ônibus/trem "grátis com horário" (fonte única e divergente), piloto automático "empaca no trânsito" (fonte única), RydeMe e Scooter Bros (já no vídeo do celular, 11/12), conserto salvando e recarregando (exploit, fonte única), avião para abrir o mapa, arrombar carro/WAiNK/roupa no porta-malas (crime ou repetição). **APROVADO**
- [x] Conformidade: sem arma, tiro, sangue, droga nem crime; só recursos legítimos do jogo; objetos genéricos (mapa, raio riscado, faixa de chegada, controle sem marca, pinos de GPS, bonecos azul/rosa, casinha, ônibus e trem de brinquedo, carrinho, botão, relógio, cama, sol/lua, placas com nome dos sites, tartaruga, rede)
- [x] Roteiro 8 blocos, 198 palavras; gancho 10 palavras com número checado ("GTA seis: zero viagem rápida pelo mapa. Mas o jogador esperto chega antes."); `conferir_gancho.py --serie games`: ok
- [x] Crítico de retenção (V33, nota 0–10): gancho 8 (zero viagem rápida x chega antes = contraste), open loop 8 ("o último parece errado"), especificidade 8 (direcional para baixo, capítulo 2, Jason/Lucia, ônibus e trem, piloto, dormir), ritmo 8, re-hooks 8 (atalhos 1–5 a cada 7–11 s, "Mas aí vem a virada"), payoff 8 ("economiza tempo na estrada para gastar no que vale"), CTA 8 (CORRE x CALMA) → média 8,0; segue
- [x] Voz do dono (ElevenLabs eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, 1 geração, ~1.330 créditos, flow 3OPSNEyoykjMjKjGJqYd) → narracao.mp3 (73,6 s; vídeo ≈ 78 s com o like) — NÃO regerar. Fala fiel ao roteiro
- [x] palavras.py ("6"→"seis", "esperta"→"esperto", números dos atalhos e um "o" a mais tirados no palavras.json) + alinhar.py → legendas.json (8 blocos, 2 não casadas)
- [x] Cena tiktok-geopolitica/motor/cena_gta6_tatica.py (estilo C, Pixel, visual nível 2, 7 zonas; base cena_gta6_mapa.py; cartoon.py intocado); tudo na janela 630–1590. Abertura sem tela parada (Pixel acena, mapa, raio e X surgem em 0,05–0,2 s)
- [x] TELA DIVIDIDA: fundo_jogo.json (versao 4, layout dividida, 17 cortes "caber") só com prints OFICIAIS do pacote GTAVI_Screenshots.zip (rockstargames.com/VI/media); sem arma, droga, bebida ou conteúdo sensual (recusados no `_sobre`); `broll/jogo/fundo_tatica_v1.mp4` no Picsart (url_fundo)
- [x] grafismos.json: capa ZERO VIAGEM / RÁPIDA?, 6 rótulos, 14 pílulas, 7 linhas de fontes (até 44 caracteres) na metade de cima, logo acima do crédito (`posicoes.fontes` 0.405), longe do Pixel. CTA CORRE / CALMA, trilha "divertido". `conferir_fontes.py`: ok
- [x] Stills na nuvem (preview PCT=50, 12 tempos) → folha_contato.jpg 6x2 (em cima = fundo oficial no mesmo tempo + fontes + crédito; embaixo = recorte da cena)
- [x] Render final SÓ no PC: render_fila/pendente/2026-12-13_gta6-tatica.json (vigia: `python3 ferramentas/vigiar_render.py 2026-12-13_gta6-tatica --post 2026-12-13T21:30`)
- [ ] QC do final.mp4 + `conferir_youtube.py`; agendar 13/12 21:30 (TikTok + YouTube + FB + IG, marca 8356514) + Kwai — NÃO agendado nesta sessão
- Defeitos menores (backlog): o carrinho do "chega antes" passa por trás do Pixel no começo; o relógio do bloco 1 encosta no controle; as placas KOTAKU / THUMB WARS têm letra pequena e o Pixel cobre parte da 1ª; a rede do bloco 6 fica escondida atrás das placas; vídeo ≈ 78 s (perto do teto de 80); folha montada à mão (legenda aproximada)

## Conferência do gestor de processos (07/12)
- Agendado no Metricool 8356514: post 457496352, post em 13/12 (fonte: `serie-games/historico.md`). Os itens `[ ]` acima ficaram abertos depois do agendamento.
- Hora do QC e do agendamento: sem registro. Saldo do ElevenLabs: sem registro (proposta G11/G12 em `docs/processos.md`).
