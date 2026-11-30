# YouTube Shorts: por que a guerra fica em 1–21 views e games passa de 1.100 (30/11/2026)

Feito pelo agente especialista de alcance, a pedido do dono. Canal `UCzmRI5RdTmEY_xcG8KxWVOQ`, marca Metricool
8356514. **Nada foi mudado** em rotinas, skills, gatilhos ou agendamentos: tudo abaixo é proposta.

**Limite dos dados.** O Metricool (lido no relatório `produto/monetizacao/2026-11-30.md`) só tem views diárias do
YouTube até 25/11 e não traz retenção, "visualizado x deslizado" nem origem do tráfego. Nesta sessão a ferramenta
`getAnalyticsDataByMetrics` não estava disponível, então os números por vídeo do YouTube são os do relatório:
**games acima de 1.100 views cada; guerra de 1 a 21; a exceção é "bomba atômica" (inspetores nucleares), com 497.**
Não há tabela de views por Short no repositório. Retenção, origem e status de cada Short: **sem dado** (veja os
prints pedidos no fim).

---

## 1. O que muda entre guerra e games (só o que está nos arquivos)

| Ponto | Guerra (8 Shorts de 26 a 29/11) | Games (14 Shorts de 26 a 30/11) |
|---|---|---|
| Views no YouTube | 1 a 21 (bomba atômica: 497) | mais de 1.100 cada |
| Título do YouTube | Curto, sem subtítulo: "Por que os mísseis acabam?", "Por que mirar numa refinaria?", "Como funciona um bloqueio naval?" (`titulo.txt`). Nome forte e buscado só em 3 de 8 (Ucrânia, Israel, Malvinas) | Pergunta + subtítulo: "Por que o GTA 6 pesa 212 GB? Texturas, áudio e cópias". **8 de 14 com "GTA 6"**, o assunto mais buscado de games no mês |
| 1ª frase falada | Número por extenso sobre um fato distante: "Oitocentos e cinquenta mísseis Tomahawk em um mês", "Doze mil casos de Ebola no leste do Congo", "Dezoito votos a três" | Pergunta sobre a vida de quem joga: "Perdeu três partidas seguidas...?", "Duzentos e doze gigas...", "Você comprou, mas o jogo pode parar de abrir" |
| Estrutura do roteiro | Igual em todos: número → "Peça por peça" → "Se você... então você... Esse é o..." → "Mas..." (a cascata da skill) | Varia por tema (blocos, CTA próprio por vídeo) |
| Duração final | 89–90 s (narração 83–85 s) | 62–77 s (narração 58–73 s) |
| Voz | edge-tts `pt-BR-AntonioNeural` +12 % | voz clonada do dono (ElevenLabs) |
| Visual | Miniatura realista no Blender (estilo B), explosão nos 3 primeiros s, capa com título grande no 1º quadro | Cartoon com o mascote Pixel (estilo C); desde 29/11, tela dividida com imagens oficiais |
| Categoria | `NEWS_POLITICS` | `GAMING` (VAR: `SPORTS`) |
| Selo e declaração de IA | Selo na tela + `isAiGeneratedContent: true` | igual |
| Horários (Cuiabá) | 10:00, 18:00 e 22:00 (desde 29/11, só 18:00) | 11:30, 13:00, 15:30, 21:30 |
| Shorts por dia no canal | 26/11: **9** (4 games + 3 guerra + 2 reposts de guerra antiga às 08:00 e 20:00, `produto/youtube/historico.md`); 27/11: 7; 28/11: 5 + 1 longo | os mesmos dias |
| Exceção | "Como se vigia uma bomba atômica?" (25/11 20:00): **voz do dono** (narração refeita no ElevenLabs, `narracao.mp3` de 152,5 s; a do Antonio ficou em `voz_antonio/`; `historico.md` marca "voz do dono"), **2:32 de duração**, 497 views | — |

---

## 2. Cada ponto, com a força da evidência

**FATO** = número ou arquivo da conta. **HIPÓTESE** = explicação que ainda precisa de teste.

### 2.1 Título e primeira frase (busca): evidência FRACA a MÉDIA
- FATO: os títulos de games carregam um nome muito buscado (GTA 6 em 8 de 14) e um subtítulo com palavras-chave.
  Os de guerra são perguntas curtas, muitas sem o nome do país ou da notícia ("Por que os mísseis acabam?").
