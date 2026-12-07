# Status — 2026-12-08_gta6-keys-reais (lote semanal 06/12, VÍDEO 5; post terça 08/12 15:30 Cuiabá = 08/12 19:30 UTC; COM TikTok)

Prova da pauta (V36): pauta do dono (`pautas_do_dono.md`, "LOTE DE 06/12": "coloca esses dois no lote de amanhã") com o outlier do radar viral de 05/12 (Any Austin "Por que Key Lento parece tão real?", 3,7 mi em 4 dias, nota 8); tema perene (bastidores/tecnologia do mapa). Do viral, só o tema.

## Título e capa (V34, ANTES do roteiro) — 3 opções
1. **Por que as Keys do GTA 6 parecem tão reais?** — capa: AS KEYS DO GTA 6 / PARECEM REAIS? (1º quadro: Pixel acenando numa ilha de desenho com palmeira e ponte, "?" surgindo)
2. **A ilha do GTA 6 com nome de música lenta** — capa: KEY LENTO / = KEY LARGO? (1º quadro: placa de estrada "KEY LENTO" e notas musicais)
3. **A Rockstar nem quis o GTA 6 realista** — capa: NEM ERA / PARA SER REAL (1º quadro: lupa sobre uma ilha de desenho)
- **Escolhida: opção 1**, porque é a pergunta da pauta do dono e do outlier (frase buscada) e o vídeo responde em 4 peças (lugar, viagem, luz, segredo). A 2 vira a peça 1 e a 3 o payoff; as 3 ficam para o "Testar e comparar" do Studio.
- YouTube: "Por que as Keys do GTA 6 parecem tão reais? #shorts" (51 caracteres).

## Etapas
- [x] Pauta: `pautas_do_dono.md` "LOTE DE 06/12" (grade do lote, nº 5). `pauta_repetida.py "Por que as Keys do GTA 6 parecem tão reais?"`: OK. Sem repetir "Detalhes" (05/12: areia, clima, vento, suor, som) nem a água (nº 12, 10/12)
- [x] Checagem (checagem.md): TechWiser, GTA Intel, PC Gamer, gta.wiki, OP.GG, Wikipedia (Andamento), GamingBolt, Dexerto, GTA BOOM (IGN), LibertyCity/Rockstar Intel/KitGuru (Digital Foundry), Beebom, Critical Hits; cada afirmação em 2+ fontes; Garbut, IGN, Digital Foundry e Rob Nelson ditos "segundo". Escaneamento, vegetação e Seven Mile Bridge saíram (sem 2 fontes). **APROVADO**. `conferir_fontes.py`: ok
- [x] Conformidade: sem arma, tiro, sangue ou violência; nada de contrabando/crime; objetos genéricos (ilhas de desenho, palmeira, ponte, placa verde sem marca, carrinho, helicóptero de brinquedo, câmera, sol, lupa, moldura, notas musicais)
- [x] Roteiro 6 blocos, 193 palavras; gancho 9 palavras ("Por que as Keys do GTA seis parecem tão reais?"); `conferir_gancho.py --serie games`: ok
- [x] Crítico de retenção (V33, nota 0–10): gancho 9 (pergunta da pauta/outlier + "não é mágica"), open loop 8 ("a última vira o jogo"), especificidade 8 (Key Lento/Key Largo, Garbut, IGN, Digital Foundry, Rob Nelson), ritmo 8, re-hooks 8 (peças 1–4 a cada ~12 s), payoff 8 ("não é cópia"), CTA 8 → média 8,1; segue
- [x] Voz do dono (ElevenLabs eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, 1 geração, ~1.199 créditos, flow BuAktq4WOlPrbjZrbYov) → narracao.mp3 (67,6 s; vídeo ≈ 71,9 s com o like) — NÃO regerar
- [x] palavras.py (197/193) + alinhar.py → legendas.json (6 blocos, 6 não casadas interpoladas). O Whisper ouviu "não não" em ~53,4 s ("o jogo não é totalmente realista"): possível repetição na voz; conferir no QC do final
- [x] Cena tiktok-geopolitica/motor/cena_gta6_keys_reais.py (estilo C, Pixel, visual nível 2, 5 zonas; base cena_gta6_zerar_sem_crime.py; cartoon.py intocado); tudo na janela 630–1590 da tela dividida. Abertura sem tela parada (Pixel acena, ilha/ponte surgem e "?" em 0,15 s). Placas, notas, câmera, lupa e quadro acima/abaixo da linha de fontes (nada encosta nela)
- [x] TELA DIVIDIDA: fundo_jogo.json (versao 4, layout dividida, 14 cortes "caber", 13 prints) só com prints OFICIAIS do pacote GTAVI_Screenshots.zip (rockstargames.com/VI/media), sem arma/tiro/sensual (recusados: Grassrivers_01/06/07/08 por arma, Grassrivers_03 por objeto duvidoso na mão, Leonida_Keys_05 por conteúdo sensual, Leonida_Keys_03 por bêbado em primeiro plano, Grassrivers_04 por perseguição); `broll/jogo/fundo_keys_v1.mp4` no Picsart (url_fundo)
- [x] grafismos.json: capa AS KEYS DO GTA 6 / PARECEM REAIS?, 4 rótulos, 14 pílulas, 4 linhas de fontes medidas (587 a 817 px, dentro dos 1080), CTA SIM / NÃO, trilha "curioso"
- [x] Stills na nuvem (preview PCT=50, 12 tempos) → folha_contato.jpg 6x2 (em cima = fundo oficial no mesmo tempo + crédito; embaixo = recorte da cena + linha de fontes)
- [x] Render final SÓ no PC: render_fila/pendente/2026-12-08_gta6-keys-reais.json (vigia: `python3 ferramentas/vigiar_render.py 2026-12-08_gta6-keys-reais --post 2026-12-08T15:30`)
- [ ] QC do final.mp4 + `conferir_youtube.py`; agendar 08/12 15:30 (TikTok + YouTube + FB + IG, marca 8356514) + Kwai — NÃO agendado nesta sessão
- Defeitos menores (backlog): stills em 270x480 deixam textos 3D pequenos ("PARECEM REAIS?" e "NÃO É TOTALMENTE REAL" finos; no 1080 do PC devem ler bem); folha montada à mão (legenda/pílulas do compor não aparecem); possível "não não" na voz em ~53,4 s; palmeiras cruzam a linha de fontes (não são cartões)

## Conferência do gestor de processos (07/12)
- Agendado no Metricool 8356514: post 456874782, post em 08/12 (fonte: `serie-games/historico.md`). Os itens `[ ]` acima ficaram abertos depois do agendamento.
- Hora do QC e do agendamento: sem registro. Saldo do ElevenLabs: sem registro (proposta G11/G12 em `docs/processos.md`).
