# Registro de processos: Robô de Promoções (Achadinhos da Lay)

Mantido pelo agente `gestor-de-processos`. As regras vêm do dono; aqui fica onde cada uma é cumprida e conferida.
Travas: `python3 robo-promocoes/ferramentas/conferir_tudo.py [--staged]`.

## Regras vigentes

| # | Regra | Desde | Origem | Onde está aplicada | Trava |
|---|---|---|---|---|---|
| 1 | O Claude pode ler e gravar na Área de Trabalho do OneDrive; excluir lá exige confirmação do dono | antes de 23/11/2026 | CLAUDE.md | CLAUDE.md | não |
| 2 | A cada passo ou descoberta, registrar o aprendizado e o status no manual e fazer commit | 25/11/2026 | dono (CLAUDE.md) | CLAUDE.md, `promo-documentador` | parcial (mural para mudança de processo) |
| 3 | Credenciais (Shopee, VPS, Evolution, Amazon) nunca no chat nem no Git; vão direto no `.env` da VPS | 23/11/2026 | PLANO | PLANO, manual §2, agentes promo-* | `.gitignore` (`.env`) |
| 4 | Conduzir o dono um passo por vez, em português simples, esperando a confirmação | 23/11/2026 | PLANO | PLANO, `promo-coordenador` | não |
| 5 | Nada vai para grupo público sem modo teste aprovado + teste em grupo privado + aval do `promo-conformidade` | 25/11/2026 | PLANO / coordenador | `promo-coordenador`, `promo-conformidade` | não |
| 6 | O robô usa chip exclusivo, nunca número pessoal ou da empresa | 25/11/2026 (ativo em 27/11) | manual §1 | manual, `conectar-whatsapp.sh --trocar` | não |
| 7 | O robô só posta nos `GRUPOS` do `.env` e só se o número participar deles | 27/11/2026 | lição do grupo duplicado | `robo/__main__.py` (`conferir_grupos`) | sim (no código) |
| 8 | Sem urgência ou escassez falsa nos textos | 25/11/2026 | dono / CDC | `frases.py`, `promo-redator`, `promo-critico` | `conferir_textos.py` |
| 9 | Transparência: avisar que os links são de afiliado (descrição do grupo, Sobre do Facebook, landing, destaque do IG) | 25/11/2026 | conformidade | textos do grupo, bios, landing | `conferir_textos.py` (só textos do grupo) |
| 10 | Não usar "amigas" (público aberto a todos) | 25/11/2026 | dono | `frases.py`, textos, sessão IG | `conferir_textos.py` |
| 11 | Frases genéricas (servem para qualquer produto) e sem insinuar que a dona testou o produto | 25/11/2026 | `promo-critico` aprovado pelo dono | `frases.py` (docstring) | não |
| 12 | Fila manual (Amazon e ML) só posta o preço conferido no mesmo dia | 27/11/2026 | regra da Amazon | `robo/fila.py` | sim (no código) |
| 13 | Cupom só real e com data de validade | 25/11/2026 | dono | `CUPOM_TEXTO` / `CUPOM_VALIDADE` | sim (no código) |
| 14 | Nada que gaste dinheiro ou crédito sem o dono aprovar na conversa | 23/11/2026 (escrita em 29/11) | dono | este registro, `gestor-de-processos` | não |
| 15 | Não apagar nada sem perguntar | 23/11/2026 (escrita em 29/11) | dono | CLAUDE.md (OneDrive), `gestor-de-processos` | não |
| 16 | Bio e anúncios apontam para a landing, com UTM por rede e posição | 25/11/2026 | dono + sessões IG e Landing | `instagram/marca/bios.md`, `landing/README.md` | não |
| 17 | Identidade visual preto `#0B0B0B` + dourado `#FFC21A` + creme `#FFF6DD`, com a logo oficial | 25/11/2026 | dono | `landing/config.js`, capa, criativos | não |
| 18 | O link da planilha ou do CSV da fila não vai para o repositório (ele é público) | 27/11/2026 | segurança | manual §3.4 | não |
| 19 | Repositório privado antes de vender o produto | 25/11/2026 | produto | manual §3 | pendente |
| 20 | Branch compartilhado entre 3 sessões: `git pull --no-edit` antes de cada commit | 25/11/2026 | coordenação | prompts das sessões, gestor | não |
| 22 | Divulgar Amazon exige a frase "Como Associado da Amazon, ganho com compras qualificadas" em todo lugar com aviso de afiliado (descrição do grupo, Sobre do Facebook, landing) | 29/11/2026 | regra da Amazon (aplicada pela sessão Landing) | textos do grupo, bios, rodapé da landing | `conferir_textos.py` (textos do grupo) |
| 23 | Com o roteiro já aprovado, gerar 1 versão de voz (2 só se o dono quiser comparar) | 29/11/2026 | dono (aprovou a P5) | `docs/guia-da-marca.md` | não |
| 24 | Cada sessão (principal, IG, Landing) atualiza a própria seção do `STATUS.md` no mesmo commit da entrega | 29/11/2026 | dono (aprovou a P6) | CLAUDE.md, mural | não |
| 25 | Todo agente ou sessão que cria texto, arte, vídeo ou página lê o guia da marca no passo 0 | 29/11/2026 | dono (aprovou a P3) | `docs/guia-da-marca.md`, agentes promo-* | não |
| 26 | Nenhuma entrega vira ✅ sem revisão: nota 8 ou mais do `promo-critico` (texto, arte, vídeo, página), travas OK + crítico no resultado visível (código) ou aprovação direta do dono; a nota fica no STATUS | 29/11/2026 | dono (vídeo da Amanda Moita) | `promo-critico`, `promo-coordenador`, `docs/organograma.md` | `conferir_status.py` (✅ novo sem `revisão:`) |
| 27 | Toda pendência do STATUS tem responsável (`resp.:`) e cada frente tem **Próximo passo** | 29/11/2026 | dono (vídeo da Amanda Moita) | `STATUS.md`, `promo-coordenador` | `conferir_status.py` |
| 28 | Organograma da equipe mantido em `docs/organograma.md` (quem faz, quem revisa) e usado também como material de venda | 29/11/2026 | dono (vídeo da Amanda Moita) | `docs/organograma.md` | não |
| 29 | O "preço de" (riscado) é exatamente o da página da loja na conferência, nunca estimado; sem preço riscado, a coluna fica vazia | 29/11/2026 | `promo-conformidade` (CDC) | planilha (aba Como usar), manual | não |
| 30 | Sem desconto real, a oferta não usa frases de "desconto" ou "promoção" | 29/11/2026 | `promo-conformidade` (CDC art. 37) | `robo/mensagem.py` (`_frases_sem_desconto`) | sim (no código) |
| 31 | Amazon em **modo seguro** até ter a API: a oferta sai sem preço e sem imagem copiada, só com o link (a prévia é do WhatsApp) e a frase de Associado; o Top 5 não inclui a Amazon | 29/11/2026 | `promo-conformidade` (Requisitos da Amazon 2(b), 2(h), 6) | `AMAZON_MODO=seguro` (padrão), `robo/fila.py`, `robo/mensagem.py` | sim (no código) |
| 32 | Oferta com desconto acima de 80% fica de fora (o "preço de" quase sempre é inflado; CDC) | 01/12/2026 | dono (sugestão do Claude no 1º teste da Shopee) | `DESCONTO_MAXIMO=80` em `robo/config.py` / `.env` | sim (no código) |
| 33 | Boas-vindas só NO GRUPO (nunca no privado), no máximo 1 a cada 3 h e 2 por dia, dentro do horário; até 3 ofertas da Shopee de hoje com a hora do preço; usa só o total de membros (nunca lê, grava ou marca quem entrou); fica desligada até o dono aprovar a prévia | 01/12/2026 | dono (pela sessão Painel) + crítico 8/10 + conformidade com condições | `robo/boasvindas.py`, `BOASVINDAS_ATIVO` | sim (no código) |
| 34 | Palavras-chave escolhidas por dados todo dia às 05h (as ~40 que mais vendem entre as ofertas que passam no filtro), com no máximo ~30% por categoria, sem proibidas (remédio, suplemento, adulto, brinquedo de bebê só pela planilha) e com as `PALAVRAS_FIXAS` do dono; o `.env` é a reserva | 01/12/2026 | dono (aprovou a sugestão) | `robo/mineracao.py`, `MINERACAO_AUTO` | sim (no código) |
| 35 | Produto não repete: o mesmo anúncio fica fora por 7 dias (`NAO_REPETIR_DIAS`) e o **mesmo produto de outro vendedor** (nome 70% igual) por 3 dias (`PARECIDO_DIAS`); numa busca, duas versões do mesmo produto viram uma só; produto do mesmo tipo de um dos últimos 6 posts vai para o fim da fila (variedade) | 04/12/2026 | dono ("muito produto repetido em períodos curtos") | `robo/historico.py` (`parecido_postado`), `robo/__main__.py` (`filtrar_repetidos`), `./robo.sh repetidos` | sim (no código) |
| 36 | Variedade de nichos: 43 nichos e ~390 palavras candidatas (desde 04/12: + moda feminina, moda praia, calçados masculinos, celular e informática, motos, coreanos, geek, moda masculina, moda menino, moda menina, calçados femininos e infantis, acessórios de cabelo, utilidades do dia a dia, utilidades tecnológicas, piscina e verão, móveis, eletrodomésticos, cama mesa e banho, brinquedos educativos, hobbies e jogos; produto erótico/adulto segue proibido); a lista do dia leva as 2 melhores de **cada** nicho com oferta boa (máx. ~20% por nicho); cada post vem do nicho há mais tempo sem aparecer (rodízio); nichos da época têm vez dobrada (calendário automático ou `NICHOS_DESTAQUE`) | 04/12/2026 | dono ("queremos ver mais nichos no grupo") | `robo/mineracao.py` (`CANDIDATAS`, `selecionar`, `ordem_de_nichos`), `robo/__main__.py` (`candidatas`) | sim (no código) |
| 37 | Lojas favoritas: o dono escolhe lojas da Shopee (ex.: Medicube, Glory of Seoul, Kokeshi, Lovito) e cada uma ganha uma vez própria no rodízio de nichos, buscada pelo `shopId`; para elas, o desconto mínimo é 10% e as vendas mínimas são 10 (loja oficial dá desconto menor); nicho "coreanos" por palavra-chave. Cadastro e teste: `./robo.sh lojas` | 04/12/2026 | dono | `robo/mineracao.py` (`lojas_favoritas`), `robo/shopee.py` (`achar_lojas`, `loja_do_link`), `robo/__main__.py` (`cmd_lojas`, `motivo_filtro`) | sim (no código) |
| 38 | Sem faixa de preço: o robô posta produto de qualquer valor (antes eram R$ 10 a R$ 300); continua exigindo desconto (20–80%), nota e vendas. `PRECO_MINIMO`/`PRECO_MAXIMO` = 0 desligam; dá para religar no `.env` | 04/12/2026 | dono | `robo/config.py`, `robo/__main__.py` (`motivo_filtro`) | sim (no código) |
| 39 | Bebê: entra tudo o que é permitido (enxoval, roupa, higiene, banho, alimentação, passeio, segurança, quarto). **Nunca** mamadeira, chupeta, bico, protetor de mamilo nem fórmula infantil/leite em pó (Lei 11.265/2006, NBCAL, proíbe promover), nem andador; o robô barra pelo **nome do produto** em qualquer nicho, loja e na planilha. Brinquedo de bebê/mordedor: só pela planilha (Inmetro) | 04/12/2026 | dono ("pra bebês pode trazer tudo o que é permitido") + lei | `robo/mineracao.py` (`CANDIDATAS["bebe"]`, `PROIBIDOS_NO_PRODUTO`), `robo/__main__.py` (`motivo_filtro`, `postar_uma`) | sim (no código) |
| 40 | Ofertas relevantes: (a) o robô escolhe pela **economia em reais** (com peso das vendas), não pela % de desconto; (b) produto de R$ 500 ou mais passa com 5% de desconto e 10 vendas; (c) nicho "alto valor" (PS5, iPhone, Smart TV, notebook, AirPods, robô aspirador…) sempre com vez dobrada no rodízio e 4 palavras na lista do dia | 05/12/2026 | dono ("ofertas muito baixas, não aparece um PS5") | `robo/__main__.py` (`relevancia`, `motivo_filtro`), `robo/mineracao.py` (`alto valor`, `nichos_em_destaque`), `PRECO_CARO`/`DESCONTO_MINIMO_CAROS` | sim (no código) |
| 41 | Lojas de redes de afiliados (Awin): **nenhuma loja posta sem o dono liberar**, mesmo aprovada pela rede. Loja nova que aparece no feed fica "esperando decisão" e vai para o relatório diário do dono; ele libera ou bloqueia com `./robo.sh redes liberar|bloquear <loja>`. Na Lomadee, só as marcas de `LOMADEE_MARCAS` (escolhidas pelo dono). Liberadas em 08/12: Clovis Calçados, Carraro, Phyto | 08/12/2026 | dono ("nenhuma loja da awin entra sem a nossa aprovação") | `robo/awin.py` (`lojas_decididas`, `decidir`, `lojas_pendentes`), `robo/relatorio.py`, `./robo.sh redes` | sim (no código) |
| 42 | Roteiros de vídeo "magnéticos": o `promo-roteirista` declara o tipo (A Reels orgânico de produto; B anúncio pago do grupo, sem marca de loja, CTA "Saiba mais" → landing) e o ângulo; segue "conteúdo primeiro" (0–3 s atenção pura com imagem em movimento no quadro 0; 3–8 s conteúdo; loop aberto; prova; fecha o loop + 1 CTA), com microgancho a cada 2–3 s e ~3 palavras/s; entrega 3 ganchos (curiosidade, dor/situação, demonstração) com checklist de 7 itens: média abaixo de 8 reescreve e item 7 (verdade/regras) abaixo de 10 veta. O `promo-critico` faz a leitura de retenção (segundo exato em que arrasta + 2 reescritas). O `promo-analista-de-metricas` grava gancho, retenção e custo por membro novo em `trafego/ganchos.md` (metas: gancho ≥30%, retenção 25% ≥35%, tempo médio >6 s; vencedor = menor custo por membro novo) | 08/12/2026 | dono ("roteiros magnéticos para os próximos vídeos"; método do repositório ofertas-low-ticket) | `.claude/agents/promo-roteirista.md`, `.claude/agents/promo-critico.md`, `.claude/agents/promo-analista-de-metricas.md`, `trafego/ganchos.md` | não (checklist do roteirista e do crítico) |
| 21 | Mudança de processo (CLAUDE.md, PLANO, agentes, skills, ferramentas, este registro) exige uma entrada no mural | 29/11/2026 | dono | CLAUDE.md, gestor | `conferir_mural.py` |

