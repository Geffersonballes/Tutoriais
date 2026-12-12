# Status do cliente #1: Achadinhos da Lay (atualizado em 29/11/2026)

✅ feito · ⏳ aguardando terceiros · 👉 próximo · ⬜ a fazer
Regras (26 e 27): todo item pendente tem `resp.:` (quem faz) e cada frente tem **Próximo passo**. Todo ✅ novo traz
`revisão:` (nota do `promo-critico`, travas OK ou aprovação do dono). Trava: `ferramentas/conferir_status.py`.
Cada sessão atualiza a própria frente (regra 24). Organograma: `docs/organograma.md`.

## A. Robô e WhatsApp (sessão principal)
**Próximo passo:** dono roda `./robo.sh atualizar` para ligar a Shopee no automático e acompanha pelo relatório das 8h.
- ✅ Afiliado Shopee + informações de pagamento + pedido da Open API enviado
- ✅ **Open API da Shopee liberada** (01/12, depois de 6 dias) — revisão: dono confirmou no painel
- ✅ VPS Hostinger KVM 2 + Docker + Evolution API + robô instalado
- ✅ Formatos de mensagem aprovados (6 formatos + cupom), frases sem "amigas"
- ✅ Grupo "Achadinhos da Lay" criado
- ✅ Chip exclusivo do robô no grupo novo `120363414222856167@g.us` (27/11) — revisão: dono confirmou o teste no grupo
- ✅ Relatório diário às 8h no WhatsApp do dono + atalho `./robo.sh` (28/11) — revisão: dono aprovou o relatório recebido
- 👉 Aquecer o chip novo (conversas, status) — resp.: dono
- ⬜ Descrição final do grupo (o dono vai alterar o rascunho v2), foto e mensagem de abertura — resp.: dono + `promo-redator`, revisão do `promo-critico`
- ✅ Número oficial de atendimento = chip do robô (`wa.me/message/7QRFK4X5MWB5H1`), já na descrição v2 do grupo e no botão do Facebook (29/11) — revisão: dono aprovou
- 👉 Olhar o WhatsApp do chip todo dia e responder (o robô não responde) — resp.: dono
- ✅ Chaves da Shopee na VPS + 1º teste real (01/12) — revisão: dono aprovou as ofertas e mandou ligar; desconto máximo de 80% aplicado (regra 32)
- ✅ Shopee no automático + mineração diária de palavras às 05h (01/12) — revisão: dono aprovou o ranking da 1ª mineração
- ✅ Produto parecido não repete (regra 35, 04/12): no ar na VPS — revisão: dono conferiu `./robo.sh repetidos` (100 pares em 48 h antes da regra, ex.: fita LED neon 4x no mesmo dia)
- 👉 Mais nichos (27) + rodízio (regra 36, 04/12): rodar `./robo.sh atualizar` e conferir no `./robo.sh logs` o "(nicho: …)" variando — resp.: dono
- ✅ Coreanos + lojas favoritas (regra 37, 04/12; no ar na VPS): 4 lojas oficiais cadastradas (tipo 1): koksara.kbeauty 457864097 (18/20 passam), KOKESHI OFICIAL 395166866 (20/20), Lovito Loja Oficial 426378412 (19/20) + Lovito Brasil Oficial 1632995122 (lovito2). Glory of Seoul saiu em 04/12: fica para o robô de coreanos (frente E) — revisão: dono conferiu os nomes nos prints da Shopee
- 👉 Sem limite de preço (regra 38, 04/12): `./robo.sh atualizar` + trocar no `.env` PRECO_MINIMO=0 e PRECO_MAXIMO=0 — resp.: dono
- 👉 Bebê ampliado + trava NBCAL (regra 39, 04/12): entra no mesmo `./robo.sh atualizar` — resp.: dono
- ✅ 05/12: incidente do robô parado desde 8h40 resolvido (mineração em segundo plano + disjuntor) — revisão: dono viu "Postado em" no log depois do atualizar
- ✅ 05/12 (2): incidente "1 post e parou" resolvido (posts com prioridade na API) — revisão: log do dono com posts às 20h59 (loja:koksara) e 21h12 (loja:kokeshi), lojas favoritas e rodízio funcionando
- 👉 Ofertas relevantes (regra 40, 05/12): atualizar feito na VPS (07/12); falta confirmar `grep PRECO .env` = 0 e ver `(nicho: alto valor)` no log — resp.: dono
  - Lojas oficiais conferidas pelo dono na Shopee (04/12): koksara.kbeauty (Oficial; vende Medicube e Arencia), gloryofseoul.br (Lojas Oficiais), KOKESHI OFICIAL (Oficial), lovito.br (Lovito Loja Oficial). Medicube: sem loja própria encontrada; entra pela Koksara.
