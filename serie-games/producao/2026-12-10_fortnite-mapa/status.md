# Status — 2026-12-10_fortnite-mapa (lote semanal 06/12, VÍDEO 10; post quinta 10/12 10:00 Cuiabá = 10/12 14:00 UTC; COM TikTok)

Prova da pauta (V36): grade do lote 06/12 (`serie-games/lote/2026-12-06.md`, nº 10, aprovada pelo dono: "Pode produzir os 19, com TikTok em todos"); tema perene de mecanismo/bastidores ("Por que ___?"), Fortnite está na lista de jogos da série.

## Título e capa (V34, ANTES do roteiro) — 3 opções
1. **Por que o Fortnite muda o mapa a cada temporada?** — capa: O MAPA MUDOU / DE NOVO? (1º quadro: Pixel espantado ao lado de uma ilha de brinquedo que afunda num redemoinho escuro, "?" surgindo)
2. **O Fortnite apagou o próprio mapa por quase 2 dias** — capa: O MAPA / SUMIU (1º quadro: ilha sendo puxada por um buraco negro de desenho)
3. **44 milhões de jogadores num dia por causa de um mapa velho** — capa: 44 MILHÕES / NUM DIA (1º quadro: ilha antiga voltando, contador subindo)
- **Escolhida: opção 1**, porque é a frase da grade e a pergunta que as pessoas buscam; o gancho usa o fato da opção 2 (o mapa sumiu por quase dois dias em 2019) e o payoff responde a promessa ("o mapa muda para o jogo nunca envelhecer"). A 3 vira a peça 3. As 3 ficam para o "Testar e comparar" do Studio.
- YouTube: "Por que o Fortnite muda o mapa a cada temporada? #shorts" (56 caracteres).

## Etapas
- [x] Pauta: grade do lote 06/12, nº 10. `pauta_repetida.py "Por que o Fortnite muda o mapa a cada temporada?"`: OK (nada parecido em 14 dias nem na fila). Tema mantido (não precisou de reserva)
- [x] Checagem (checagem.md): NPR, NBC News, Engadget, Wikipedia, GamesRadar, esports.gg, Game Developer, Fortune, Game Informer, TechRadar, GamesBeat, blog da Unreal Engine; cada afirmação em 2+ fontes. Fora: receita, preço do passe, estado atual dos capítulos (fontes divergem), Marshmello. **APROVADO**. `conferir_fontes.py`: ok
- [x] Conformidade: sem arma, tiro, sangue ou violência na fala e na cena; cena 3D só com objetos genéricos (ilhas de brinquedo, redemoinho, calendário, ampulheta, palco, plateia de bonequinhos, engrenagens, sol, moldura); nenhum personagem, ônibus, arma, logotipo ou arte do Fortnite. Passe de batalha citado de forma neutra (sem preço, sem chamada para comprar)
- [x] Roteiro 6 blocos, 193 palavras; gancho de 10 palavras ("Quase dois dias sem mapa: o Fortnite engoliu a própria ilha."); `conferir_gancho.py --serie games`: ok
- [x] Crítico de retenção (V33, nota 0–10): gancho 9 (número checado + fato estranho + pergunta da busca logo depois), open loop 8 ("o último quase ninguém vê"), especificidade 9 (36 h, 12,3 mi simultâneos, 44,7 mi num dia, UE 5.1), ritmo 8, re-hooks 8 (motivos 1–4 a cada ~12 s), payoff 8 ("nunca envelhecer" responde o título), CTA 8 (antiga x nova) → média 8,3; segue
- [x] Voz do dono (ElevenLabs eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, 1 geração, ~1.275 créditos, flow MQT5zNaG6rtPSHVE9aH7) → narracao.mp3 (72,4 s; vídeo ≈ 76,5 s com o like) — NÃO regerar
- [x] palavras.py (183/196, diferença = números escritos em algarismo pelo Whisper) + alinhar.py → legendas.json (6 blocos, 15 não casadas interpoladas). O Whisper ouviu "vê" como "ver" (~9,3 s); conferir no QC do final
- [x] Cena tiktok-geopolitica/motor/cena_fortnite_mapa.py (estilo C, Pixel, visual nível 2, 5 zonas; base cena_minecraft_mundos_infinitos.py; cartoon.py intocado). Abertura sem tela parada (Pixel em espanto e redemoinho nascendo em 0,05–0,1 s)
- [x] IMAGENS: **só o Pixel em tela inteira, SEM tela dividida e SEM fundo_jogo.json.** Motivo: (1) epicgames.com, fortnite.com e unrealengine.com respondem 403/desafio Cloudflare daqui, então não deu para baixar nem conferir na página de origem nenhuma imagem oficial (newsroom/imprensa) — e a regra é não usar fã nem YouTube; (2) a Fan Content Policy da Epic (legal.epicgames.com/epicgames/fan-art-policy, lida na íntegra) só libera conteúdo "não comercial", com exceção para vídeo monetizado com anúncios (1.4); o Kwai Shop e os posts com produto saem dessa exceção, então o uso da arte oficial não fica claro para o nosso caso. Sem montar_fundo_jogo.py e sem upload no Picsart (não há url_fundo). Na legenda do post vai o aviso pedido pela política (1.10) adaptado: marcas da Epic, vídeo não oficial e sem endosso
- [x] grafismos.json: capa O MAPA MUDOU / DE NOVO?, 4 rótulos, 16 pílulas, 5 linhas de fontes medidas (457 a 645 px, dentro dos 1080), CTA ANTIGA / NOVA, trilha "curioso"
- [x] Stills na nuvem (preview PCT=50, 12 tempos) → folha_contato.jpg 6x2 (quadro inteiro + capa, rótulo, pílula, legenda e fontes simulados)
- [x] Render final SÓ no PC: render_fila/pendente/2026-12-10_fortnite-mapa.json (vigia: `python3 ferramentas/vigiar_render.py 2026-12-10_fortnite-mapa --post 2026-12-10T10:00`)
- [ ] QC do final.mp4 + `conferir_youtube.py`; agendar 10/12 10:00 (TikTok + YouTube + FB + IG, marca 8356514) + Kwai — NÃO agendado nesta sessão
- Defeitos menores (backlog): em tela inteira a legenda (0,63) passa por cima da ilha/palmeira em alguns trechos (padrão do layout); o título 3D "MOTIVO X" repete o rótulo do compor; folha montada à mão (legenda/pílulas simuladas, CTA não desenhado); topo do quadro com muita parede lisa (tem frisos e painéis, não é faixa única)

## Conferência do gestor de processos (07/12)
- Agendado no Metricool 8356514: post 457036902, post em 10/12 (fonte: `serie-games/historico.md`). Os itens `[ ]` acima ficaram abertos depois do agendamento.
- Hora do QC e do agendamento: sem registro. Saldo do ElevenLabs: sem registro (proposta G11/G12 em `docs/processos.md`).