## Fluxo atual (resumo)

Pré-requisitos (afiliado, VPS, chip, grupo) → instalação na VPS (Docker, Evolution, robô) → conectar o chip → formatos aprovados (modo teste) → **fontes de oferta** (fila manual Amazon/ML ✅; Shopee API ⏳) → robô no automático em grupo privado ✅ → marca e Instagram (aquecimento) → landing no ar ✅ (falta o link do grupo, o consentimento e o Pixel) → conformidade → divulgação (link do grupo na landing e no IG; anúncios com roteiro de vídeo do `promo-roteirista` → leitura de retenção do `promo-critico` → números em `trafego/ganchos.md`, regra 42) → métricas e melhoria.

## Auditoria

| Data | Entrega | Desvio | Correção |
|---|---|---|---|
| 25/11/2026 | Instagram | O diário registrou @achadinhosdalay, mas o certo era @achadinhosdalay40 | Corrigido pela sessão IG. Lição: conferir no conector (Metricool) logo depois de conectar |
| 25/11/2026 | Textos e criativo | Frases, textos do grupo e narração com "amigas" antes da regra | Corrigido. Em 29/11 a regra ganhou a trava `conferir_textos.py` |
| 27/11/2026 | Troca de chip | Dois grupos com o mesmo nome; o teste apareceu como "enviado", mas não chegou | `GRUPOS` corrigido. Trava `conferir_grupos` no código |
| 27/11/2026 | Comandos na VPS | Comando sem `cd` falhou depois de um login novo | Manual atualizado; todo comando passado ao dono começa com `cd` |
| 29/11/2026 | STATUS.md | O cabeçalho dizia "atualizado em 26/11", mas as seções eram de 28/11 | Data corrigida (mudança de baixo risco) |
| 29/11/2026 | Registro e STATUS | A sessão principal registrou o domínio da landing como pendente, mas a landing está no ar desde 25/11 (a informação ficou só na sessão Landing) | STATUS e indicadores corrigidos. Reforça a proposta P6 (cada sessão atualiza a própria seção do STATUS) |
| 29/11/2026 | Amazon (fila) | A conformidade apontou que mostrar o preço digitado à mão e a imagem copiada da página contraria os Requisitos da Amazon (2(b), 2(h), 6). 1 oferta já tinha saído assim em 28/11 | Modo seguro como padrão (regra 31), aguardando a decisão final do dono |
| 29/11/2026 | Abertura do grupo | O dono mandou abrir o grupo antes de cumprir todas as condições da conformidade (textos aprovados, sites cadastrados na Amazon, canal no ML). É decisão do dono, registrada | Condições continuam no STATUS como pendências do dono. A Amazon segue em modo seguro |
| 01/12/2026 | Ritmo de posts | O intervalo de 5 minutos (cerca de 200 posts/dia) contraria a recomendação da conformidade ("volume diário moderado", item 12). É decisão do dono e foi registrada | Riscos avisados; acompanhar banimento e saídas do grupo; voltar a 10–15 min se aparecer sinal de bloqueio |
| 29/11/2026 | Produto | O código do produto está em repositório público (regra 19) | Ainda não é desvio (nada foi vendido). Fica como item obrigatório antes do 1º cliente |