- 👉 Boas-vindas no grupo (regra 33): prévia `./robo.sh boasvindas` → dono aprova → `BOASVINDAS_ATIVO=sim` no `.env` — resp.: dono (código pronto; revisão: crítico 8/10 + conformidade com condições)
- ⬜ LGPD: conferir se a Evolution guarda contatos/chats dos membros e desligar se não for necessário — resp.: sessão principal + dono
- ✅ Parecer do `promo-conformidade` (29/11): APROVADO COM CONDIÇÕES — revisão: conformidade; correções de código aplicadas (regras 29–31)
- 👉 Condições da conformidade ainda abertas (o dono decidiu abrir antes): publicar a descrição do grupo, cadastrar a landing e o grupo nos sites da Amazon, declarar o grupo no Mercado Livre — resp.: dono

## A4. Redes de afiliados (Awin, depois Lomadee): várias lojas automáticas pelo caminho oficial
- 11/12: dono liberou 8 lojas com desconto real no feed: Fastshop, Dufrio, StudioZ, Oceane, Lauri Esporte, Emma, Continental, Loja do Mecânico. Ficaram de fora a Eótica (decisão do dono), a Posthaus e a Fut Fanatics (cara de "preço de" inflado), a Legale Lover (checar se é linha sensual), e OUI e Exypna (poucos produtos). Outras 24 lojas não mandam "preço de" no feed (KaBuM, Lego, TEKA, Shark-Ninja, Carraro, Clovis…), então não geram post.
- 11/12: dono decidiu a divisão dos posts: **40% Shopee, 60% outras lojas** (VPS: `AWIN_PROPORCAO=0.6`, `LOMADEE_PROPORCAO=0`, porque a Lomadee não tem catálogo e a parte dela caía na Shopee). Quando a Awin não tem oferta nova que passe no filtro, o post sai da Shopee para o grupo não ficar parado. A fila da planilha continua na frente de tudo.
- 11/12: dono pediu teto de preço na Loja do Mecânico: só produtos de até R$ 10.000,00. Novo ajuste `AWIN_PRECO_MAXIMO_LOJA` (VPS: `Loja do Mecanico=10000`), que vale para qualquer loja da Awin.
- 12/12: post da Awin saiu com a foto "No image available" da loja (TV de R$ 149.999,00). Dono pediu: (1) teto de R$ 10.000,00 em **todas** as postagens → `PRECO_MAXIMO=10000` no `.env`, que agora vale também para Awin, Lomadee e planilha; (2) nada de post sem foto → o robô descarta foto "sem imagem" (pelo endereço) e foto repetida em 5+ produtos da mesma loja.
- 11/12: Lomadee: (1) **qualquer loja** da Lomadee na planilha vira link de afiliado sozinha (o robô acha a marca pelo site; se a marca não te aprovou, a linha é pulada com o motivo); (2) **varredura semanal** do catálogo da API: o relatório das 8h avisa quando uma marca passa a ter produtos, para ligar o automático (decisão do dono). revisão: testado com respostas simuladas da API (marca achada por site, link guardado, linha pulada sem aprovação, aviso só 1 vez).
- 12/12: 1ª varredura da Lomadee: Friopeças (ar-condicionado), Ferramentas Kennedy e Candide (brinquedos) têm produtos; SHEIN/Mobly/Dyson não. A varredura agora lê o catálogo inteiro e conta o desconto real; com a tabela, o dono decide quais marcas entram no automático (`LOMADEE_MARCAS` e `LOMADEE_PROPORCAO`). resp.: dono (via Claude do PC).
(12/12 20:23: `PRECO_MAXIMO=10000` gravado na VPS e robô no ar em `b639277`, conferido pelo Claude do PC.)
- 12/12: **dono desligou a planilha (fila manual)**: "não vamos utilizar este método manual". Na VPS, `FILA_CSV_URL` fica vazio (a linha antiga vira comentário, nada é apagado). Posts agora só das fontes automáticas: Shopee 40%, Awin 60% (Lomadee quando o dono escolher as marcas). Amazon, Magalu, Mercado Livre e SHEIN, que dependiam da planilha, ficam pausados.
- 12/12: o dono pediu menos Shopee. Na VPS ficou Awin 0.6, Lomadee 0.2 e Shopee 20%. Dois problemas apareceram: (1) post da Dufrio morreu com erro 500, porque a foto do feed dá 404 na loja. Agora o robô manda só o texto com a prévia do link. (2) A Lomadee estava com 0 ofertas porque o catálogo nunca terminava de ler: são ~10 min por rodada e cada `atualizar` reiniciava o robô e perdia tudo. Uma marca com erro também derrubava a leitura inteira. Agora o robô grava marca por marca e uma falha não para as outras.
- 12/12 (`bcbe9ac` na VPS): 32 cupons. Saíram o CASATECH20 e outros com "tempo limitado". Seis cupons vêm com validade em 2027, que a loja põe como data "sem fim". O post desses cupons não mostra validade (validade a mais de 60 dias some); o código continua real e a frase "sujeito às regras da loja" fica.
- 12/12 (`88b3e72` na VPS): 40 cupons vigentes, 27 da Awin (Kabum 16, Loja do Mecânico 6, Carraro 2, Dufrio 2, Oceane 1) e 13 da Lomadee. Ajustes: "tempo limitado", "últimos dias" e "enquanto durar" passam a contar como urgência e tiram o cupom, e a validade de outro ano sai com o ano ("25/09/2027") para não parecer vencida. Kabum: os 4.292 produtos vêm só com o preço atual, sem "preço de", então entram só os cupons dela.
- 12/12: **o dono liberou a Kabum** ("libera a kabom", regra 41): tem 17 cupons na Awin e 4.292 produtos no arquivo, mas nenhum produto passa no filtro de desconto (falta o diagnóstico). Fastshop: os 583 produtos com desconto são todos dos 1.162 que vêm sem foto (só `noimage.gif`), e os 47.547 com foto vêm sem "preço de". O robô descarta com razão. Fica fora até a loja corrigir o arquivo. Buscar a foto na página da loja seria raspar o site, então não fazemos.
- 12/12 (`cd8d766`): li errado o campo `attributable` da Awin e descartei 28 cupons das lojas liberadas (Kabum 17, Loja do Mecânico 6, Carraro 2, Dufrio 2, Oceane 1) como se não pagassem comissão. Pela documentação, esse campo só diz se a venda conta mesmo sem clique; com o clique no link do post, a comissão é normal. Corrigido: esses cupons entram. O "RENOVACASA" da Lomadee sai porque o título é recado para afiliado.
- 12/12: no `93553e7` a Lomadee respondeu sem 504 e trouxe 14 cupons (Brinox, Friopeças e Malwee). Na Awin, 27 lojas que te aprovaram têm cupom, mas só 4 estão liberadas: Loja do Mecânico (6 cupons), Carraro (2), Dufrio (2) e Oceane (1). Nenhum desses cupons passou. Kabum tem 17 cupons e continua pendente: liberar é decisão do dono. Correção: quando a API não manda o link de afiliado, o robô monta o link oficial da Awin, e o `cupons` mostra por que cada cupom de loja liberada ficou de fora. As fotos da Fastshop estão boas: 47.547 dos 48.709 produtos têm foto própria. O 0 da Fastshop vem de outra regra (desconto ou preço), ainda em diagnóstico.
- 12/12: VPS com as 9 marcas, a divisão 40/45/15 e os cupons das 9 marcas (`0bb0871`, conferido: 9 marcas reconhecidas). `./robo.sh cupons` deu 0: a Lomadee respondeu HTTP 504 (demora do servidor dela) ao listar as campanhas; há 99 cupons vigentes, entre eles de Brinox, Friopeças e Malwee. Correção: o robô tenta de novo nos erros 502/503/504 e pede só os cupons das marcas escolhidas; o `cupons` agora mostra quais lojas da Awin têm cupom. Fastshop continua com 0 ofertas: falta o diagnóstico das fotos.
- 12/12: varredura da Lomadee: 29 marcas, ~30 mil produtos (parou no limite de 300 páginas). **Dono ligou 9 marcas no automático:** Friopeças, Shopinfo, Candide, Toymania, Malwee, Brinox, FUNKO, NutriBullet e Ferramentas Kennedy (`LOMADEE_MARCAS`). Nova divisão: **Shopee 40%, Awin 45%, Lomadee 15%** (`AWIN_PROPORCAO=0.45`, `LOMADEE_PROPORCAO=0.15`); cupons ~10% antes do sorteio. Ficaram de fora: UP Kids e Rovitex (88–95% dos produtos "com desconto": preço "de" suspeito), PromoFarma (saúde), Vinícola (álcool), Carraro (sem desconto), 6 marcas sem nome (sem parceria com a conta) e 8 a conferir. Cupons da Lomadee: dono liberou as mesmas 9 marcas (`CUPOM_LOMADEE_MARCAS`). Cupom da Awin marcado como "não atribuível" (venda não conta para o afiliado) fica de fora.
- 12/12: dono pediu **cupons no grupo**. Novo `robo/cupons.py`: cupons pela API oficial de promoções da Awin (só lojas liberadas) e de campanhas da Lomadee (só marcas em `CUPOM_LOMADEE_MARCAS`, decisão do dono). ~10% dos posts (`CUPOM_PROPORCAO=0.1`, ~8 por dia se houver cupom novo); cada cupom sai 1 vez, alternando a loja; sem cupom novo, o post vira oferta normal. `./robo.sh cupons` mostra a lista e o exemplo. revisão: testado com respostas simuladas (loja pendente, texto com urgência e cupom vencido ficam de fora; validade convertida para o horário de Cuiabá).
- 12/12: com o filtro de foto, Fastshop caiu de 630 para 0 ofertas e StudioZ de 3.493 para 1.107 (foto principal genérica repetida). O robô agora usa a próxima coluna de foto da linha antes de descartar; falta o Claude do PC conferir quais colunas de foto a Fastshop manda.
- 12/12: varredura completa da Lomadee caiu: um produto veio com o preço em texto. Corrigido (aceita texto e pula produto esquisito); rodar de novo.
**Próximo passo:** Claude do PC atualiza a VPS, roda a varredura de novo e traz a tabela para o dono escolher as marcas; conferir no relatório das 8h de 13/12 se saíram posts da Awin com foto e abaixo de R$ 10.000 (8 lojas liberadas na VPS em 11/12, conferido pelo `redes`); se a Awin não aparecer, olhar `./robo.sh logs`. resp.: dono.
- ✅ Pesquisa (07/12): Awin tem SHEIN BR, C&A, Renner, Dafiti, Zattini, Netshoes, Centauro, Nike, adidas, Decathlon, KaBuM, Carrefour, Leroy Merlin, MadeiraMadeira, Camicado, Boticário, Natura, Sephora, Petz, Cobasi, Motorola, LG, Positivo, Philips Walita e AliExpress. Lomadee tem SHEIN, Mobly, Electrolux, Dyson, Mondial, Lenovo, Funko, Malwee e outras. Fonte: lista do Pro Afiliados — revisão: falta conferir no painel de cada rede
- ✅ Conta Awin criada (07/12; Brasil, tipo principal Comunidades + Criadores de conteúdo) — revisão: dono, falta confirmar o e-mail
- ✅ Pedidos enviados (08/12): 190 lojas de varejo; 3 aprovadas na hora (Carraro, Clovis Calçados, Phyto), 187 pendentes (C&A, Renner, Nike, KaBuM, Boticário, Natura, Petz, Dafiti…). De fora pelos termos: Vivara e Ferreira Costa — revisão: tabela do Claude do PC conferida pelo dono
- ⚠️ SHEIN, Netshoes, Leroy Merlin e Camicado **não estão** na Awin Brasil → tentar Lomadee/Rakuten
- 👉 Decidido (08/12): redes de afiliados no **CNPJ da Balles Tech** (Lomadee já no cadastro; Awin: migrar para PJ) — resp.: dono
- ✅ Filtro extra para a Awin (08/12): barra erótico, fumo, arma, fogos e brinquedo de bebê, além do NBCAL — revisão: teste local OK
- ✅ Código pronto (07/12): `robo/awin.py` lê o feed oficial (Create-a-Feed), filtra desconto real, NBCAL e repetidos e alterna as lojas; ~30% dos posts (`AWIN_PROPORCAO`) — revisão: testes locais com feed de exemplo OK; falta o feed real
- ✅ Aviso de aprovações (08/12): o relatório diário diz quais lojas aprovaram na Awin desde ontem (API oficial, `AWIN_API_TOKEN` + `AWIN_PUBLISHER_ID`) — revisão: teste local OK; falta o token na VPS
- ✅ Token da Awin na VPS (08/12): `./robo.sh redes` mostra "aprovaram você (API): Carraro BR, Clovis Calçados BR, Phyto (BR)"; liberadas: Carraro e Clovis — revisão: print do dono
- ✅ 09/12: 22 lojas aprovaram (API): Adcos, Allugator, Arno, Camilovers, Carraro, Clovis, Fastshop, Hope Lingerie, KaBuM, Lalibela, Lego, Oceane, Olympikus, Phyto, Sam's Club, Shark-Ninja, Spicy, TEKA, Technos, Trocafy, Vitre e outras; `./robo.sh redes` agora mostra, por loja, quantas ofertas com desconto real o feed tem — revisão: print do dono + teste local
- 👉 Refazer os links do Create-a-Feed com todas as aprovadas (um por formato) e decidir loja a loja pela tabela do `./robo.sh redes` — resp.: dono
- ✅ Regra 41 (08/12): loja só posta com a liberação do dono; lojas novas no relatório diário; `./robo.sh redes` — revisão: testes locais OK
- ✅ 1º feed gerado (08/12, Carraro): 1.638 produtos em estoque, **nenhum com desconto** no feed, então nada sai dela; robô aceita o formato Google — revisão: feed real testado aqui
- ⬜ Link do Create-a-Feed em `AWIN_FEED_URL` no `.env` da VPS (tem chave: nunca no Git) — resp.: dono
- ⬜ Liberar as 3 aprovadas pelo dono: `./robo.sh redes liberar Clovis Carraro Phyto` — resp.: dono
- ✅ Lomadee (08/12): conta no CNPJ, canais "Achadinhos da Lay WhatsApp" e Instagram ativos; SHEIN, Mobly e Dyson permitem grupos de WhatsApp — revisão: relatório do Claude do PC conferido pelo dono
- ✅ Código Lomadee pronto (08/12): `robo/lomadee.py` usa a API oficial (catálogo das marcas em segundo plano + link curto do canal do WhatsApp na hora de postar); ~20% dos posts (`LOMADEE_PROPORCAO`) — revisão: testes locais com dados de exemplo OK; falta a chave real
- ✅ Chave na VPS com campaigns:read (08/12). Diagnóstico (`./robo.sh lomadee`): SHEIN, Mobly e Dyson **não têm catálogo** de produtos; o catálogo da API só tem 1 marca (Friopeças, ar-condicionado); campanhas no ar: SHEIN 0, Mobly 1, Dyson 0 — revisão: print do dono
- ✅ SHEIN pela planilha (08/12): link normal da loja colado na planilha vira link do canal do WhatsApp sozinho; se não der, não posta (sem comissão) — revisão: teste local OK
- ⚠️ SHEIN 100% automática: impossível por caminho oficial hoje (nem Awin, nem catálogo da Lomadee)

