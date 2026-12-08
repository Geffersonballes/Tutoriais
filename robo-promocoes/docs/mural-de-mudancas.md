# Mural de mudanças de processo

Uma entrada por mudança de processo (mais recente em cima). No começo de cada sessão, o Claude lê este mural e conta ao
dono o que é novo. Trava: `robo-promocoes/ferramentas/conferir_mural.py`.






## 2026-12-08 — Regra 42: roteiros de vídeo magnéticos

- **O que é:** o `promo-roteirista` foi reescrito (v2). Todo roteiro diz o tipo: **A** (Reels orgânico de produto) ou
  **B** (anúncio pago do grupo, sem marca de loja, botão "Saiba mais" para a landing). A estrutura é "conteúdo
  primeiro": 0–3 s só atenção, com imagem em movimento já no 1º quadro; 3–8 s conteúdo; um loop aberto; prova; fecha o
  loop e um único CTA. Um microgancho a cada 2–3 s, cerca de 3 palavras por segundo. Sempre 3 ganchos (curiosidade,
  dor/situação, demonstração), cada um com um checklist de 7 itens. Média abaixo de 8 reescreve. Item 7 (verdade e
  regras) abaixo de 10 veta. Nova biblioteca: `robo-promocoes/trafego/ganchos.md`.
- **No que ajuda:** no método do dono, vídeo de conteúdo teve 53% de gancho e 15,5 s de tempo médio; anúncio comum,
  17–29% e 2,5–5,5 s. O que funciona fica guardado e não se repete o que falhou.
- **O que muda para cada um:**
  - **Dono:** escolhe entre 3 ganchos já pontuados. O vencedor é o de menor custo por membro novo.
  - **Sessões Instagram e Tráfego:** pedem o roteiro dizendo o tipo (A ou B). Antes de gravar, leem
    `trafego/ganchos.md` (aprovados e reprovados).
  - **Agentes:** o `promo-critico` faz a "leitura de retenção" (diz o segundo exato em que o vídeo arrasta e dá 2
    reescritas). O `promo-analista-de-metricas` grava gancho, retenção 25% e custo por membro em `trafego/ganchos.md`.
    Metas de referência: gancho ≥30%, retenção 25% ≥35%, tempo médio acima de 6 s.

## 2026-12-08 — Awin: o relatório avisa quais lojas aprovaram

- **O que é:** com `AWIN_API_TOKEN` e `AWIN_PUBLISHER_ID` no `.env`, o robô pergunta todo dia à API oficial da Awin
  quais lojas aprovaram a conta e põe as **novas** no relatório das 8h. `./robo.sh redes` também mostra a lista.
- **No que ajuda:** ninguém precisa abrir o painel da Awin para saber quem aprovou.
- **O que muda para cada um:** o dono traz a lista para a sessão principal, que baixa o feed da loja e diz quantas
  ofertas reais ela teria; o dono decide (regra 41).

## 2026-12-08 — Regra 41: loja da Awin só posta com a liberação do dono

- **O que é:** mesmo aprovada pela Awin, uma loja só entra no grupo depois que o dono libera. Loja nova que aparece no
  feed vai para o **relatório diário no WhatsApp** como "esperando sua decisão". Para decidir:
  `./robo.sh redes liberar <loja>` ou `./robo.sh redes bloquear <loja>`, e `./robo.sh redes` lista tudo.
- **No que ajuda:** com 190 pedidos feitos, entra loja de todo tipo; nada vai para o grupo sem passar pelo dono.
- **O que muda para cada um:**
  - **Dono:** lê o relatório e libera ou bloqueia. Clovis, Carraro e Phyto já estão aprovadas.
  - **Sessão principal:** avisa o dono a cada loja nova e nunca libera sozinha.

## 2026-12-08 — Lomadee: SHEIN, Mobly e Dyson no automático pela API oficial

- **O que é:** o robô lê o catálogo das marcas aprovadas na Lomadee (`LOMADEE_MARCAS`) em segundo plano, a cada 6 h,
  e na hora de postar gera o link curto (lmdee.link) do **canal do WhatsApp**. Se esse canal não tiver link, ele não
  posta com o link de outro canal. Mesmos filtros da Awin: desconto real, proibidos, repetidos e lojas alternadas.
  Cerca de 20% dos posts (`LOMADEE_PROPORCAO`) vêm da Lomadee.
