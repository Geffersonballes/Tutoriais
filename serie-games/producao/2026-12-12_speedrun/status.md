# Status — 2026-12-12_speedrun (lote semanal 06/12, VÍDEO 17; post sábado 12/12 15:30 Cuiabá = 12/12 19:30 UTC; COM TikTok)

Prova da pauta (V36): grade do lote 06/12 (`serie-games/lote/2026-12-06.md`, nº 17, aprovada pelo dono: "Pode produzir os 19, com TikTok em todos"); tema perene de mecanismo/recordes ("Como funciona ___?"), recordes estão no radar da série.

## Título e capa (V34, ANTES do roteiro) — 3 opções
1. **Como funciona um speedrun recorde?** — capa: 70 ESTRELAS? / ZEROU COM 16 (1º quadro: Pixel espantado ao lado de uma estrela dourada de desenho e um cronômetro girando; "70" riscado vira "16")
2. **O jogo pede 70 estrelas. O recorde zera com 16** — capa: PEDE 70 / ZERA COM 16 (1º quadro: escada infinita de desenho com o Pixel pulando de costas)
3. **Glitch é trapaça no speedrun?** — capa: GLITCH / VALE? (1º quadro: tela de TV de brinquedo com "falha" piscando e um juiz com prancheta)
- **Escolhida: opção 1**, porque é a frase da grade e a pergunta que as pessoas buscam; o gancho usa o fato da opção 2 (70 → 16 estrelas) e o payoff responde a promessa ("recorde é ser rápido dentro da regra"). A 3 vira a regra 2. As 3 ficam para o "Testar e comparar" do Studio.
- YouTube: "Como funciona um speedrun recorde? #shorts" (42 caracteres).

## Etapas
- [x] Pauta: grade do lote 06/12, nº 17. `pauta_repetida.py "Como funciona um speedrun recorde?"`: OK (nada parecido em 14 dias nem na fila). Tema mantido (não precisou de reserva)
- [x] Checagem (checagem.md): Wikipedia (Super Mario 64 e Speedrunning, esta citando a Wired), sm64.com, GamesRadar (03/07/2026), Speedrun History (glossário), guia de speedrun de 0xabad1dea, PC Gamer (07/01/2021 e 01/06/2021); cada afirmação em 2+ fontes. Fora: nº de jogos no speedrun.com, probabilidade exata do caso Minecraft (fontes divergem), nome do jogador, tempos de 0/1 estrela. **APROVADO**. `conferir_fontes.py`: ok
- [x] Conformidade: sem arma, tiro, sangue ou violência na fala e na cena; cena 3D só com objetos genéricos (estrela de 5 pontas, escada de blocos, bolinha laranja, TV de brinquedo, relógio, bandeira, prancheta, lupa, claquete, dados, troféu, cubos de grama genéricos); nenhum personagem, logotipo ou arte do Mario/Nintendo ou do Minecraft. Não incentiva trapaça (o caso Minecraft mostra a punição); jogador do caso sem nome na fala e na tela
- [x] Roteiro 6 blocos, 197 palavras; gancho de 9 palavras ("O Super Mario sessenta e quatro pede setenta estrelas.") + contraste ("Os recordistas zeram com dezesseis.") + falsa resposta ("Trapaça? Não."); `conferir_gancho.py --serie games`: ok
- [x] Crítico de retenção (V33, nota 0–10): gancho 9 (número checado + contraste 70→16 + pergunta da busca), open loop 8 ("a última já derrubou um recorde famoso", pago no bloco 4), especificidade 8 (70/16 estrelas, menos de 15 min, 2020), ritmo 8, re-hooks 8 (regras 1–4 a cada ~9–17 s), payoff 8 ("rápido dentro da regra" responde o título), CTA 8 (any x cem) → média 8,1; segue
- [x] Voz do dono (ElevenLabs eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, 1 geração, ~1.319 créditos, flow bOatCNcZDUoV6ZBfBhmE) → narracao.mp3 (74,1 s; vídeo ≈ 78,5 s com o like) — NÃO regerar
- [x] palavras.py (189/199, diferença = "any" ouvido como "N", "%" e números em algarismo) + alinhar.py → legendas.json (6 blocos, 28 não casadas interpoladas). O Whisper ouviu "zeram" como "eram" (~4,0 s) e "dela" como "delas" (~29,6 s); conferir no QC do final
- [x] Cena tiktok-geopolitica/motor/cena_speedrun.py (estilo C, Pixel, visual nível 2, 5 zonas; base cena_fortnite_mapa.py; cartoon.py intocado). Abertura sem tela parada (Pixel em espanto e estrela surgindo em 0,05 s)
- [x] IMAGENS: **só o Pixel em tela inteira, SEM tela dividida, SEM fundo_jogo.json e SEM imagem de jogo** (pedido desta produção: o vídeo não é sobre um jogo só; padrão do vídeo do Fortnite). Exemplo citado (Super Mario 64 e Minecraft, sem violência) só na fala e na legenda; na cena só objetos genéricos
- [x] grafismos.json: capa 70 ESTRELAS? / ZEROU COM 16, 4 rótulos, 18 pílulas, 5 linhas de fontes curtas (dentro do quadro), CTA ANY / CEM, trilha "curioso"
- [x] Stills na nuvem (preview PCT=50, 12 tempos) → folha_contato.jpg 6x2 (quadro inteiro + capa, rótulo, pílula, legenda e fontes simulados)
- [x] Render final SÓ no PC: render_fila/pendente/2026-12-12_speedrun.json (vigia: `python3 ferramentas/vigiar_render.py 2026-12-12_speedrun --post 2026-12-12T15:30`)
- [ ] QC do final.mp4 + `conferir_youtube.py`; agendar 12/12 15:30 (TikTok + YouTube + FB + IG, marca 8356514) + Kwai — NÃO agendado nesta sessão
- Defeitos menores (backlog): o título 3D "REGRA X" repete o rótulo do compor (mesmo padrão do Fortnite); textos 3D do topo pequenos na meia resolução; folha montada à mão (legenda/pílulas simuladas, CTA não desenhado); a legenda (0,63) passa por cima dos objetos da cena em alguns trechos (padrão do layout em tela inteira)

## Conferência do gestor de processos (07/12)
- Agendado no Metricool 8356514: post 457215902, post em 12/12 (fonte: `serie-games/historico.md`). Os itens `[ ]` acima ficaram abertos depois do agendamento.
- Hora do QC e do agendamento: sem registro. Saldo do ElevenLabs: sem registro (proposta G11/G12 em `docs/processos.md`).