## A3. Magalu (Influenciador Magalu)
**Próximo passo:** pausado — dono desligou a planilha em 12/12; Magalu só volta se houver caminho automático (API/feed). resp.: dono.
- ✅ Conta aprovada (divulgador 2323346, parceiro 3440) e link conferido pelo dono (07/12)
- ✅ Códigos automáticos (07/12): link magazineluiza.com.br colado na planilha vira link do afiliado sozinho — revisão: testes locais OK
- 👉 Pôr `MAGALU_PARTNER_ID=3440` e `MAGALU_PROMOTER_ID=2323346` no `.env` da VPS + `./robo.sh atualizar` — resp.: dono
- ⬜ Busca 100% automática: o site da Magalu bloqueia robôs (HTTP 403) e não há API de afiliados; burlar o bloqueio está fora de cogitação. Avaliar rede de afiliados com feed oficial (ex.: Lomadee) — resp.: sessão principal

## A2. Amazon
**Próximo passo:** pausado — dono desligou a planilha em 12/12 (sem método manual); Amazon só volta por caminho automático (API de produtos dos Associados). resp.: dono.
- ✅ Conta no Amazon Associados (tag laynnerballes-20), canais cadastrados
- ✅ Fila manual (planilha → robô posta): 1ª oferta real postada em 28/11
- ✅ Robô no automático (28/11), por enquanto só no grupo de teste
- 👉 Cadastrar produtos na planilha todo dia (e marcar ativo = não no Box de Shakespeare) — resp.: dono
- ✅ Tag automática (07/12): link amazon.com.br colado sem tag (ou com tag de outra pessoa) recebe `laynnerballes-20` sozinho — revisão: testes locais OK
- 👉 Pôr `AMAZON_TAG=laynnerballes-20` no `.env` da VPS + `./robo.sh atualizar` — resp.: dono
- ⬜ Creators API (busca 100% automática): exige **10 vendas em 30 dias** (a PA-API antiga foi desligada em 2026) — resp.: Amazon (análise); depois sessão principal