- **No que ajuda:** a SHEIN entra no grupo sem usar login nem cookie, pelo caminho oficial.
- **O que muda para cada um:**
  - **Dono:** cria a chave da API no painel e põe no `.env` da VPS.
  - **Próximos clientes:** criam um canal "WhatsApp" na Lomadee antes de gerar a chave.

## 2026-12-07 — Awin: lojas novas no automático pelo feed oficial

- **O que é:** o robô lê o feed oficial de produtos da Awin (SHEIN BR, C&A, Renner, Nike, KaBuM e as outras lojas que
  aprovarem a conta). O link com comissão já vem no feed. Ele filtra desconto real (`AWIN_DESCONTO_MINIMO`, padrão 20%),
  produto proibido (NBCAL) e repetido, escolhe pela economia em reais e alterna as lojas. Cerca de 30% dos posts
  (`AWIN_PROPORCAO`) vêm da Awin quando há oferta; o resto continua na Shopee. Se o feed cair, segue só com a Shopee.
- **No que ajuda:** mais lojas no grupo sem trabalho manual e sem usar login de ninguém (caminho oficial).
- **O que muda para cada um:**
  - **Dono:** pede os programas das lojas na Awin e, depois, põe o link do Create-a-Feed no `.env` da VPS.
  - **Curador:** vigia o "preço de" das lojas novas (desconto inflado).

## 2026-12-07 — Magalu: o robô coloca os códigos do afiliado sozinho

- **O que é:** com `MAGALU_PARTNER_ID` e `MAGALU_PROMOTER_ID` no `.env`, todo link `magazineluiza.com.br` da
  planilha ganha os códigos do afiliado (como o "Gerador de link" do painel faz), com `utm_source=whatsapp`.
  O painel de vendas passa a mostrar a Magalu separada.
- **No que ajuda:** basta colar o link da página do produto; nenhum post da Magalu sai sem comissão.
- **O que muda para cada um:**
  - **Dono:** coloca os 2 códigos no `.env` da VPS e roda `./robo.sh atualizar`.
  - **Próximos clientes:** pegam os 2 códigos de um link gerado no painel deles (o link curto onelink só abre no
    navegador; copie o endereço longo da barra).
- **Limite:** o site da Magalu bloqueia robôs, então a busca de produtos ainda não é automática.

## 2026-12-07 — Amazon: o robô coloca a tag de Associado sozinho

- **O que é:** com `AMAZON_TAG` no `.env`, todo link `amazon.com.br` da planilha recebe a tag da conta e fica limpo
  (`/dp/ASIN?tag=...`). Se o link vier com a tag de outra pessoa, ela é trocada. Links curtos (link.amazon, amzn.to)
  já vêm com a tag e ficam como estão.
- **No que ajuda:** dá para colar o link direto da página do produto, sem passar pelo SiteStripe, e nenhum post sai
  sem comissão.
- **O que muda para cada um:**
  - **Dono:** coloca `AMAZON_TAG=laynnerballes-20` no `.env` da VPS e roda `./robo.sh atualizar`.
  - **Próximos clientes:** a tag de cada um vai no `.env` dele.
- **Busca 100% automática na Amazon:** só com a Creators API, que exige 10 vendas em 30 dias.

## 2026-12-05 — Ofertas mais relevantes: economia em reais e produtos de alto valor (regra 40)

- **O que é:**
  - **Por que só vinha produto barato:**
    - as palavras eram só de "achadinhos";
    - o filtro exigia 20% de desconto, e um PS5 com R$ 300 a menos dá ~8%;
    - o robô escolhia pela maior %, e a presilha de 70% ganhava da TV com R$ 500 a menos.
  - **Agora:**
    - escolhe pela **economia em reais** × vendas;
    - produto de **R$ 500 ou mais** passa com **5%** de desconto e 10 vendas;
    - nicho novo **"alto valor"** (PS5, Xbox, Switch, iPhone, Galaxy, Smart TV, notebook, iPad, AirPods, Apple
      Watch, robô aspirador, geladeira…), **sempre com vez dobrada**.
