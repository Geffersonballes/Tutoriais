# Status — 2026-12-11_gta6-celular (lote semanal 06/12, VÍDEO 14; post sexta 11/12 15:30 Cuiabá = 11/12 19:30 UTC; COM TikTok)

Prova da pauta (V36): tema perene da grade do lote 06/12 (nº 14, aprovado pelo dono: "Pode produzir os 19, com TikTok em todos"); "como funciona" de mecânica do GTA 6 (lançado em 19/11/2026), com guias do celular saindo toda semana (xboxplay 20/11, Beebom e OfZen 22/11, Gfinity 27/11, AllThings.How).

## Título e capa (V34, ANTES do roteiro) — 3 opções
1. **Como funciona o celular do GTA 6?** — capa: O CELULAR / DO GTA 6 (1º quadro: Pixel segurando um celular gigante, ícones de app saltando da tela)
2. **Por que você não pode postar no GTA 6?** — capa: PROIBIDO / POSTAR? (1º quadro: celular com botão "postar" riscado e coraçõezinhos voando)
3. **Cadê o GPS do celular do GTA 6?** — capa: CADÊ O / GPS? (1º quadro: Pixel procurando com lupa entre celular e mapa)
- **Escolhida: opção 1**, porque é a frase de busca do tema da grade ("celular", "GTA 6") e o vídeo responde em 4 peças (câmera, mensagens, o que desbloqueia, GPS) + virada (não pausa o jogo e a rede social é só para ver). A 2 vira o loop do gancho ("na rede social dele você não pode postar") e o payoff (fugitivos); a 3 vira a "pegadinha" da peça 4. As 3 ficam para o "Testar e comparar" do Studio.
- YouTube: "Como funciona o celular do GTA 6? #shorts" (41 caracteres).
- Ângulo: o celular como FERRAMENTA do jogo (câmera, WhatUp, apps que chegam com a história, GPS, Snapmatic). NÃO repete os cheats de 05/12 (celular para digitar códigos): aqui não há código, cheat, sequência de botões nem o "direcional para cima".

## Etapas
- [x] Pauta: grade do lote 06/12, nº 14. `pauta_repetida.py "Como funciona o celular do GTA 6?"`: OK (nada parecido nos últimos 14 dias nem na fila). Cheats (05/12) conferidos à mão: lá o celular é só para digitar códigos; aqui não entra código, cheat nem botão de abrir → tema APROVADO, sem troca pelo reserva
- [x] Checagem (checagem.md): Beebom, OfZen and Computing, xboxplay.games, Gfinity Esports, AllThings.How (+ guias de waypoint da Beebom e da OfZen); cada afirmação em 2+ fontes. Fora: total exato de apps (13/14/16, vai "mais de dez"), pose/filtro na selfie, coordenada no WhatUp e destino do RydeMe (fonte única), post que abre missão, WAiNK/Cop Scanner/Key Cloner (crime), app de namoro. **APROVADO**. `conferir_fontes.py`: ok
- [x] Conformidade: sem arma, tiro, sangue, droga nem conteúdo sensual; nenhum app de roubo; objetos genéricos (celular sem marca com ícones lisos, câmera, molduras, balões, coração, cofrinho, carrinhos, casinha, mapa com linha rosa, pino, relógio, olho)
- [x] Roteiro 7 blocos, 200 palavras; gancho 10 palavras com número checado ("No GTA seis, o celular tem mais de dez apps."); `conferir_gancho.py --serie games`: ok (a 1ª versão tinha 208 palavras e foi cortada)
- [x] Crítico de retenção (V33, nota 0–10): gancho 8 ("+10 apps" + loop "não pode postar nada"), open loop 8 (fechado no payoff "são fugitivos"/"menos para se exibir"), especificidade 8 (frente e trás, WhatUp, Lucia, banco/carona/entrega/garagem, linha rosa, Snapmatic), ritmo 8, re-hooks 8 ("E com a Lucia, ele pesa", "e até um de imóveis", "Pegadinha", "Mas aí vem a virada"), payoff 8, CTA 9 (SELFIE x MENSAGEM) → média 8,1; segue
- [x] Voz do dono (ElevenLabs eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, 1 geração, 1.273 créditos, flow PyN9PEIbSFYcKqBO1OWR) → narracao.mp3 (72,2 s; vídeo ≈ 76,5 s com o like) — NÃO regerar. Voz limpa, sem palavra trocada
- [x] palavras.py (Whisper: "Carona"→"carona", "SnapMatic"→"Snapmatic", "Lúcia"→"Lucia", "mini -mapa"→"minimapa" corrigidos no palavras.json) + alinhar.py → legendas.json (7 blocos, 8 não casadas, pontuação)
- [x] Cena tiktok-geopolitica/motor/cena_gta6_celular.py (estilo C, Pixel, visual nível 2, 6 zonas; base cena_gta6_radios.py; cartoon.py intocado); tudo na janela 630–1590. Abertura sem tela parada (celular, ícones saltando e "+10 APPS" em 0,05–0,7 s)
- [x] TELA DIVIDIDA: fundo_jogo.json (versao 4, layout dividida, 19 cortes "caber") só com prints OFICIAIS do pacote GTAVI_Screenshots.zip (rockstargames.com/VI/media), sem arma, droga ou conteúdo sensual (recusados no `_sobre`); `broll/jogo/fundo_celular_v1.mp4` no Picsart (url_fundo)
- [x] grafismos.json: capa O CELULAR / DO GTA 6, 5 rótulos, 13 pílulas, 2 linhas de fontes curtas na metade de cima, logo acima do crédito (`posicoes.fontes` 0.405), longe do Pixel. CTA SELFIE / MENSAGEM, trilha "curioso"
- [x] Stills na nuvem (preview PCT=50, 12 tempos) → folha_contato.jpg 6x2 (em cima = fundo oficial no mesmo tempo + rótulo/pílula + fontes + crédito + legenda; embaixo = recorte da cena)
- [x] Render final SÓ no PC: render_fila/pendente/2026-12-11_gta6-celular.json (vigia: `python3 ferramentas/vigiar_render.py 2026-12-11_gta6-celular --post 2026-12-11T15:30`)
- [ ] QC do final.mp4 + `conferir_youtube.py`; agendar 11/12 15:30 (TikTok + YouTube + FB + IG, marca 8356514) + Kwai — NÃO agendado nesta sessão
- Defeitos menores (backlog): stills em 270x480 deixam os textos 3D pequenos; folha montada à mão (sem a capa e sem a troca de número por dígito); a seta vermelha "piora" (seta3d virada) lê como um borrão vermelho ao lado do coração; o coração não "racha", só cai e gira

## Conferência do gestor de processos (07/12)
- Agendado no Metricool 8356514: post 457169433, post em 11/12 (fonte: `serie-games/historico.md`). Os itens `[ ]` acima ficaram abertos depois do agendamento.
- Hora do QC e do agendamento: sem registro. Saldo do ElevenLabs: sem registro (proposta G11/G12 em `docs/processos.md`).