## A3. Mercado Livre
**Próximo passo:** pausado — dono desligou a planilha em 12/12; Mercado Livre só volta por caminho automático. resp.: dono.
- ✅ Conta no Programa de Afiliados e Criadores (29/11) — revisão: dono informou
- 👉 Produtos na fila manual (`loja = mercadolivre`, link do gerador do painel) — resp.: dono

## A4. TikTok Shop
**Próximo passo:** dono confirma se já tem conta de afiliado do TikTok Shop.
- 👉 Conta de afiliado do TikTok Shop e regras de divulgação — resp.: dono (o Claude pesquisa as regras)
- ⬜ Produtos na fila manual (`loja = tiktokshop`) — resp.: dono

## B. Instagram e Facebook (sessão Instagram)
**Próximo passo:** seguir o aquecimento (posts manuais) com a sessão Instagram.
- ✅ @achadinhosdalay40 profissional + Página do Facebook vinculada — revisão: dono confirmou (25/11) e conferido no Metricool
- ✅ Metricool conectado (marca "laycmballes") — revisão: conferido pelo conector (`getBrandSettings`, 25/11)
- 👉 Capa do Facebook v2 e bios: rascunho pronto, falta a aprovação — resp.: dono
- ✅ Post 1 "Quem somos" (Dia 1 do aquecimento) — revisão: aprovado pelo dono (25/11) + travas OK; publicado à mão. legenda v2 sem "só Shopee": dono vai editar no post (opção A, 01/12)
- 👉 Aquecimento de 1 a 2 semanas (posts manuais) — resp.: dono + sessão Instagram
- 👉 Link da landing na bio, com UTM (o grupo já está aberto) — resp.: dono + sessão Instagram
- ⬜ Reels automáticos com produto real (modelo do criativo v3 pronto; voz só com aprovação) — resp.: sessão Instagram, revisão do `promo-critico`