- **No que ajuda:** o grupo passa a ter ofertas que chamam atenção e são compartilhadas, além dos achadinhos.
- **O que muda para cada um:**
  - **Dono:** roda `./robo.sh atualizar` e confere `PRECO_MAXIMO=0` no `.env` (com 300, o caro continua barrado).
  - **Curador:** vigia se o "de" dos produtos caros é real, porque desconto pequeno também pode vir inflado.
## 2026-12-05 — Posts têm prioridade na API da Shopee (incidente 2: 1 post e parou)

- **O que é:**
  - A API de afiliados tem limite de chamadas por hora. A mineração em paralelo competia com os posts. Além disso,
    a recusa por limite (HTTP 429) ou um erro de rede não era tratada como "tente de novo".
  - **Agora:**
    - toda chamada passa por um controle de ritmo;
    - os **posts passam na frente**, esperando no máximo cerca de 1 s;
    - a mineração só chama a cada 4 s (`SHOPEE_INTERVALO_MINERACAO`) e sempre espera os posts;
    - erros HTTP viram "tente de novo" no plano B.
- **No que ajuda:** a mineração nunca mais tira a vez dos posts, e o robô respeita a cota da Shopee.
- **O que muda para cada um:**
  - **Dono:** roda `./robo.sh atualizar`.
  - **Todos:** a mineração de cerca de 420 palavras passa a levar uns 30 a 40 min, sempre em segundo plano.
## 2026-12-05 — Mineração em segundo plano (incidente: robô parado desde 8h40)

- **O que é:**
  - **O problema:** com cerca de 420 palavras, a mineração rodava antes de cada post e segurava o robô. Cada `atualizar`
    que mudava a lista disparava uma nova mineração. Se a Shopee ficasse lenta ou recusasse buscas, cada palavra podia
    levar até ~2 min (5 tentativas), e o robô passava horas sem postar.
  - **Agora:**
    - a mineração roda **em segundo plano**, e os posts continuam com a lista anterior;
    - cada palavra tem só 2 tentativas;
    - se a Shopee recusar 15 buscas seguidas, o robô pausa 2 min. Na 4ª vez, para e usa o que já conseguiu;
    - se a mineração falhar, só tenta de novo depois de 3 h (`MINERACAO_REPETIR_HORAS`).
- **No que ajuda:** mudar nicho ou palavra nunca mais para os posts.
- **O que muda para cada um:**
  - **Dono:** roda `./robo.sh atualizar`. O log mostra "Mineração começou em segundo plano" e, ao terminar,
    "Mineração do dia: N palavras em X min".
  - **Gestor:** lição registrada no manual: tarefa longa nunca roda no mesmo fluxo dos posts.
## 2026-12-04 — Bebê: tudo o que é permitido + trava da NBCAL (regra 39)

- **O que é:** o nicho bebê passou de 8 para 34 palavras:
  - enxoval, roupa, manta, sapatinho;
  - higiene, banho, fralda, lenço;
  - alimentação (prato de silicone, cadeira de alimentação);
  - passeio (carrinho, cadeirinha, canguru);
  - segurança (protetor de tomada, trava);
  - quarto (kit berço, mosquiteiro, babá eletrônica).

  **Trava nova:** o robô barra pelo **nome do produto**, em qualquer nicho, loja ou planilha, mamadeira, chupeta,
  bico, protetor de mamilo, fórmula infantil e leite em pó. A Lei 11.265/2006 (NBCAL) proíbe promover esses itens.
  Andador também fica de fora.
- **No que ajuda:** mais ofertas para mães e pais, sem risco de denúncia nem de multa.
- **O que muda para cada um:**
  - **Dono:** roda `./robo.sh atualizar`.
  - **Brinquedo de bebê e mordedor:** continuam só pela planilha, conferidos à mão (selo do Inmetro).
## 2026-12-04 — Sem limite de preço (regra 38)

- **O que é:**
  - O robô deixou de barrar produto por preço. Antes, só postava entre R$ 10 e R$ 300.
  - Os outros filtros continuam: desconto de 20% a 80%, nota mínima, vendas mínimas e sem repetidos.