- FATO: os games sem "GTA 6" (matchmaking, VAR, Major de CS2, Jogo do Ano, jogo comprado) também passam de 1.100.
  Então o título sozinho não explica a diferença.
- Oficial: o feed de Shorts é personalizado pelo que a pessoa assiste, e o vídeo que ela está vendo é o principal
  sinal para o próximo ([Ajuda do YouTube, recomendações](https://support.google.com/youtube/answer/16089387?hl=en)).
  A busca é uma porta pequena para Shorts de canal novo.
- HIPÓTESE: sem nome forte, o Short de guerra não aparece na busca nem ao lado de vídeos do mesmo assunto.
  Isso tira a única porta fora do feed. Explica parte da diferença, não o 1–21.

### 2.2 Os primeiros 2 segundos (gancho visual e falado): evidência FRACA
- FATO: as duas séries abrem com a capa (título grande) no 1º quadro e ação nos 3 primeiros segundos (explosão na
  guerra, pergunta e "?" na games). O QC aprovou o gancho nas duas.
- FATO: a 1ª frase da guerra é um número falado por extenso sobre um lugar distante. A da games é uma pergunta
  sobre a vida de quem assiste.
- Oficial: o YouTube olha se a pessoa escolhe assistir ou ignora o vídeo recomendado, e se continua assistindo
  ([Ajuda do YouTube, alcance](https://support.google.com/youtube/answer/9314355?hl=en)). No Studio isso aparece
  como "Visualizado (x deslizado)" ([Ajuda, desempenho do conteúdo](https://support.google.com/youtube/answer/12220281)).
- HIPÓTESE: a guerra perde mais gente no deslize. **Sem dado** até o dono mandar o "Visualizado x deslizado".

### 2.3 Duração (guerra 89–90 s x games 62–77 s): evidência FRACA
- FATO: o único Short de guerra que andou (bomba atômica, 497) era o **mais longo** (2:32). No TikTok, a rede
  elétrica (2:09) foi o recorde da conta, com 1.120 views (`2026-11-29_tiktok_algoritmo.md`).
- Duração maior baixa a % assistida, mas os dados da própria conta não mostram a duração como causa.

### 2.4 Voz (Antonio sintética x voz do dono): evidência MÉDIA (n = 1)
- FATO: o único Short de guerra acima de 21 views é o único de guerra com a voz do dono.
- FATO: os fatores que mudam junto (data mais antiga, mais dias acumulando, dia com menos posts) também podem
  explicar. Um vídeo só não prova nada.
- Oficial: vídeo feito com IA pode ser recomendado tão amplamente quanto um feito sem IA
  ([Ajuda do YouTube](https://support.google.com/youtube/answer/16089387?hl=en)). Não há regra contra voz sintética.
- Oficial: a política de spam proíbe "usar ferramentas automáticas ou IA para produzir muito conteúdo parecido com
  poucas mudanças" ([Spam e práticas enganosas](https://support.google.com/youtube/answer/2801973?hl=en)). Desde
  16/07/2026, o YPP não monetiza conteúdo "genérico, repetitivo ou de modelo", fácil de produzir em massa com IA,
  CGI ou modelos ([TechCrunch, 20/07/2026](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/); conferir no texto oficial do YPP).
- HIPÓTESE: a mesma voz sintética, com o mesmo ritmo, mais a mesma estrutura em todo vídeo ("Peça por peça. Se
  você... então você... Esse é o...") faz a guerra parecer feita em série. Para quem assiste, isso vira deslize
  rápido. Para a monetização, pode virar risco de "repetitivo".
- **O dono já recusou a voz dele na guerra (26/11).** As alternativas grátis estão no teste T3.

### 2.5 Tema sensível, categoria NEWS_POLITICS e selo de IA: evidência MÉDIA para o tema, FRACA para a categoria
- Oficial: em notícia, ciência e fatos históricos, "a qualidade da informação e o contexto importam mais", e o
  YouTube dá preferência a fontes de autoridade
  ([blog do YouTube, Four Rs](https://blog.youtube/inside-youtube/the-four-rs-of-responsibility-raise-and-reduce)).
  As áreas de notícia (Top News, Breaking News, página de notícias, que inclui Shorts) usam sinais do Google News,
  como "ligação com sites que aparecem no Google News"
  ([Ajuda, recursos de notícias](https://support.google.com/youtube/answer/9057101?hl=en)). Um canal novo de
  animação com IA não entra nessas áreas.
- Oficial: declarar IA "não limita o público" nem a monetização
  ([Ajuda, divulgação de IA](https://support.google.com/youtube/answer/14328491?hl=en)). Em temas sensíveis
  (notícias, eleições, saúde, finanças), o YouTube mostra um **rótulo mais visível no próprio vídeo**
  ([blog do YouTube, 2024](https://blog.youtube/news-and-events/disclosing-ai-generated-content)).
- **Sem fonte oficial** dizendo que a categoria `NEWS_POLITICS` reduz a distribuição no feed de Shorts.
- HIPÓTESE: o conjunto "notícia de conflito + IA + canal sem histórico de notícia" pesa contra. O rótulo mais
  visível de IA num tema de notícia pode aumentar o deslize. Com a categoria `NEWS_POLITICS`, o vídeo pode ser
  tratado como notícia, onde a autoridade pesa mais. Teste em T2.

### 2.6 Horário e frequência: evidência FRACA
- FATO: guerra e games saíram em horários parecidos (10:00 a 22:00) nos mesmos dias. Os games passaram de 1.100
  em todos os horários, e a guerra ficou baixa em todos.
- Horário não explica uma diferença de 50 a 1.000 vezes.

### 2.7 Miniatura, quadro inicial e retenção: evidência FRACA (retenção: sem dado)
- FATO: as duas séries usam `videoCoverMilliseconds: 600` (quadro da capa com título). No feed de Shorts o vídeo
  toca direto: a miniatura só aparece na grade do canal e na busca.
- Retenção e "Visualizado x deslizado" no YouTube: **sem dado**. É o número que decide entre 2.2, 2.4 e 2.8.

### 2.8 Spam por volume e repost: evidência FRACA para o volume, MÉDIA para o repost (falta conferir)
- FATO: em 26/11 o canal publicou 9 Shorts. Os games passaram de 1.100 no mesmo dia, então o canal não foi
  travado por inteiro.
- Oficial (declaração em entrevista, não na Ajuda): o chefe de Shorts disse em 2023 que postar muitos Shorts por
  dia não piora o desempenho ([Benzinga, resumo do Creator Insider](https://benzinga.com/z/34020532)). Fonte
  secundária: use só como direção.
- FATO: pontes, Ormuz e defesa antiaérea saíram em 23/11 como "TikTok + YouTube Shorts (confirmar no app)" pela
  marca antiga. Ela tem o mesmo YouTube, segundo a skill de guerra. Em 26 e 27/11 os mesmos vídeos (só com a
  anti-borda) voltaram ao canal pela sessão do YouTube.
- HIPÓTESE: se os de 23/11 saíram mesmo no YouTube, o canal tem o mesmo vídeo duas vezes. A política aceita
  "algumas variações", não repetição em volume
  ([Spam](https://support.google.com/youtube/answer/2801973?hl=en)). Isso pode marcar a série de guerra como
  repetida. Confira no Studio (print 3).

### 2.9 Público do canal (não estava na lista, mas é a explicação que cobre tudo)
- FATO: o canal cresceu com games (258 inscritos em 28/11). A própria skill de guerra registrou em 23/11 que o
  YouTube do canal tem "público gamer".
- FATO: a diferença é por série, não por vídeo. Todos os de guerra ficaram baixos e todos os de games ficaram
  altos, com a mesma marca, os mesmos horários, o mesmo volume e o mesmo selo.
- HIPÓTESE: o YouTube recomenda pelo que a pessoa assiste. Um Short novo do canal vai primeiro a quem já se parece
  com o público do canal, que é gamer. Esse público desliza o vídeo de guerra, e o vídeo para no 1º lote.

---

## 3. Diagnóstico: as 3 causas mais prováveis, em ordem

1. **Tema e público não combinam: guerra de notícia num canal de games** (HIPÓTESE, a mais forte). É a única
   explicação que cobre a série inteira. Junta 2.9 (o 1º lote é de gamers), 2.5 (em notícia o YouTube prefere
   fontes de autoridade e mostra o rótulo de IA com mais destaque) e 2.1 (título sem nome buscado). Confirma: no
   Studio, "Visualizado x deslizado" da guerra muito abaixo do dos games, com tráfego vindo quase todo do feed
   de Shorts.
2. **Algum problema técnico no próprio Short: não está público, tem restrição de idade ou é repetido** (HIPÓTESE,
   sem dado). 1 a 21 views parece "não distribuído", não "distribuído e rejeitado". O próprio relatório de
   monetização levantou a dúvida sobre "não listado". É a mais barata de conferir: 1 print. Confirma: Studio >
   Conteúdo > Shorts, colunas Visibilidade e Restrições, e Shorts repetidos de 23/11 x 26–27/11.
3. **Formato de série: mesma voz sintética, mesmo ritmo e mesma estrutura em todo vídeo** (HIPÓTESE, n = 1 a
   favor: a bomba atômica com voz humana). Faz a guerra parecer produzida em massa (2.4). Confirma: o teste T3
   com outra voz ou outro ritmo melhora o "Visualizado x deslizado" e as views.

Duração, horário, miniatura e volume: evidência fraca, ficam fora do top 3.

---

## 4. Propostas de teste (uma variável por vez; guerra = 1 vídeo/dia às 18:00, V25)

### T1. Conferir o status de cada Short de guerra (primeiro, custo zero)
- **Mudança:** nenhuma na rotina. O dono manda os prints 1 a 4.
- **Como medir:** algum Short de guerra está não listado, privado, com restrição de idade, com aviso, ou repetido?
  Se estiver: o dono corrige no Studio (visibilidade) ou pede revisão. **Não** apague e reposte.
- **Dias:** 1.
- **Risco:** nenhum.
- **Ganho:** se for técnico, resolve tudo sem mexer na produção.

### T2. Categoria: NEWS_POLITICS x EDUCATION, em dias alternados
- **Mudança:** em `youtubeData.category`, dia par `EDUCATION` e dia ímpar `NEWS_POLITICS`. O vídeo, o título e a
  legenda não mudam. Os vídeos são explicação de "como funciona", então Educação descreve o conteúdo com
  verdade. Precisa do ok do dono, porque muda a V2.
- **Como medir:** views em 48 h, "Visualizado x deslizado" e origem do tráfego (feed de Shorts x busca) de cada
  Short, de 4 vídeos contra 4.
- **Dias:** 8 (01 a 08/12).
- **Risco:** baixo. A categoria pode não ter efeito nenhum (não há fonte oficial dizendo que tem). Nunca use
  GAMING na guerra: seria metadado enganoso.

### T3. Voz e ritmo sem a voz do dono (grátis)
- **Mudança:** um dia sim e um dia não, troque uma coisa só:
  - (a) Antonio a **+0 % a +5 %** no lugar de +12 %, com uma pausa de ~0,5 s entre os blocos, como os games já fazem
    (`--rate`, `--pitch`; o edge-tts atual não aceita SSML próprio, então as pausas vão por pontuação e por
    silêncio inserido no áudio);
  - (b) depois, `pt-BR-ThalitaMultilingualNeural` ou `pt-BR-FranciscaNeural` (já existem amostras em
    `tiktok-geopolitica/producao/teste_vozes/`).
  - Junto: **quebrar a fórmula fixa na abertura**. Sem "Peça por peça" na 1ª frase, e o "Se você... então você..."
    só a partir do 2º elo.
- **Como medir:** "Visualizado x deslizado", duração média e views em 48 h, contra os 8 Shorts de 26 a 29/11.
- **Dias:** 10 (5 de cada braço). Não roda junto com o T2: faça depois, ou cruze os dias com cuidado.
- **Risco:** baixo. A voz nova pode soar pior: o dono ouve a amostra antes.

### T4. Gancho e título "do espectador", com o nome buscado
- **Mudança:** a 1ª frase liga o fato à vida de quem assiste ("A gasolina subiu? Parte da culpa está em 33 km de
  mar"). O título do YouTube leva o nome forte e um subtítulo ("Bloqueio naval dos EUA ao Irã: como funciona
  #shorts"), sempre verdadeiro e respondido no vídeo.
- **Como medir:** "Visualizado x deslizado", views em 48 h e % de tráfego de busca, contra a média de 26 a 29/11.
- **Dias:** 7.
- **Risco:** baixo. Título exagerado ou enganoso viola a política de spam: o vídeo tem de responder o título.

### T5. (Só se T1 a T4 não mexerem nos números) Testar o público certo para a guerra
- **Mudança:** propor ao dono 7 dias com a guerra num canal próprio ou numa lista separada, ou concentrar a guerra
  no Facebook, Instagram e Kwai, onde os números de guerra já existem.
- **Como medir:** views por Short de guerra no canal novo x no canal de games.
- **Dias:** 7.
- **Risco:** médio. Divide os inscritos rumo aos 500 do YPP. Decisão do dono, não do teste.

**Leitura natural já em curso:** desde 29/11 a guerra é 1 por dia, e o canal tem menos Shorts por dia. Compare as
views dos Shorts de guerra de 30/11 a 06/12 com as de 26 a 29/11. Se a guerra subir sozinha, o volume pesava.

---

## 5. O que NÃO fazer
- Não usar a voz do dono na guerra (recusado em 26/11).
- Não tirar o selo de IA da tela nem o `isAiGeneratedContent`. A declaração não limita o público
  ([Ajuda](https://support.google.com/youtube/answer/14328491?hl=en)), e esconder IA é violação.
- Não apagar e repostar Shorts de guerra para "resetar", e não repostar o mesmo vídeo de novo. É exatamente o
  padrão da política de spam.
- Não comprar views ou inscritos, não usar grupos de engajamento e não fazer troca de inscrição (V18).
- Não marcar guerra como GAMING, não pôr #gta6 em vídeo de guerra e não usar título que o vídeo não responde.
- Não colocar cortes de telejornal ou imagem de terceiros para parecer "notícia de autoridade" (V16).
- Não mudar várias coisas no mesmo dia: com 1 vídeo por dia, o teste só vale com uma variável por vez.
- Não tirar conclusão com menos de 48 h de cada Short, nem com o Metricool atrasado (YouTube só até 25/11).

---

## 6. Prints pedidos ao dono (YouTube Studio)
1. **Conteúdo > Shorts**, com as colunas **Visibilidade** e **Restrições** à vista, rolando até os Shorts de 23/11.
2. Em 2 Shorts de guerra (mísseis e bloqueio naval) e em 2 de games (matchmaking e caixa sem disco):
   **Análises > Alcance**, com "Origem do tráfego" e **"Visualizado (x deslizado)"**, e **Análises > Engajamento**,
   com a duração média e a curva de retenção.
3. **Conteúdo > Shorts**, buscando "pontes", "Ormuz" e "antiaérea": aparecem 1 ou 2 vezes cada?
4. **Painel > Status e recursos** (avisos, restrições) e **Análises > Público** ("o que seu público assiste").

---

## Fontes
- Ajuda do YouTube, como as recomendações funcionam: https://support.google.com/youtube/answer/16089387?hl=en
- Ajuda do YouTube, alcance do vídeo (assistir ou ignorar o recomendado): https://support.google.com/youtube/answer/9314355?hl=en
- Ajuda do YouTube, desempenho do conteúdo ("Visualizado x deslizado"): https://support.google.com/youtube/answer/12220281
- Ajuda do YouTube, divulgação de conteúdo com IA: https://support.google.com/youtube/answer/14328491?hl=en
- Blog do YouTube, rótulo de IA mais visível em temas sensíveis (2024): https://blog.youtube/news-and-events/disclosing-ai-generated-content
- Ajuda do YouTube, recursos de notícias (sinais do Google News): https://support.google.com/youtube/answer/9057101?hl=en
- Blog do YouTube, Four Rs (fontes de autoridade em notícia): https://blog.youtube/inside-youtube/the-four-rs-of-responsibility-raise-and-reduce
- Ajuda do YouTube, política de spam e práticas enganosas: https://support.google.com/youtube/answer/2801973?hl=en
- TechCrunch, YPP "conteúdo não autêntico", jul/2026 (secundária; conferir no texto oficial): https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/
- Benzinga, resumo do Creator Insider sobre volume de Shorts, 2023 (secundária, só direção): https://benzinga.com/z/34020532
- Números da conta: `produto/monetizacao/2026-11-30.md`, `melhorias/relatorios/2026-11-29_tiktok_algoritmo.md`, pastas `*/producao/*`.