## C. Landing page (sessão Landing)
**Próximo passo:** dono roda `git pull` na VPS (convite novo do grupo) e testa o botão no celular; depois envia responsável + número do Pixel.
- 👉 Convite do grupo trocado (o antigo foi redefinido no WhatsApp em 01/12): botão aponta para o link novo — revisão: href conferido no teste; falta o dono testar no celular — resp.: dono roda `git pull` e testa
- ✅ TikTok Shop incluído (4 lojas): subtítulo com "lojas parceiras" e rodapé citando as 4 + "não somos nenhuma dessas lojas" — revisão: dono aprovou a prévia (01/12) + travas OK + cabe na tela
- ✅ No ar desde 25/11 em https://achadinhosdalay.ballestech.com.br (Caddy na VPS, pasta `landing/`), ainda sem divulgação — revisão: dono aprovou o visual 3D, a tela única e a frase (25/11); a conformidade só libera a divulgação com o link do grupo e, depois, o consentimento do Pixel
- ✅ Rodapé com Shopee, Amazon e a frase de Associado da Amazon (28/11) — revisão: travas (`conferir_tudo.py`) OK; frase conferida em fontes de terceiros, falta o dono conferir no contrato oficial
- ✅ Alinhada ao guia da marca (29/11): fonte Poppins hospedada na própria página (3 arquivos de 8 KB) e "Promoção sujeita a alteração de preço e estoque" — revisão: travas OK + cabe na tela medido em 360×640, 390×664 e 1440×860
- 👉 Rodapé com "Atendimento: WhatsApp" (número oficial = chip do robô, link wa.me) e antigolpe "Só atendemos pelo número oficial" — resp.: dono aprova a prévia e roda `git pull` na VPS
- ✅ Grupo ABERTO ao público: botão da landing liberado (`grupoLiberado: true`, 29/11) — revisão: dono autorizou ("pode abrir o grupo") após o parecer da conformidade; conferido no ar (config.js publicado com `true`, página 200)
- 👉 Rodapé e textos com as 3 lojas (Shopee, Amazon, Mercado Livre) e sem promessa de "desconto" (regra 30) — resp.: dono aprova a prévia
- 👉 Banner "Aceitar / Recusar" + `privacidade.html` prontos, com as 4 correções da conformidade (cookies apagados no domínio-raiz, finalidade completa no banner, Recusar com o mesmo destaque, política completa) + trava (sem responsável, o Pixel não liga) — revisão: `promo-conformidade` APROVADO assim que `responsavel` e `pixelId` forem preenchidos; advogado revisa CPF/CNPJ e enquadramento — resp.: dono envia nome + CPF/CNPJ + e-mail e o número do Pixel; sessão Landing liga
- ⬜ Atualizar a VPS depois de cada mudança: `cd /opt/tutoriais && git pull` — resp.: dono