## Indicadores

Primeira medição em 29/11/2026, tirada do git e do diário. "Sem dado" = ainda não coletado.

| Indicador | Valor | Fonte |
|---|---|---|
| Início do projeto até a 1ª oferta real postada | 5 dias (23/11 → 28/11) | diário |
| Commits no projeto | 76 (61 só em 25/11) | git log |
| Tempo parado esperando terceiros: Shopee Open API | 6 dias (pedido em 25/11, liberado em 01/12) | diário |
| Landing no ar | 25/11 (no mesmo dia em que a frente começou) | sessão Landing |
| Retrabalho: versões refeitas | criativo em vídeo 3 (e não será postado), frases 3, capa do Facebook 2, descrição do grupo 2 (ainda rascunho), script de conexão 3 ajustes | diário, git |
| Retrabalho: configuração | 1 grupo duplicado, 1 troca de chip (pessoal → exclusivo) | diário |
| Erros que chegaram ao dono | 2 (pasta errada; teste enviado ao grupo errado) | diário |
| Custo em créditos ElevenLabs | 894 créditos ≈ US$ 0,15 (4 versões de voz, 2 nunca usadas) | ElevenLabs |
| Custo fixo: VPS Hostinger KVM 2 | US$ 210,96 por 24 meses (≈ US$ 8,79/mês) | Hostinger |
| Toques manuais do dono no terminal | ≈ 20 comandos longos colados (estimativa) | conversa |
| Horas do dono | sem dado | proposta: anotar no STATUS |
| Resultado: ofertas reais postadas | 1 (28/11) | diário |
| Resultado: vendas e comissão | 0 / R$ 0,00 (Amazon) | painel Amazon |
| Resultado: membros do grupo | 2 (dono + robô; o grupo ainda não foi divulgado) | `robo grupos` |

