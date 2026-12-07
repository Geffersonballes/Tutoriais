# Status — 2026-12-13_roblox-criadores (lote semanal 06/12, VÍDEO 19; post domingo 13/12 10:00 Cuiabá = 13/12 14:00 UTC; COM TikTok)

Prova da pauta (V36): grade do lote 06/12 (`serie-games/lote/2026-12-06.md`, nº 19, aprovada pelo dono: "Pode produzir os 19, com TikTok em todos"); tema perene de mecanismo/economia ("Como ___?"), Roblox está na lista de jogos da série.

## Título e capa (V34, ANTES do roteiro) — 3 opções
1. **Como o Roblox paga quem cria jogos?** — capa: QUANTO VALE / 1 ROBUX? (1º quadro: Pixel espantado ao lado de uma pilha de moedas genéricas que sobe, cifrão girando)
2. **O Roblox pagou 1,5 bilhão de dólares a criadores** — capa: 1,5 BILHÃO / EM 2025 (1º quadro: barra de dinheiro enchendo até o teto)
3. **30 mil Robux viram só 114 dólares** — capa: 30 MIL = / US$ 114 (1º quadro: balança com moedas de um lado e uma nota do outro)
- **Escolhida: opção 1**, porque é a frase da grade e a pergunta que as pessoas buscam; o gancho usa o número da opção 2 (1,5 bilhão em 2025, 10-K da Roblox) e o payoff responde a promessa (o caminho Robux → engajamento → DevEx → a conta de quanto fica com quem). A 3 vira o passo 3. As 3 ficam para o "Testar e comparar" do Studio.
- YouTube: "Como o Roblox paga quem cria jogos? #shorts" (43 caracteres).

## Etapas
- [x] Pauta: grade do lote 06/12, nº 19. `pauta_repetida.py "Como o Roblox paga quem cria jogos?"`: OK (nada parecido em 14 dias nem na fila). Tema mantido (não precisou de reserva)
- [x] Checagem (checagem.md): Roblox 10-K 2025 (SEC), Roblox Creator Hub (docs de DevEx, Creator Rewards, Engagement-Based Payouts, monetização), Roblox Newsroom (09/2026 e 12/2025), GamesBeat, Tubefilter, DevForum, Statista, Tech Insider; cada afirmação em 2+ fontes; a mediana de ~US$ 1.500 é fonte única e vai "segundo a Roblox". **APROVADO**. `conferir_fontes.py`: ok
- [x] Conformidade: sem arma, violência ou aposta; cena 3D só com objetos genéricos (moedas lisas, notas sem país, console/monitor sem marca, cofrinho, balança, pizza, servidor, coroa, relógio, calendário); nenhum avatar, logotipo, ícone de moeda ou arte do Roblox. **Sem incentivo a criança gastar** (a compra aparece só como receita do criador; sem preço de pacote nem chamada para comprar; legenda: menor só gasta com permissão dos pais) e **sem promessa de ganho fácil** (fala "não é dinheiro fácil", 13+, mínimo de 30 mil Robux, mediana ~US$ 1.500/ano)
- [x] Roteiro 6 blocos, 197 palavras; gancho de 12 palavras ("Um vírgula cinco bilhão de dólares para quem cria jogos no Roblox."); `conferir_gancho.py --serie games`: ok (1ª versão tinha 249 palavras → cortada)
- [x] Crítico de retenção (V33, nota 0–10): gancho 9 (número oficial grande + nome do jogo), open loop 8 ("o último quase ninguém conta"), especificidade 9 (70/30, 5 Robux/10 min, 30 mil = US$ 114, 6,8 bi, 22%, US$ 1.500), ritmo 8, re-hooks 8 (passos 1–4 a cada ~10 s), payoff 8 ("é trabalho, não dinheiro fácil" fecha o caminho do dinheiro), CTA 8 (sim/não) → média 8,3; segue
- [x] Voz do dono (ElevenLabs eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, 1 geração, ~1.290 créditos, flow RNp9VyZnufFANiNDKmg1) → narracao.mp3 (69,1 s; vídeo ≈ 73,5 s com o like) — NÃO regerar
- [x] palavras.py (171/197, diferença = números em algarismo pelo Whisper) + alinhar.py → legendas.json (6 blocos, 26 não casadas interpoladas). O Whisper ouviu "Dá para" como "Dá pra"; conferir no QC do final
- [x] Cena tiktok-geopolitica/motor/cena_roblox_criadores.py (estilo C, Pixel, visual nível 2, 5 zonas; base cena_fortnite_mapa.py; cartoon.py intocado). Abertura sem tela parada (Pixel em espanto, moedas e barra subindo desde 0,03 s)
- [x] IMAGENS: **só o Pixel em tela inteira, SEM tela dividida e SEM fundo_jogo.json**, no padrão do vídeo do Fortnite (pedido do dono para este vídeo). Sem montar_fundo_jogo.py e sem upload no Picsart. Na legenda do post vai o aviso: Roblox e Robux são marcas da Roblox Corporation; vídeo não oficial e sem endosso
- [x] grafismos.json: capa QUANTO VALE / 1 ROBUX?, 4 rótulos, 16 pílulas (438 a 566 px; a do passo 3 responde a capa: "1 ROBUX = US$ 0,0038 · 30 MIL = US$ 114"), 5 linhas de fontes medidas em Montserrat 26 (447 a 656 px, dentro dos 1080), CTA SIM / NÃO, trilha "curioso"
- [x] Stills na nuvem (preview PCT=50, 12 tempos: 0,6 a 66,5 s) → folha_contato.jpg 6x2 (quadro inteiro + capa, rótulo, pílula, legenda e fontes simulados)
- [x] Render final SÓ no PC: render_fila/pendente/2026-12-13_roblox-criadores.json (vigia: `python3 ferramentas/vigiar_render.py 2026-12-13_roblox-criadores --post 2026-12-13T10:00`)
- [ ] QC do final.mp4 + `conferir_youtube.py`; agendar 13/12 10:00 (TikTok + YouTube + FB + IG, marca 8356514) + Kwai — NÃO agendado nesta sessão
- Defeitos menores (backlog): na balança do passo 3 a pilha de moedas do prato esquerdo quase não aparece (só o prato); o 3D "CRIADOR 70%" e "ROBLOX 30%" trocam no mesmo lugar e no quadro da troca ficam sobrepostos por ~0,3 s; o título 3D "PASSO X" repete o rótulo do compor (padrão do Fortnite); folha montada à mão (legenda/pílulas simuladas, CTA não desenhado); a fala do engajamento simplifica a regra dos "3 primeiros jogos do dia" (detalhe completo na legenda do post)

## Conferência do gestor de processos (07/12)
- Agendado no Metricool 8356514: post 457262294, post em 13/12 (fonte: `serie-games/historico.md`). Os itens `[ ]` acima ficaram abertos depois do agendamento.
- Hora do QC e do agendamento: sem registro. Saldo do ElevenLabs: sem registro (proposta G11/G12 em `docs/processos.md`).