## E. Marca 2: beleza coreana (K-beauty) — plano em `clientes/kbeauty/PLANO.md`
**Próximo passo:** dono envia a lista das lojas confiáveis (nome + link na Shopee + fonte da lista).
- 👉 Lista branca de lojas oficiais coreanas — resp.: dono
- ⬜ Nome da marca, @ do Instagram, logo e cores — resp.: dono (o Claude pode propor)
- ⬜ Subdomínio da landing própria — resp.: dono
- ⬜ Segundo robô na VPS (`.env` próprio, grupo próprio, lista branca) — resp.: sessão principal
- ⬜ Landing própria (cópia do template) — resp.: sessão Landing
- ⬜ Criativos e anúncios próprios (com crítico + conformidade) — resp.: sessão Instagram + dono (orçamento)

## F. Painel de métricas (sessão Painel) — plano em `painel/PLANO-PAINEL.md`
**Próximo passo:** dono usa o painel por alguns dias e diz o que ajustar (metas no `.env`, seções).
- 👉 Prévia do painel com a marca do Achadinhos pronta em `painel/site/` (dados de exemplo; revisão: crítico 7/10 na 1ª rodada e 8,5/10 na 2ª), aguardando o OK — resp.: dono (aprovar) + sessão Painel (ajustes)
- ✅ Publicado em `painel.ballestech.com.br/lay/` com a mesma senha do painel das ofertas (01/12) — revisão: dono confirmou que está rodando; crítico 8,5/10 na prévia
- ✅ Dados reais: o robô gera o `dados.json` a cada 30 min (posts, pedidos e comissão da Shopee, membros, saúde, STATUS) (01/12) — revisão: rodou na VPS ("Painel de métricas atualizado"), Shopee aceitou o relatório; dono confirmou
- ✅ Amazon/ML sem planilha de vendas: o painel mostra só os posts dessas lojas (01/12) — revisão: decisão do dono
- ✅ Menu de período no painel: últimos 7 e 30 dias e cada mês (histórico guardado no SQLite; a Shopee só devolve ~3 meses) — revisão: travas OK + testado com 2 meses de dados simulados; falta o dono ver na tela
- ✅ Instagram fora do painel automático: sem API do Metricool (01/12) — revisão: decisão do dono; números do IG lidos pelo Claude na conversa (marca laycmballes)
- ⏳ Boas-vindas no grupo com as 5 melhores do dia quando entra gente (máx. 1 a cada 3 h, nunca no privado) — resp.: sessão principal (encaminhado em 01/12, aprovado pelo dono)