- **No que ajuda:** móveis, eletrodomésticos, celulares e outros produtos mais caros passam a entrar. Produtos
  baratinhos de R$ 2 a R$ 9 (presilha, chaveiro) também.
- **O que muda para cada um:**
  - **Dono:** na VPS, troca no `.env` `PRECO_MINIMO=0` e `PRECO_MAXIMO=0`. O `.env` antigo tem 10 e 300, e ele vale
    mais que o código.
  - **Curador:** vigia se os itens muito baratos viram "spam" no grupo. Se virarem, volta um mínimo pequeno
    (ex.: `PRECO_MINIMO=5`).
## 2026-12-04 — Mais 9 nichos (43 no total) e mineração refeita na hora (regra 36)

- **O que é:**
  - **Nichos novos:**
    - acessórios de cabelo (adulto e infantil);
    - utilidades do dia a dia (cozinha, quarto, banheiro);
    - utilidades tecnológicas;
    - piscina e verão;
    - móveis;
    - eletrodomésticos;
    - cama, mesa e banho;
    - brinquedos educativos;
    - hobbies e jogos para adultos (quebra-cabeça de 1000 peças, LEGO Technic, drone, pintura por números).
  - "Brinquedo para adulto" no sentido erótico continua proibido (regra de produtos proibidos; WhatsApp e Meta).
  - Agora a mineração refaz a lista do dia na hora sempre que a lista de candidatas muda, sem esperar as 05h.
- **No que ajuda:** o grupo fica mais variado. Quem procura algo da casa, das crianças ou de hobby acha oferta.
- **O que muda para cada um:**
  - **Dono:** roda `./robo.sh atualizar`. A 1ª mineração depois disso leva mais tempo (~390 buscas), e os posts
    esperam até ela terminar.
  - **Móveis e eletrodomésticos:** muitos passam de R$ 300 (`PRECO_MAXIMO`) e ficam de fora. É só aumentar o limite
    se quiser.
## 2026-12-04 — Mais 6 nichos: geek, moda masculina, moda infantil e calçados (regra 36)

- **O que é:** entram 6 nichos novos:
  - **geek:** action figure, Funko, anime, cubo mágico, card game…
  - **moda masculina**;
  - **moda menino** e **moda menina**;
  - **calçados femininos** e **calçados infantis**, além dos calçados masculinos que já existiam.

  Agora são 34 nichos e 293 palavras. A lista do dia fica com cerca de 73 palavras, 2 por nicho.
- **No que ajuda:** o grupo atende homens, crianças e o público geek, e não só casa e beleza.
- **O que muda para cada um:**
  - **Dono:** roda `./robo.sh atualizar`.
  - **Todos:** a mineração das 05h passa a levar mais tempo (~290 buscas), e os posts esperam até ela terminar.
  - **Loja "koksara":** é a Koksara (nome corrigido pelo dono).
## 2026-12-04 — Produtos coreanos e lojas favoritas (regra 37)

- **O que é:**
  - Entra o nicho "coreanos": skincare, protetor solar, máscara facial, lip tint, BB cream…
  - Entram as **lojas favoritas**: o dono cadastra lojas da Shopee com `./robo.sh lojas medicube "glory of seoul"
    kokeshi lovito`, e cada loja ganha uma vez própria no rodízio.
  - Nas lojas favoritas, o desconto mínimo é 10% e as vendas mínimas são 10, porque loja oficial dá desconto menor.
- **No que ajuda:** entram no grupo produtos de marcas que o público já procura e de lojas oficiais, com menos risco de
  falsificação.
- **O que muda para cada um:**
  - **Dono:** roda `./robo.sh atualizar` e depois `./robo.sh lojas …`. Se a Shopee não achar a loja pelo nome, manda o
    link de um produto dela.
  - **Conformidade:** acompanha os cosméticos coreanos que vêm de vendedor comum (pelo nicho de palavra-chave), por
    causa da notificação na Anvisa.
## 2026-12-04 — Mais 5 nichos das categorias da Shopee (regra 36)

