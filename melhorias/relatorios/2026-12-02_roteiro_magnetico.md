# Roteiro magnético — pesquisa e método (02/12, Parte 2: games e guerra)

Pedido do dono (02/12, sessão principal): "para os próximos vídeos, crie um agente ou melhore o agente de copy ou
roteirista para termos roteiros magnéticos". Vale para games (60–80 s) e guerra (75–90 s) no TikTok, Shorts, Reels e Kwai.

## Decisão
Não duplicar: o `roteirista` passa a escrever pelo método "roteiro magnético" e o `critico-de-retencao` passa a dar
nota de 0 a 10 em 7 critérios, com nota mínima para seguir. Criei **1 agente pequeno, `doutor-de-gancho`**, que só
reescreve gancho, 1ª frase, título e re-hooks (3 versões para escolher) quando a nota do gancho fica abaixo de 8.
Trava de aviso: `python3 ferramentas/conferir_gancho.py <narracao_tts.txt>`.

## O que a pesquisa diz (com o peso de cada fonte)
| Técnica | O que as fontes dizem | Força da evidência |
|---|---|---|
| Promessa nos 3 primeiros segundos | TikTok for Business: "introduza a proposta do conteúdo nos primeiros 3 segundos" e "priorize o gancho nos primeiros 6 s" com suspense, surpresa ou emoção; texto na tela de 5 a 10 palavras por segundo ([TikTok Ads Help](https://ads.tiktok.com/help/article/creative-best-practices)). Mais de 63 % dos anúncios de maior CTR mostram a mensagem principal nos 3 primeiros segundos ([TikTok, Auction Ads Creative Tips](https://ads.tiktok.com/business/library/Auction_Ads_Creative_Tips.pdf)). | oficial (dados de anúncios, não de orgânico) |
| Gancho decide a distribuição no Shorts | O YouTube mostra "Visualizado x deslizado" por Short ([YouTube Help](https://support.google.com/youtube/answer/12220281)); a retenção da abertura sobe quando a abertura cumpre o que o título e a capa prometem ([YouTube Help, momentos-chave](https://support.google.com/youtube/answer/9314415)). O YouTube não publica meta de "visualizado"; compare com os seus próprios Shorts. | oficial |
| Assistir até o fim, comentar e compartilhar pesam | O TikTok ranqueia por uma previsão de quanto você vai interagir com o vídeo ([TikTok Transparência](https://www.tiktok.com/transparency/recommendation-system/), [Newsroom](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you/)). A ordem "conclusão > compartilhar > comentar > curtir" é estimativa de mercado ([Hootsuite](https://blog.hootsuite.com/tiktok-algorithm/)). | oficial (geral) + mercado |
| Curiosity gap e open loop | Curiosidade nasce de uma lacuna específica que a pessoa percebe; é mais forte quando ela já sabe um pouco do tema ([Golman e Loewenstein, CMU](https://www.cmu.edu/dietrich/sds/docs/golman/Information%20Gaps--Golman%20and%20Loewenstein.pdf); [revisão, PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10243256)). O efeito Zeigarnik ("tarefa interrompida é mais lembrada") não se confirmou em meta-análise de 2025; a vontade de retomar o que ficou aberto, sim ([resumo](https://www.wikiwand.com/en/articles/Zeigarnik_effect)). | acadêmica: lacuna forte; "loop = memória", fraca |
| Especificidade e palavras de imagem | Palavras concretas são lembradas melhor que abstratas (efeito de concretude; dupla codificação de Paivio) ([Wikipedia](https://en.wikipedia.org/wiki/Dual-coding_theory); [ERP, PubMed](https://pubmed.ncbi.nlm.nih.gov/8064248/)). | acadêmica, média |
| Re-hooks a cada 8–12 s | Não existe regra da plataforma para o intervalo; as fontes variam de 2 a 12 s e avisam do excesso de cortes ([glossário](https://www.creatoressentials.com/glossary/pattern-interrupt/); [CapCut](https://www.capcut.com/create/pattern-interrupt-technique-short-form-video)). | mercado, fraca |
| Som desligado no início | Muita gente começa sem som: a promessa precisa estar escrita na tela ([OpusClip](https://www.opus.pro/blog/viral-tiktoks-first-3-seconds-2026)). | mercado, fraca |

Conclusão prática: o que é mais sólido é **promessa clara nos 3 primeiros segundos, dita e escrita, cumprida no
vídeo** (oficial nas duas plataformas). O re-hook de 8–12 s é uma régua de edição, não uma lei: para nós, coincide com
a virada ("Mas…") de cada elo, já que cada cena tem 8–12 s.

## Nossos dados (relatórios de 29/11 e 30/11)
- Foram bem: Rede elétrica (guerra, 1.120 views, 11 compart.), Anti-cheat (652), GTA 6 se pagou em um dia (600).
- Foram mal: Ebola e guerra (0), Estoque de mísseis (1), VAR (1). **Atenção:** esses 3 saíram em 26–27/11, durante a
  quebra de distribuição do TikTok; a nota baixa não é só do roteiro. Usamos aqui só a forma deles como exemplo.
- Padrão dos bons: 1ª frase curta com número ou impacto concreto ("Quase um milhão de contas banidas em um único dia")
  e a palavra buscada logo na 2ª frase. Padrão dos fracos: 1ª frase longa sobre um lugar distante, "Peça por peça" na
  abertura e CTA sem pergunta ("Se você já sabia, comenta general").

## O método (resumo; texto completo nos agentes)
- `critico-de-retencao`: 7 critérios de 0 a 10, nota mínima para seguir.
- `roteirista`: estrutura gancho → loop aberto → elos com re-hook → payoff → CTA-pergunta.
- `doutor-de-gancho`: 3 ganchos, título, 1ª frase e re-hooks; frases proibidas; antes/depois.
- `ferramentas/conferir_gancho.py`: só aviso.
