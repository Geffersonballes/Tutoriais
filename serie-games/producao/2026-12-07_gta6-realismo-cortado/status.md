# Status — 2026-12-07_gta6-realismo-cortado (EXTRA de notícia de 07/12; post HOJE 07/12 17:00 Cuiabá = 21:00 UTC; COM TikTok)

Prova da pauta (V36): notícia quente (Washington Post 03/12; GamesRadar 04/12; Notebookcheck e MobiDevices 07/12), pedido direto do dono nesta conversa ("Pode produzir.", 07/12). Pico de notícia, horário livre (17:00 fica a 1 h+ dos fixos 15:30 e 18:00 dos cortes).

## Título e capa (V34, ANTES do roteiro) — 3 opções
1. **O que a Rockstar tirou do GTA 6 de propósito?** — capa: SEM BANHEIRO / SEM CAIXA? (1º quadro: letreiro oficial de Vice City em cima; Pixel acenando ao lado de um vaso e de uma registradora de desenho que levam um X)
2. **O teste que decide o que entra no GTA 6** — capa: SAI OU FICA? (1º quadro: Pixel com a balança)
3. **Por que no GTA 6 você não paga no caixa?** — capa: CAIXA? CHATO (1º quadro: registradora com "Zzz")
- **Escolhida: opção 1, com a capa SEM BANHEIRO / SEM CAIXA?**, porque é a pauta do dono, nomeia as 2 coisas cortadas (checadas) e a pergunta "por quê" é respondida pelo teste. A 2 e a 3 ficam para o "Testar e comparar" do Studio.
- YouTube: "O que a Rockstar tirou do GTA 6 de propósito? #shorts" (53 caracteres).
- Ângulo peça por peça: o "teste" da Rockstar (o que sai: banheiro e caixa; o que fica: banho juntos → relação, lixo → reputação).

## Etapas
- [x] Pauta: pedido do dono. `pauta_repetida.py "O que a Rockstar tirou do GTA 6 de propósito: realismo cortado, banheiro e caixa da loja"`: só aviso por palavra ("gta6", "rockstar"; "caixa" = caixa do jogo sem disco, 27/11) → tema novo, APROVADO
- [x] Checagem (checagem.md): GamesRadar (04/12), Notebookcheck (07/12), MobiDevices (07/12), LavX News; cada afirmação em 2+ fontes; a página da Post não abriu daqui (checagem de segurança limitada). Fora: academia/café (só GamesRadar), mesinha de revista (só MobiDevices), medidor de 4 níveis (Yahoo, não aberto). **APROVADO**
- [x] Conformidade: sem arma, droga, bebida, nudez ou sensual; banho só como ícone (ducha com gotas, coração que sobe, medidor) ao lado de 2 bonecos genéricos vestidos; objetos genéricos sem marca
- [x] Roteiro 8 blocos, 184 palavras; gancho 11 palavras com número checado; `conferir_gancho.py --serie games`: ok
- [x] Crítico de retenção (V33, nota 0–10): gancho 8 ("duas coisas tiradas de propósito" + "por quê?"), open loop 8 ("tem um teste", "a última peça surpreende"), especificidade 8 (Rob Nelson, Washington Post, banheiro, caixa, citações literais, banho/relação, lixo/reputação), ritmo 8, re-hooks 8 (blocos de 5–10 s, "Mas aí vem a virada", "a última peça"), payoff 8 ("o tédio sai e fica o que mexe com os personagens"), CTA 8 (SIM x NÃO) → média 8,0; segue
- [x] Voz do dono (ElevenLabs eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, 1 geração, 1.218 créditos, flow oHdkS5WIUEI8oR1toJU6) → narracao.mp3 (64,2 s; vídeo ≈ 68,6 s com o like) — NÃO regerar. Saldo antes (account_get_usage, 07/12 13:49 UTC): 23.460 créditos → depois ≈ 22.242
- [x] palavras.py ("6." do 1º segundo virou "GTA seis:", "6," → "seis,", "Tenham" → "Tem", "ver" → "vê" no palavras.json) + alinhar.py → legendas.json (8 blocos, 3 não casadas)
- [x] Cena tiktok-geopolitica/motor/cena_gta6_realismo.py (estilo C, Pixel, visual nível 2, 7 zonas; helpers de cena_gta6_tatica.py; cartoon.py intocado); objetos perto do Pixel e baixos para a faixa 65/35; sem título nem frase em 3D (`conferir_texto3d.py`: OK; só "?" e "Zzz")
- [x] TELA DIVIDIDA 65/35: fundo_jogo.json (versao 4, layout dividida, proporcao_topo 0.65, tamanho 1080x1248, 13 cortes "caber" escala 1.7, cena_y_centro 1400) só com prints OFICIAIS do GTAVI_Screenshots.zip (os mesmos já conferidos no 2026-12-13_gta6-tatica); `broll/jogo/fundo_realismo_v1.mp4` no Picsart (url_fundo)
- [x] grafismos.json: capa SEM BANHEIRO / SEM CAIXA?, 6 rótulos, 6 pílulas (nenhuma no trecho de cartão), 4 cartões (janela Washington Post; lista SAIU DO GTA 6; fluxo O TESTE DA ROCKSTAR; lista FICOU NO GTA 6), destaques banheiro/caixa/reputação, 7 linhas de fontes, CTA SIM / NÃO, trilha "curioso". `conferir_fontes.py`: ok
- [x] Stills na nuvem (preview PCT=50, 12 tempos) → folha_contato.jpg 6x2 (compor.py com os stills)
- [x] Render final SÓ no PC: render_fila/pendente/2026-12-07_gta6-realismo-cortado.json (vigia: `python3 ferramentas/vigiar_render.py 2026-12-07_gta6-realismo-cortado --post 2026-12-07T17:00`)
- [x] QC do final.mp4 + `conferir_youtube.py`; agendar 07/12 17:00 (TikTok + YouTube + FB + IG, marca 8356514) + Kwai — com a sessão principal (agendado (post 457938976))
- Defeitos menores (backlog): no cartão "FICOU NO GTA 6" a 1ª linha só aparece no "medidor" (~1 s de cartão vazio); a bola de lixo começa atrás do Pixel; os pedestais do CTA ficam vazios até o "sim"/"não"; folha montada com os stills (legenda e cartões aproximados)

## Agendamento (fechar_status.py)
- post 457938976 | data do post 2026-12-07T17:00 (Cuiabá) | agendado em 2026-12-07 15:33 UTC | marca 8356514 | redes: tiktok, youtube, facebook, instagram | flags de IA: isAigc, isAiGeneratedContent, isAiGenerated
