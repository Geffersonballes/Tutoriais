# Status — 2026-12-13_preco-jogo (lote semanal 06/12, VÍDEO 20; post domingo 13/12 15:30 Cuiabá = 13/12 19:30 UTC; COM TikTok)

Prova da pauta (V36): grade do lote 06/12 (`serie-games/lote/2026-12-06.md`, nº 20, aprovada pelo dono: "Pode produzir os 19, com TikTok em todos"); tema perene de economia/mecanismo ("Por que ___?"), preço de jogo é dúvida de busca constante no Brasil.

## Título e capa (V34, ANTES do roteiro) — 3 opções
1. **Por que um jogo novo custa R$ 350 no Brasil?** — capa: R$ 350 / POR QUÊ? (1º quadro: Pixel espantado ao lado de uma caixa de jogo genérica com etiqueta de preço que sobe, moedas caindo)
2. **70 dólares lá fora, R$ 400 aqui: a conta do jogo** — capa: US$ 70 = / R$ 400? (1º quadro: balança com nota verde de um lado e pilha de moedas do outro)
3. **Para onde vai o dinheiro do seu jogo?** — capa: QUEM FICA / COM O QUÊ? (1º quadro: pizza de fatias coloridas com a caixa do jogo no meio)
- **Escolhida: opção 1**, porque é a frase da grade e a pergunta que as pessoas buscam; o gancho mostra os dois preços checados (R$ 349,90, padrão desde o PS5, e R$ 399,90, dos jogos da Sony desde out/2025) e o payoff responde a promessa (dólar + tabela regional + imposto + loja). A 2 vira a peça 1 (a conversão) e a 3 vira a peça 4 (a divisão). As 3 ficam para o "Testar e comparar" do Studio.
- YouTube: "Por que um jogo novo custa R$ 350 no Brasil? #shorts" (52 caracteres).

## Etapas
- [x] Pauta: grade do lote 06/12, nº 20. `pauta_repetida.py "Por que um jogo novo custa R$ 350 no Brasil?"`: OK (nada parecido em 14 dias nem na fila). Tema mantido (não precisou de reserva)
- [x] Checagem (checagem.md): Canaltech, O Povo, Tecnoblog, Pushsquare, VGC, Fortune, TweakTown, Digital Trends, Banco Central (PTAX), Jornal do Comércio, Steamworks, Critical Hits, TecMundo, Numerando, PC Gamer, Wccftech; cada afirmação em 2+ fontes; contas (US$ 70 × 5,69 ≈ R$ 398; R$ 349,90 ÷ 5,69 ≈ US$ 61) marcadas como cálculo. Fora: carga tributária total (fontes divergem de 28% a 72%), taxa das lojas de console, preço do GTA 6 no Brasil. **APROVADO**. `conferir_fontes.py`: ok
- [x] Conformidade: sem arma, violência, aposta ou loot box; **sem pirataria** (CTA "lançamento ou promoção"; legenda: "promoção é o jeito legal de pagar menos"; Kwai sem key/código); cena 3D só com objetos genéricos (caixa de jogo sem nome nem arte, disco liso, etiquetas, notas sem país, moedas lisas, balança, globo, quadro, carimbos II/IPI/ICMS, mapa de blocos, fábrica/caminhão/depósito/loja de brinquedo, pizzas, prédio "EDITORA", monitores, megafone); nenhuma capa, logotipo, console de marca ou arte de jogo. Marcas citadas só como fato
- [x] Roteiro 6 blocos, 199 palavras; gancho de 6 palavras ("Jogo novo: trezentos e cinquenta reais."); `conferir_gancho.py --serie games`: ok (1ª versão tinha 209 palavras → cortada)
- [x] Crítico de retenção (V33, nota 0–10): gancho 9 (dois preços checados em 3 s + pergunta), open loop 8 ("a última quase ninguém vê"), especificidade 9 (US$ 70/80, R$ 5,70, R$ 399, US$ 61, out/2025, 25%, 30%, 12%), ritmo 8, re-hooks 8 (peças 1–4 a cada ~12 s), payoff 8 ("dólar, tabela, imposto e loja" responde o título), CTA 8 (lançamento x promoção) → média 8,3; segue
- [x] Voz do dono (ElevenLabs eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, 1 geração, ~1.353 créditos, flow NoL8cowi97OfKQLJxJKR) → narracao.mp3 (76,9 s; vídeo ≈ 81 s com o like) — NÃO regerar
- [x] palavras.py (193/199) + alinhar.py → legendas.json (6 blocos, 28 não casadas interpoladas). O Whisper ouviu "o preço um preço regional" (~24,6 s; a voz pode ter repetido "preço") e "Compre" no CTA; conferir no QC do final
- [x] Cena tiktok-geopolitica/motor/cena_preco_jogo.py (estilo C, Pixel, visual nível 2, 5 zonas; base cena_roblox_criadores.py; cartoon.py intocado). Abertura sem tela parada (Pixel em espanto, caixa e moedas caindo desde 0,03 s). Textos 3D em vermelho trocados por branco/amarelo nas paredes roxa/azul (contraste)
- [x] IMAGENS: **só o Pixel em tela inteira, SEM tela dividida e SEM fundo_jogo.json**, no padrão do vídeo do Fortnite (pedido do dono para este vídeo). Sem montar_fundo_jogo.py e sem upload no Picsart. Na legenda do post vai o aviso de marcas (PlayStation, Steam, Epic) sem endosso
- [x] grafismos.json: capa R$ 350 / POR QUÊ?, 4 rótulos, 18 pílulas (168 a 612 px), 5 linhas de fontes medidas em Montserrat 26 (493 a 745 px, dentro dos 1080), CTA LANÇAMENTO / PROMOÇÃO, trilha "curioso"
- [x] Stills na nuvem (preview PCT=50, 12 tempos: 0,6 a 73,5 s) → folha_contato.jpg 6x2 (quadro inteiro + capa, rótulo, pílula, legenda e fontes simulados)
- [x] Render final SÓ no PC: render_fila/pendente/2026-12-13_preco-jogo.json (vigia: `python3 ferramentas/vigiar_render.py 2026-12-13_preco-jogo --post 2026-12-13T15:30`)
- [ ] QC do final.mp4 + `conferir_youtube.py`; agendar 13/12 15:30 (TikTok + YouTube + FB + IG, marca 8356514) + Kwai — NÃO agendado nesta sessão
- Defeitos menores (backlog): vídeo ≈ 81 s com o like (narração 76,9 s, um pouco acima dos 80 s); possível "preço" repetido na voz (~24,6 s); rótulos longos ("PEÇA 2: O PREÇO REGIONAL", "PEÇA 4: QUEM FICA COM O QUÊ") passam da largura na simulação da folha (mesmo padrão do Roblox; conferir no compor); a balança do bloco 1 fica pequena no quadro; o título 3D "PEÇA X" repete o rótulo do compor (padrão do Fortnite); folha montada à mão (legenda/pílulas simuladas, CTA não desenhado); o câmbio da fala ("perto de cinco e setenta") é de 04/12 e pode mudar até o post

## Conferência do gestor de processos (07/12)
- Agendado no Metricool 8356514: post 457497468, post em 13/12 (fonte: `serie-games/historico.md`). Os itens `[ ]` acima ficaram abertos depois do agendamento.
- Hora do QC e do agendamento: sem registro. Saldo do ElevenLabs: sem registro (proposta G11/G12 em `docs/processos.md`).