- **O que é:** entram 5 nichos novos: moda feminina, moda praia, calçados masculinos, celular e informática e motos.
  - Para celular e informática, entram só acessórios (capinha, película, cartão de memória, pen drive, SSD…), porque
    o filtro de preço vai até R$ 300.
  - Agora são 27 nichos e 235 palavras, e a lista do dia passa a ter cerca de 59 palavras (2 por nicho).
- **No que ajuda:** cobre categorias que vendem muito na Shopee (a moda feminina foi a nº 1 em 2025) e públicos novos
  (motociclistas).
- **O que muda para cada um:** o dono roda `./robo.sh atualizar`. Ficaram de fora, por decisão do dono: móveis, livros,
  alimentos e bebidas, câmeras e drones.
## 2026-12-04 — Mais nichos e rodízio no grupo (regra 36)

- **O que é:**
  - **22 nichos e cerca de 200 palavras:** antes eram 12 nichos e 126 palavras. Os nichos novos são bebê, banheiro,
    papelaria, ferramentas, jardim, masculino, viagem, festa, games e bem-estar; a categoria carro ganhou mais palavras.
  - **Lista do dia:** a mineração das 05h garante as 2 melhores palavras de cada nicho.
  - **Rodízio:** cada post vem do nicho que está há mais tempo sem aparecer.
  - **Nichos da época:** têm vez dobrada (em dezembro, Natal e Ano Novo; em janeiro, papelaria).
  - O log passa a mostrar o nicho de cada post.
- **No que ajuda:** o grupo para de ficar só em casa, beleza e Natal; mais gente encontra algo do seu interesse.
- **O que muda para cada um:**
  - **Dono:** roda `./robo.sh atualizar`. Pode mudar o destaque com `NICHOS_DESTAQUE` no `.env`.
  - **Minerador de palavras:** cura as novas listas.
  - **Analista de postagens:** compara os cliques por nicho.
## 2026-12-04 — Produto parecido não repete (regra 35)

- **O que é:**
  - Até agora, o robô só barrava o mesmo anúncio (mesmo ID da Shopee) por 7 dias. O mesmo produto vendido por outra
    loja tem outro ID e passava.
  - Agora ele também barra, por 3 dias, produto com o nome 70% igual a um post recente.
  - Numa mesma busca, ele fica com uma versão só de cada produto.
  - Produto do mesmo tipo de um dos últimos 6 posts vai para o fim da fila.
  - Comando novo: `./robo.sh repetidos`, que mostra os pares parecidos das últimas 48 h.
- **No que ajuda:** o grupo para de ver o mesmo produto várias vezes e recebe mais variedade, o que reduz quem sai do
  grupo por cansaço.
- **O que muda para cada um:**
  - **Dono:** roda `./robo.sh atualizar` na VPS.
  - **Ajustes no `.env`:**
    - `PARECIDO_DIAS`: quantos dias o produto parecido fica de fora;
    - `PARECIDO_LIMITE`: quanto o nome precisa ser igual (0,7 = 70%);
    - `VARIEDADE_POSTS`: quantos posts recentes contam para a variedade.
  - **Curador:** confere `./robo.sh repetidos` na revisão semanal.
## 2026-12-04 — Roteirista aprende com o 1º roteiro

- **O que é:** o `promo-roteirista` passou a seguir 5 lições do 1º roteiro (potes de vidro), vindas do crítico e da
  conformidade:
  - o Reels sai sem preço por padrão;
  - o CTA tem até 12 palavras e diz "grupo do WhatsApp";
  - o aviso de afiliado vai na 1ª linha da legenda;
  - quando usa a voz clonada, é preciso ativar o rótulo "Informações de IA";
  - nada de isca como "espera o preço".
- **No que ajuda:** os próximos roteiros já saem aprovados na 1ª rodada, sem gastar crédito refazendo voz.
- **O que muda para cada um:**
  - **Dono:** ao postar Reels com voz, ativa o rótulo de IA.
  - **Sessões Instagram e Tráfego:** seguem essas regras ao montar o vídeo.
## 2026-12-02 — Novo agente `promo-roteirista` (roteiros de vídeo magnéticos)