## G. Criativos e tráfego pago (sessão Tráfego) — plano em `trafego/PLANO-TRAFEGO.md`
**Próximo passo:** a sessão Tráfego combina com o dono o orçamento de teste e os 3 ângulos.
- 👉 Orçamento, objetivo e público do teste — resp.: dono + sessão Tráfego
- ⬜ 3 criativos (revisados pelo crítico e pela conformidade) — resp.: sessão Tráfego
- ✅ Roteirista magnético v2 (regra 42): estrutura "conteúdo primeiro", 3 ganchos com checklist, leitura de retenção no crítico e biblioteca `trafego/ganchos.md` (08/12) — revisão: dono pediu; travas OK; o 1º roteiro novo passa pelo crítico
- ⬜ Campanha em rascunho → prévia → ligar só com o OK — resp.: dono

## D. Depois que tudo estiver no ar
**Próximo passo:** nada até o grupo ser divulgado.
- ⬜ Coleta de métricas (relatório da Shopee, reações, checagem de saúde) — resp.: `promo-desenvolvedor`
- ⬜ Frase de efeito por produto via IA; posts de conversa (bom dia, datas) — resp.: `promo-desenvolvedor` + `promo-redator`
- ⬜ Antes de vender: código em repositório **privado** — resp.: dono + sessão principal
