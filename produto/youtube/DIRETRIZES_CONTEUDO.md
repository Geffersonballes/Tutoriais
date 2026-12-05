# Diretrizes de conteúdo do YouTube (V36, dono 05/12/2026)

Vale para toda ideia, título, capa, roteiro e orientação de produção para o YouTube do canal Peça por Peça:
longos (cortes da Kick e explicados), Shorts de games e Shorts de cortes do Gaules.
Quem cumpre: a sessão do YouTube, a sessão principal (games) e os agentes que geram pauta, título, capa ou roteiro.
Entregue sempre pronto para gravar ou produzir, sem teoria.

**Nicho do canal:** games (GTA 6 na frente) e guerra/geopolítica explicada "peça por peça" (guerra pausada desde
04/12, V34). Formatos: longos de cortes das lives da Kick, longos explicados, Shorts de games em 3D e Shorts de cortes
do Gaules.

Trava objetiva: `python3 ferramentas/conferir_youtube.py --titulo "<título>" [--video <arquivo.mp4>] [--short]`.
Ela confere o que dá para medir (título, silêncio e tela preta no começo e no fim). O resto é conferido por quem
produz e anotado no `status.md` ou no `LEIA.md` da pasta.

## 1. Demanda e coerência de nicho (sem chute nem desvio)
Pauta com prova de interesse, sempre dentro do nicho.
Como conferir:
- O tema tem prova: TOP do `radar_viral/<data>.md` com nota de outlier (≥ 5x é o ideal), busca em alta ou viral do
  nicho. Anote a prova em 1 linha ("radar 05/12, outlier 7x").
- Está no nicho (games ou guerra explicada) e traz de volta o mesmo espectador. Hype fora do nicho (celebridade,
  futebol de clube, política partidária) fica fora.
- Misture pico do momento com tema perene (que segue dando view depois de 48 h). A frase da promessa fala do
  resultado em palavras simples, sem exigir termo técnico ("por que o GTA 6 atrasou", não "pipeline de QA").

## 2. Embalagem: título + capa = uma promessa só
Em 2 segundos a pessoa entende o tema, para quem é e o que ganha.
Como conferir:
- Título ≤ 100 caracteres (o YouTube recusa maior; nos Shorts, ≤ 70 para não cortar), com o tema na frente.
  Texto da capa ≤ 4 palavras, que **completa** o título (não repete), com contraste forte e 1 foco só.
- Entregue **2 a 3 variações** de título e de capa prontas para o teste A/B (`GUIA_STUDIO.md`, seção 8, "Testar e
  comparar"; a API do Metricool não faz o teste). Agende a opção 1; anote as outras no `status.md`/`LEIA.md`.
- Estrutura modelada de virais, texto e capa originais. Nada de copiar título de outro canal nem prometer o que o
  vídeo não entrega.

## 3. Abertura e retenção com propósito
Direto ao ponto, sem vinheta longa nem apresentação.
Como conferir:
- **Longos:** nos primeiros 15 s, Promessa (confirma o clique) + Prova (por que confiar: "4 clipes que o chat mais
  pediu", número checado) + Plano ("são 4 peças: …"). Cartão de título curto (≤ 2,5 s); o 1º momento forte do
  conteúdo entra até os 20 s.
- **Shorts:** voz ou ação no quadro 0, sem silêncio no 1º segundo (a trava mede); legenda legível em toda a fala; o fim
  corta seco no payoff ou na reação, sem tela preta nem despedida (a trava mede tela preta e silêncio no fim).
- Desenvolvimento em etapas claras (peças/capítulos), transição limpa, efeito só quando explica ou prova algo.

## 4. Anti-desmonetização e veracidade
Valor editorial de verdade e fato checado.
Como conferir:
- Nada de imagem parada por muito tempo nem automação genérica: troca visual a cada 3–8 s nos Shorts e camada nossa
  nos cortes (cartão "peça por peça" com explicação, crédito, voz do dono). Estilo e personagem (Pixel) consistentes.
- Número, data e afirmação com 2 fontes (V17); fonte única vira "segundo X" ou sai. Nos cortes, o `explica` não
  inventa: só o que se vê ou ouve no clipe.
- Barra nudez explícita, ato sexual mostrado (inclusive cena de sexo do GTA), canal +18 da Kick, aposta, ódio ou
  ofensa a grupo e partida da PGL em destaque (risco de strike) e mantém o selo e a declaração de IA (V8).
- **Cortes de live (V37, dono 05/12):** insinuação, duplo sentido, xingamento pesado e cena violenta ou madura de jogo
  (tiroteio, sangue, biquíni, flerte, beijo no GTA) **passam no corpo** do vídeo, porque prendem a atenção. A
  embalagem fica limpa: sem palavrão nos primeiros 15 s (longo: abertura e 1ª peça; Short: o 1º segundo), no título,
  na capa e na descrição (palavrão ali limita os anúncios). A trava `--capa`/`--descricao` bloqueia.

## 5. CTA natural e ciclo de melhoria por dados
Próximo passo útil, sem venda fora de hora.
Como conferir:
- CTA no fim aponta para o próximo vídeo do mesmo tema: tela final (longos), "Vídeo relacionado" (Shorts),
  link "▶ Mais peças" na descrição e comentário fixado. Nada de pedir compra ou link no meio da entrega.
- 48 h e 7 dias depois do post, o `analista-de-desempenho` lê CTR da capa, retenção (onde cai), likes/comentários
  e cliques no CTA (Windsor `youtube`; sem dado = "sem dados").
- Cada leitura vira 1 decisão escrita: o que cortar (inclusive corte no Editor do Studio, sem reenviar) e o que
  repetir no próximo vídeo. Vai para `produto/youtube/historico.md` e, se for de conteúdo, `melhorias/backlog.md`.