- **O que é:** um agente só para roteiro de Reels, Stories e anúncios em vídeo. Ele segue uma estrutura fixa: gancho nos
  2 primeiros segundos, pergunta que só se responde no fim, produto funcionando na tela, preço conferido e um único
  pedido (link na bio). Ele entrega 3 ganchos diferentes para teste e só entrega roteiro com nota 8 ou mais no autoteste.
- **No que ajuda:** vídeos que prendem mais e levam mais gente ao grupo, sem urgência falsa nem promessa sem prova.
- **O que muda para cada um:**
  - **Dono:** pede "roteiro do próximo vídeo" e aprova antes de gerar a voz (a voz gasta crédito).
  - **Sessões Instagram e Tráfego:** usam o roteirista antes de produzir vídeo; o `promo-copywriter` fica com o texto
    do anúncio e a legenda.
  - **Crítico e conformidade:** revisam o roteiro como hoje.
## 2026-12-01 — Mineração automática diária (regra 34)

- **O que é:** todo dia às 05h o robô roda a mineração sozinho e passa a usar as ~40 palavras que mais vendem, com
  equilíbrio entre categorias. O relatório das 8h mostra as campeãs e o que saiu. O `SHOPEE_PALAVRAS` do `.env` vira reserva.
- **No que ajuda:** o grupo acompanha o que está vendendo, sem ninguém trocar a lista à mão.
- **O que muda para cada um:**
  - **Dono:** pode fixar palavras com `PALAVRAS_FIXAS` e desligar com `MINERACAO_AUTO=nao`.
  - **Agente `promo-minerador-de-palavras`:** passa a curar a lista de candidatas (`CANDIDATAS` em `robo/mineracao.py`)
    e a lista de proibidas, em vez de montar a lista do dia.
## 2026-12-01 — Mineração de palavras-chave (agente + ./robo.sh minerar)

- **O que é:**
  - novo agente `promo-minerador-de-palavras`;
  - novo comando `./robo.sh minerar`, que testa cerca de 120 palavras candidatas na Shopee e as ranqueia pelo que
    **mais vende** entre as ofertas que passam no nosso filtro. Ele não posta nada.
  - O agente junta esse ranking com as tendências da época e entrega a lista pronta para o `.env`.
- **No que ajuda:** as palavras do robô passam a ser escolhidas por dados de venda, e não por chute; o grupo recebe mais
  ofertas que as pessoas compram.
- **O que muda para cada um:**
  - **Dono:** rodar `./robo.sh minerar` 1 vez por semana (ou pedir ao agente) e colar o comando sugerido.
  - **Curador e crítico:** revisam a lista antes de trocar.
  - **Gestor:** acompanha se os posts e os cliques melhoram depois de cada troca.
## 2026-12-01 — Boas-vindas automática no grupo (regra 33)

- **O que é:** quando o número de membros sobe, o robô posta no próprio grupo uma saudação com até 3 ofertas da Shopee de
  hoje, com a hora de cada preço e o aviso de afiliado. Sai no máximo 1 vez a cada 3 h e 2 vezes por dia. Fica desligada
  (`BOASVINDAS_ATIVO=nao`) até o dono aprovar a prévia (`./robo.sh boasvindas`, que manda só para o dono).
- **No que ajuda:** quem chega já vê ofertas, sem mensagem no privado (que traria risco de banimento e de LGPD).
- **O que muda para cada um:**
  - **Dono:** aprovar a prévia e ligar a boas-vindas.
  - **Sessão Painel:** ignorar ids `boasvindas:` (o top 5 e o relatório já ignoram).
  - **Pendências de LGPD:** conferir se a Evolution guarda contatos/chats (`DATABASE_SAVE_DATA_CONTACTS`/`CHATS`) e
    declarar o canal no ML para incluir itens do ML.
## 2026-12-01 — Ritmo de 5 minutos (decisão do dono, com riscos registrados)

- **O que é:** o intervalo entre os posts caiu para 5 minutos (`INTERVALO_MINUTOS=5`), o que dá cerca de 200 posts/dia das 06h às 23h.
- **No que ajuda:** mais ofertas, e com isso mais chances de clique.
- **O que muda para cada um:**
  - **Dono:** observar no relatório e no grupo se aparece aviso do WhatsApp, queda de entrega ou saída de membros.
  - **Gestor:** medir as saídas do grupo e os cliques por post. Se aparecer sinal de bloqueio, propor voltar a 10–15 min.
