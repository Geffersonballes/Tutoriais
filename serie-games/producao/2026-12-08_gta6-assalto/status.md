# Status — 2026-12-08_gta6-assalto (lote semanal 06/12, VÍDEO 4; post terça 08/12 10:00 Cuiabá = 08/12 14:00 UTC; COM TikTok)

Prova da pauta (V36): tema perene da grade do lote 06/12 (nº 4, aprovado pelo dono: "Pode produzir os 19, com TikTok em todos"); "como funciona" de mecânica do GTA 6, lançado em 19/11/2026, com guias de assalto saindo toda semana (PowerPyx 18/11, games.gg 23/11, VGC 28/11, GameLeap 04/12).

## Título e capa (V34, ANTES do roteiro) — 3 opções
1. **Como funciona um assalto grande no GTA 6?** — capa: ASSALTO NO GTA 6 / COMO FUNCIONA? (1º quadro: Pixel acenando + porta de cofre girando + "6 MISSÕES ANTES" surgindo)
2. **O assalto do GTA 6 começa 6 missões antes do banco** — capa: 6 MISSÕES / ANTES DO COFRE (1º quadro: quadro de planejamento com 6 cartões acendendo)
3. **Fuga limpa ou fuga de ônibus? O assalto do GTA 6** — capa: FUGA LIMPA / OU ÔNIBUS? (1º quadro: carrinho x ônibus de desenho)
- **Escolhida: opção 1**, porque é a frase de busca do tema da grade e o vídeo responde em 4 peças (plano, equipe, treino, abordagem) + virada na fuga. A 2 vira o gancho falado (número checado) e a 3 vira o CTA; as 3 ficam para o "Testar e comparar" do Studio.
- YouTube: "Como funciona um assalto grande no GTA 6? #shorts" (49 caracteres).

## Etapas
- [x] Pauta: grade do lote 06/12, nº 4. `pauta_repetida.py "Como funciona um assalto grande no GTA 6?"`: OK (nada parecido em 14 dias nem na fila). Sem repetir despistar a polícia (07/12 21:30), 6 estrelas (30/11), perfil criminoso/nota "Profissional" (02/12) nem o "zerar sem crime" (07/12 15:30)
- [x] Checagem (checagem.md): PowerPyx, Magic Game World, games.gg (2 guias), GameLeap, GamesFuze, VGC, Insider Gaming, Código Penal; cada afirmação em 2+ fontes; pagamento e "US$ 10 mi" fora (fontes em conflito). **APROVADO**. `conferir_fontes.py`: ok
- [x] Conformidade: sem arma, tiro, refém, nocaute, sangue ou violência; mecânica descrita como jogo (minigame de broca e câmera), sem passo a passo real; a fala diz "na vida real, isso dá cadeia"; objetos genéricos (cofre de desenho, broca de brinquedo, sirene, pilhas de "$", caminhão e ônibus de brinquedo, martelo de juiz). Sem spoiler do destino da Nicole
- [x] Roteiro 8 blocos, 199 palavras; gancho 11 palavras com número checado ("O assalto do GTA seis começa seis missões antes do cofre."); `conferir_gancho.py --serie games`: ok
- [x] Crítico de retenção (V33, nota 0–10): gancho 9 (número + "Só entrar e pegar? Nada disso"), open loop 8 (4 peças + a fuga), especificidade 8 (6 missões, Raul/Lucia/Nicole/Felipe, 11 min), ritmo 8, re-hooks 8 ("compra tempo", pergunta do alarme, "Mas aí vem a virada"), payoff 8 ("vence quem planeja"), CTA 9 (LIMPA x ÔNIBUS) → média 8,3; segue
- [x] Voz do dono (ElevenLabs eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, 1 geração, 1.229 créditos, flow pj5vE0AWfASD8od9I3al) → narracao.mp3 (68,0 s; vídeo ≈ 72,3 s com o like) — NÃO regerar. A voz disse "Mas o motorista some" (palavra a mais, sem mudar o sentido)
- [x] palavras.py (201/199; corrigidas VI/6→seis, 1–4/11 por extenso, pra→para, "vem -se"→vence) + alinhar.py → legendas.json (8 blocos, 0 não casadas)
- [x] Cena tiktok-geopolitica/motor/cena_gta6_assalto.py (estilo C, Pixel, visual nível 2, 7 zonas; base cena_gta6_zerar_sem_crime.py; cartoon.py intocado); tudo na janela 630–1590. Abertura sem tela parada (Pixel acena, cofre gira, "6 MISSÕES ANTES" em 0,15 s)
- [x] TELA DIVIDIDA: fundo_jogo.json (versao 4, layout dividida, 16 cortes "caber") só com prints OFICIAIS do pacote GTAVI_Screenshots.zip (rockstargames.com/VI/media), sem arma (recusados: Jason_and_Lucia_11, Lucia_Caminos_07 e _08 e os prints de assalto com arma; Port_Gellhorn_03 por droga); `broll/jogo/fundo_assalto_v1.mp4` no Picsart (url_fundo)
- [x] grafismos.json: capa ASSALTO NO GTA 6 / COMO FUNCIONA?, 6 rótulos, 16 pílulas (≤ 675 px), 2 linhas de fontes medidas (800 e 664 px, dentro dos 1080) e sem encostar em cartões (quadro, cofres e relógio subidos), CTA LIMPA / ÔNIBUS, trilha "tenso"
- [x] Stills na nuvem (preview PCT=50, 12 tempos) → folha_contato.jpg 6x2 (em cima = fundo oficial no mesmo tempo + crédito; embaixo = recorte da cena + linha de fontes)
- [x] Render final SÓ no PC: render_fila/pendente/2026-12-08_gta6-assalto.json (vigia: `python3 ferramentas/vigiar_render.py 2026-12-08_gta6-assalto --post 2026-12-08T10:00`)
- [ ] QC do final.mp4 + `conferir_youtube.py`; agendar 08/12 10:00 (TikTok + YouTube + FB + IG, marca 8356514) + Kwai — NÃO agendado nesta sessão
- Defeitos menores (backlog): stills em 270x480 deixam os textos 3D pequenos (no 1080 do PC devem ler bem); folha montada à mão (legenda/pílulas aproximadas); a linha de fontes passa rente às cabeças dos pinos na zona da equipe; martelo de juiz do CTA ainda pequeno

## Conferência do gestor de processos (07/12)
- Agendado no Metricool 8356514: post 456841782, post em 08/12 (fonte: `serie-games/historico.md`). Os itens `[ ]` acima ficaram abertos depois do agendamento.
- Hora do QC e do agendamento: sem registro. Saldo do ElevenLabs: sem registro (proposta G11/G12 em `docs/processos.md`).