## Propostas

Aprovadas pelo dono em 29/11/2026 ("aprovo todas") e feitas no mesmo dia:
- P1: `robo-promocoes/robo.sh`.
- P2 e P4: `robo/relatorio.py`, com o lembrete da Shopee em dias alternados.
- P3: `docs/guia-da-marca.md` + passo 0 nos agentes.
- P5: regra 23.
- P6: regra 24.

| # | Problema | Proposta | Ganho | Esforço | Status |
|---|---|---|---|---|---|
| P1 | ≈ 20 comandos longos colados pelo dono; cada atualização são 3 comandos; 1 erro de pasta | **Eliminar:** script único na VPS, `./robo.sh atualizar \| status \| fila \| postar \| conectar \| trocar-numero` (já entra na pasta, faz pull e build, mostra o log) | 1 comando curto por ação; fim dos erros de pasta; a mesma receita serve para cada cliente | baixo (cerca de 30 min) | feita (aprovada em 29/11) |
| P2 | Para saber se o robô está funcionando, o dono precisa abrir o terminal; a fila exige reconferir a data todo dia, e não há lembrete | **Automatizar:** relatório diário às 8h no WhatsApp **do dono** (enviado pelo robô): robô ligado, WhatsApp conectado, posts de ontem, itens da fila prontos para hoje e itens com data velha, erros | elimina a checagem manual; menos dias sem post; base para o `promo-gerente-de-operacoes` | médio (cerca de 2 h); precisa do número do dono no `.env` | feita (aprovada em 29/11) |
| P3 | 12 versões refeitas porque as regras de marca foram descobertas depois (cores, "amigas", tom) | **Padronizar:** `robo-promocoes/docs/guia-da-marca.md` único (cores, fontes, tom, palavras proibidas, transparência, formatos aprovados), lido no "passo 0" por redator, copywriter, crítico e pelas sessões IG e Landing; vira modelo para cada cliente novo | menos retrabalho; onboarding de cliente mais rápido | baixo (cerca de 40 min) | feita (aprovada em 29/11) |
| P4 | 4+ dias esperando a Shopee sem acompanhamento | Lembrete para o dono conferir a tela da Open API a cada 2 dias | detectar a liberação mais cedo | baixo | feita (aprovada em 29/11) |
| P6 | O STATUS ficou desatualizado sobre a landing (no ar desde 25/11, registrado como pendente): as sessões só se avisam por mensagem | **Padronizar:** cada sessão atualiza a própria seção do `STATUS.md` no mesmo commit da entrega | o status passa a ser confiável para o dono e para o gestor | baixo | feita (aprovada em 29/11) |
| P5 | 2 versões de voz geradas por padrão e só 1 usada | Pedir 1 versão quando o roteiro já estiver aprovado | cerca de 50% menos créditos de voz | baixo | feita (aprovada em 29/11) |