## 2026-12-01 — Shopee no automático e desconto máximo de 80%

- **O que é:** a Shopee passa a alimentar o robô sozinha, alternando com a planilha (que tem prioridade). A **regra 32**
  deixa de fora as ofertas com mais de 80% de desconto.
- **No que ajuda:** o grupo ganha ofertas o dia todo sem trabalho manual, sem passar adiante preço de referência inflado.
- **O que muda para cada um:** o dono pode ajustar `DESCONTO_MINIMO`/`DESCONTO_MAXIMO` no `.env`. O relatório das 8h
  passa a mostrar os posts da Shopee. O curador de ofertas acompanha se o teto de 80% está cortando ofertas boas.
## 2026-12-01 — Shopee liberada: indicador de espera fechado

- **O que é:** a Open API da Shopee foi liberada. O indicador "tempo parado esperando a Shopee" fechou em **6 dias**
  (pedido em 25/11). O lembrete do relatório das 8h para de aparecer assim que as chaves estiverem no `.env`.
- **No que ajuda:** a Shopee vira o motor automático do grupo. O prazo real fica registrado para prometer ao próximo cliente.
- **O que muda para cada um:** o dono grava as chaves (`./robo.sh chaves-shopee`) e roda o teste. O manual de replicação passa
  a avisar que a liberação da Shopee leva cerca de 1 semana.
## 2026-11-29 — Grupo aberto ao público

- **O que é:** o dono autorizou abrir o grupo. O botão da landing foi liberado (`grupoLiberado: true`). A abertura
  ficou registrada na auditoria como decisão do dono, tomada antes de cumprir todas as condições da conformidade.
- **No que ajuda:** o funil Instagram → landing → grupo passa a funcionar de ponta a ponta.
- **O que muda para cada um:**
  - **Dono:** rodar `git pull` na VPS e concluir as condições abertas no STATUS.
  - **Sessão Instagram:** pode pôr o link da landing na bio.
  - **Todos:** daqui em diante o grupo tem público real, então os posts passam a contar nos indicadores.
  - **Lição de processo:** não esconder a saída do `conferir_tudo.py` com `| tail`. A falha passou despercebida e o commit
    saiu sem a entrada no mural. Esta entrada corrige isso.

## 2026-11-29 — Correções da conformidade antes de abrir o grupo

- **O que é:**
  - **Regra 31:** a Amazon passa a sair em modo seguro, sem preço e sem imagem, só com o link e a frase de Associado.
    O Top 5 do dia não inclui a Amazon.
  - **Regra 30:** sem desconto real, a oferta não usa frase de "desconto".
  - **Regra 29:** o "preço de" é exatamente o da loja.
  - Textos do grupo 2 e 4 passam a citar as 3 lojas e a frase da Amazon. "Bem-vinda" virou "Boas-vindas".
  - O nome sugerido do IG passa a ser "Achadinhos da Lay | Ofertas", por indício de regra da Shopee.
- **No que ajuda:** protege as comissões da Amazon e evita publicidade enganosa (CDC). Deixa o grupo pronto para abrir.
- **O que muda para cada um:**
  - **Dono:** para a Amazon, basta preencher loja, link e nome na planilha. No ML e na Shopee nada muda. O "preço de" é
    só o da página.
  - **Redator e crítico:** vale a lista de frases sem desconto.
  - **Sessão Landing:** incluir o Mercado Livre no rodapé.

## 2026-11-29 — Revisão obrigatória, responsável no STATUS e organograma (vídeo da Amanda Moita)

- **O que é:**
  - **Regra 26:** nada vira ✅ sem revisão. Vale a nota 8 ou mais do `promo-critico`, as travas OK com o crítico
    olhando o resultado, ou a aprovação direta do dono. A nota fica no STATUS como `— revisão: …`.
  - **Regra 27:** toda pendência tem `resp.:` e cada frente tem **Próximo passo**.
  - **Regra 28:** organograma em `docs/organograma.md`.
  - Nova trava `ferramentas/conferir_status.py`, que entrou no `conferir_tudo.py`.
