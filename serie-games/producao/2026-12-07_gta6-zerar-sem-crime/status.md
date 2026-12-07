# Status — 2026-12-07_gta6-zerar-sem-crime (lote semanal 06/12, VÍDEO 2; post segunda 07/12 15:30 Cuiabá = 07/12 19:30 UTC; COM TikTok)

Prova da pauta (V36): outlier nº 1 do radar viral de 06/12 (MrBeast Gaming "GTA 6 Sem Infringir Nenhuma Lei!", 19,4 mi em 19 h, nota 10) e pauta do dono (`pautas_do_dono.md`, "ROTINA A … 07/12": "Pode fazer"); tema perene (desafio/mecânica do jogo). Do viral, só o tema.

## Título e capa (V34, ANTES do roteiro) — 3 opções
1. **Dá para zerar o GTA 6 sem cometer crime?** — capa: ZERAR O GTA 6 / SEM CRIME? (1º quadro: Pixel acenando + placar "CRIMES: 0" com lâmpadas piscando e "?" surgindo)
2. **O GTA 6 te obriga a cometer crime?** — capa: O JOGO TE / OBRIGA? (1º quadro: cela de desenho + ficha manchada)
3. **Zerei o GTA 6 sem vítimas: é possível?** — capa: 0 VÍTIMAS / NO GTA 6? (1º quadro: troféu dourado "0 VÍTIMAS")
- **Escolhida: opção 1**, porque é a pergunta do outlier (frase buscada) e o vídeo responde de frente: "sem crime, não dá; sem vítima, dá". A 2 vira o corpo (o que o jogo obriga) e a 3 o payoff; as 3 ficam para o "Testar e comparar" do Studio.
- YouTube: "Dá para zerar o GTA 6 sem cometer crime? #shorts" (48 caracteres).

## Etapas
- [x] Pauta: `pautas_do_dono.md` "ROTINA A … 07/12" (grade do lote, nº 2). `pauta_repetida.py "Dá para zerar o GTA 6 sem infringir nenhuma lei?"`: OK. Sem repetir perfil criminoso (02/12), 6 estrelas (30/11) nem despistar (07/12 21:30)
- [x] Checagem (checagem.md): KeenGamer, Gfinity, Player.One, Notebookcheck (2 matérias), OfZen, GamesRadar, Beebom, beatcopgame, Código Penal; cada afirmação em 2+ fontes; Rob Nelson e Polygon ditos "segundo". **APROVADO**. `conferir_fontes.py`: ok
- [x] Conformidade: sem arma, tiro, sangue ou violência; "sem tirar nenhuma vida" sem descrição; não ensina crime (a fala diz que roubar carro é crime); objetos genéricos (cela de desenho, cofre, cofrinho, martelo de juiz, viatura sem brasão)
- [x] Roteiro 8 blocos, 196 palavras; gancho 10 palavras ("Dá para zerar o GTA seis sem cometer nenhum crime?"); `conferir_gancho.py --serie games`: ok
- [x] Crítico de retenção (V33, nota 0–10): gancho 9 (pergunta do outlier + "não" seco), open loop 8 ("dá para chegar perto"), especificidade 8 (90+, Rob Nelson, Gabriel Harry, 45 h), ritmo 8, re-hooks 8 ("a resposta é não", "Mas aí vem a virada"), payoff 9 ("sem crime, não dá; sem vítima, dá"), CTA 8 → média 8,3; segue
- [x] Voz do dono (ElevenLabs eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, 1 geração, 1.276 créditos, flow 4hQodku1VTo2278amFmT) → narracao.mp3 (74,0 s; vídeo ≈ 78,1 s com o like) — NÃO regerar
- [x] palavras.py (195/196; corrigidas grafias pra→para, VI→seis, 90/45 por extenso, Robar, "em caro"→encaro, à Polygon) + alinhar.py → legendas.json (8 blocos, 6 não casadas interpoladas)
- [x] Cena tiktok-geopolitica/motor/cena_gta6_zerar_sem_crime.py (estilo C, Pixel, visual nível 2, 7 zonas; base cena_gta6_despistar_policia.py; cartoon.py intocado); tudo na janela 630–1590 da tela dividida. Abertura sem tela parada (Pixel acena, lâmpadas piscam, "?" surge em 0,15 s)
- [x] TELA DIVIDIDA: fundo_jogo.json (versao 4, layout dividida, 16 cortes "caber") só com prints OFICIAIS do pacote GTAVI_Screenshots.zip (rockstargames.com/VI/media), sem arma/tiro/sensual (recusados: Jason_Duval_07 e Jason_and_Lucia_06 por arma, Vice_City_06 por conteúdo sensual); `broll/jogo/fundo_zerar_v1.mp4` no Picsart (url_fundo)
- [x] grafismos.json: capa ZERAR O GTA 6 / SEM CRIME?, 6 rótulos, 15 pílulas (≤ 581 px), 2 linhas de fontes medidas (734 e 614 px, dentro dos 1080), CTA ENCARO / NUNCA, trilha "curioso"
- [x] Stills na nuvem (preview PCT=50, 12 tempos) → folha_contato.jpg 6x2 (em cima = fundo oficial no mesmo tempo + crédito; embaixo = recorte da cena + linha de fontes)
- [x] Render final SÓ no PC: render_fila/pendente/2026-12-07_gta6-zerar-sem-crime.json (vigia: `python3 ferramentas/vigiar_render.py 2026-12-07_gta6-zerar-sem-crime --post 2026-12-07T15:30`)
- [ ] QC do final.mp4 + `conferir_youtube.py`; agendar 07/12 15:30 (TikTok + YouTube + FB + IG, marca 8356514) + Kwai — NÃO agendado nesta sessão
- Defeitos menores (backlog): stills em 270x480 deixam textos 3D pequenos (no 1080 do PC devem ler bem); folha montada à mão (legenda/pílulas do compor não aparecem); cartão azul da zona do dinheiro encosta na linha de fontes; martelo de juiz pequeno na zona da lei

## Conferência do gestor de processos (07/12)
- Agendado no Metricool 8356514: post 456770388, post em 07/12 (fonte: `serie-games/historico.md`). Os itens `[ ]` acima ficaram abertos depois do agendamento.
- Hora do QC e do agendamento: sem registro. Saldo do ElevenLabs: sem registro (proposta G11/G12 em `docs/processos.md`).