- **No que ajuda:** a qualidade é conferida sempre e não só quando alguém lembra, todo mundo sabe quem faz o quê e
  qual é o próximo passo, e o cliente vê a equipe por trás do robô.
- **O que muda para cada um:**
  - **Dono:** o STATUS mostra o que está com você (`resp.: dono`).
  - **Sessões Instagram e Landing:** ao marcar ✅ na sua frente, ponha `— revisão: …`; ao criar pendência, ponha `— resp.: …`.
  - **Agentes:** o crítico vira revisor de todas as entregas; o coordenador só fecha com revisão.

## 2026-11-29 — Propostas P1 a P6 aprovadas e feitas

- **O que é:**
  - **P1:** atalho `./robo.sh` na VPS (atualizar, status, logs, fila, postar, teste, relatorio, grupos, conectar,
    trocar-numero, chaves-shopee).
  - **P2 e P4:** relatório diário às 8h no WhatsApp do dono, com posts de ontem, fila de hoje, preços sem conferir,
    erros e o lembrete da Shopee em dias alternados.
  - **P3:** `docs/guia-da-marca.md`, que vira passo 0 dos agentes de texto, arte e página.
  - **P5:** gerar 1 versão de voz com o roteiro já aprovado.
  - **P6:** cada sessão atualiza a própria seção do STATUS na entrega.
- **No que ajuda:** menos comandos e erros na VPS, sem precisar abrir o terminal para saber se está tudo bem, menos
  retrabalho de marca, metade do custo de voz e um status confiável.
- **O que muda para cada um:**
  - **Dono:** na VPS use `cd /opt/tutoriais/robo-promocoes && ./robo.sh <comando>`. Coloque `DONO_NUMERO` no `.env` para
    receber o relatório.
  - **Sessões IG e Landing:** leiam o guia da marca no passo 0 e atualizem a própria seção do STATUS.
  - **Agentes promo-\*:** o passo 0 é o guia da marca.

## 2026-11-29 — Frase obrigatória de Associado da Amazon

- **O que é:** onde houver aviso de afiliado e a Amazon for citada, entra a frase "Como Associado da Amazon, ganho com
  compras qualificadas". Aplicada na descrição do grupo (v2), no "Sobre" do Facebook e no rodapé da landing (sessão Landing).
  A trava `conferir_textos.py` agora barra uma descrição do grupo que cite a Amazon sem a frase.
- **No que ajuda:** cumpre a regra do programa de Associados, que pode recusar comissões sem ela.
- **O que muda para cada um:** o dono, ao editar a descrição do grupo, mantém a frase; os redatores e copywriters a incluem
  em qualquer texto institucional novo que cite a Amazon.

## 2026-11-29 — Gestor de processos, registro de regras e travas

- **O que é:** novo agente `gestor-de-processos`, que registra as regras do dono, audita as etapas, mede tempo, custo e
  retrabalho e propõe melhorias. Criados o registro `robo-promocoes/docs/processos.md` (21 regras vigentes, auditoria,
  indicadores e propostas), este mural e três travas em `robo-promocoes/ferramentas/`: `conferir_mural.py` (mudança
  de processo sem entrada no mural falha), `conferir_textos.py` (bloqueia "amigas", urgência falsa e texto de grupo sem
  aviso de afiliado) e `conferir_tudo.py` (roda tudo e testa os formatos).
- **No que ajuda:** as regras deixam de depender de memória; quem pula uma regra é barrado pela trava; o projeto passa
  a ter números para decidir o que melhorar; e a receita fica pronta para replicar em clientes.
- **O que muda para cada um:**
  - **Dono:** quando disser "nova regra" ou "a partir de agora", o gestor registra e aplica. Toda segunda de manhã recebe
    a revisão semanal com as propostas para aprovar.
  - **Claude (sessão principal e sessões IG e Landing):** antes de commitar mudança de processo, rodar
    `python3 robo-promocoes/ferramentas/conferir_tudo.py --staged`. Ler este mural no começo da sessão.
  - **Agentes promo-\*:** suas regras agora estão no registro. Os textos que eles escrevem passam pela trava de textos.
