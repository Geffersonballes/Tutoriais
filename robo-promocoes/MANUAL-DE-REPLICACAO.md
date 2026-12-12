# Manual de replicação: robô de promoções para um novo cliente

Objetivo: tudo o que aprendemos montando o **cliente #1 (o próprio dono)** fica
registrado aqui, para que montar a próxima conta seja só seguir a receita.
Este robô vai virar um **produto vendido** (automação de grupos de achadinhos).

> Regra para o Claude: a cada passo concluído, ou a cada descoberta (tela diferente,
> erro, ajuste), atualize este arquivo e o "Diário do cliente #1" no fim dele.

---

## 1. Checklist do cliente (antes de começar)

| # | Item | Quem faz | Observações |
|---|---|---|---|
| 1 | Conta de **afiliado Shopee** aprovada | cliente | Pelo app Shopee > "Afiliados". Já aprovado se aparece "Sua Performance". |
| 2 | **Informações de pagamento** completas no painel de afiliado | cliente | Sem isso o botão "Aplicar" da Open API fica cinza (ver §2). |
| 3 | **Acesso à Open API** (App ID + Senha/Secret) | cliente pede, Shopee aprova | Cliente #1: **6 dias**. Começar por aqui. |
| 4 | **VPS** | cliente contrata (ou nós, no plano gerenciado) | Specs no §3. |
| 5 | **Chip só para o robô**, com WhatsApp | cliente | Nunca o número pessoal ou da empresa (risco de banimento). |
| 6 | **Nome do grupo e logo** (foto do grupo e do Instagram) | cliente | Cliente #1: "Achadinhos da Lay". |
| 7 | **Grupo(s)** com o robô como admin e "só admins enviam" | cliente | Começar com um grupo de teste. |

Mensagem pronta para mandar ao cliente pelo WhatsApp: ver §6.

## 2. Shopee: como chegar na Open API (telas reais, nov/2026)

- O **app** da Shopee (área de afiliados) **não tem** a opção de API. Só o **site**.
- Caminho: navegador → `affiliate.shopee.com.br` → login → menu **Open API**
  (página "Página Inicial / Open API", seção **"Meu API"**).
  No celular, se não aparecer, ativar "Versão para computador".
- Tela de quem ainda não tem acesso:
  - `AppID: --` / `Senha: --` e botão **"Aplicar"** cinza.
  - Texto: "No momento você não possui acesso à Plataforma de Open API dos
    Afiliados Shopee. Por favor, entre em contato com a gente para pedir acesso".
  - Faixa vermelha no topo: "Por favor, complete suas **Informações de P**[agamento]".
- **Confirmado no cliente #1:** depois de completar as Informações de Pagamento, o botão
  "Aplicar" fica clicável. Clicar, preencher e enviar o pedido. Depois é aguardar a aprovação.
  (Se não liberar, pedir pelo link "entre em contato com a gente".)
- Texto de justificativa sugerido:
  > Olá! Sou afiliado Shopee e gostaria de solicitar acesso à Open API de Afiliados.
  > Pretendo usar a API para buscar ofertas e gerar links de afiliado automaticamente,
  > que serão divulgados nos meus grupos de promoções no WhatsApp, divulgados pelo
  > Instagram. Obrigado!
- Na tela, o **Secret** se chama **"Senha"**. No `.env`: `SHOPEE_APP_ID` e `SHOPEE_SECRET`.
- Credenciais **nunca** pelo chat nem por WhatsApp: o Claude pede por formulário seguro
  (`request_credential`) ou o próprio cliente cola no `.env` da VPS.

### Detalhes técnicos da API (para o código)
- Endpoint Brasil: `https://open-api.affiliate.shopee.com.br/graphql`
- Header: `Authorization: SHA256 Credential=<AppId>, Timestamp=<ts>, Signature=<sig>`
  com `sig = sha256(AppId + Timestamp + corpoJSON + Secret)` em hex, ts em segundos.
  O corpo assinado tem de ser **exatamente** o texto enviado.
- Busca: `productOfferV2(keyword, sortType, page, limit)`. Link: mutation
  `generateShortLink(input: {originUrl, subIds})`.
- A confirmar na 1ª chamada real: nomes dos campos e se `priceDiscountRate` vem em % ou em fração.

## 3. VPS

- **Não precisa de placa de vídeo.** Roda: Evolution API + Postgres + robô (Python).
- Mínimo: 1 vCPU, 2 GB RAM, 20 GB. **Recomendado: 1–2 vCPU, 4 GB RAM, 40 GB+ NVMe.**
- Hostinger: **KVM 1** basta para um cliente. **KVM 2** para o plano gerenciado (vários clientes na mesma VPS).
- Preços vistos em 25/11/2026 (site em dólar, promoção de 24 meses): KVM 1 US$ 6,49/mês (1 vCPU, 4 GB,
  50 GB), renova a US$ 11,99; KVM 2 US$ 8,79/mês (2 vCPU, 8 GB, 100 GB), renova a US$ 14,99;
  KVM 4 US$ 12,99; KVM 8 US$ 25,99. Garantia de 30 dias. Dica: comprar pelo site em reais
  (hostinger.com.br) para evitar IOF e variação do dólar no cartão.
- Sistema: **Ubuntu 24.04** sem painel (ou o modelo "Ubuntu + Docker"). Região: Brasil, se tiver.
- Hospedagem de site comum **não serve** (o robô precisa rodar 24h).

### Depois de contratar
- Tela final da Hostinger: "Bom trabalho, você está pronto 🎉" com **Painel VPS** e o comando `ssh root@<IP>`.
- O Claude confere a VPS pelo **conector Hostinger** (plano, sistema, estado, IP), sem pedir senha.
- Para cliente leigo, usar o **Terminal do navegador** do painel da VPS na Hostinger (não precisa instalar SSH).
- Instalar o Docker: `curl -fsSL https://get.docker.com | sh` e conferir com `docker --version`
  (cliente #1: Docker 29.1.1, instalou sem erro pelo Terminal do navegador).
- Baixar o robô na VPS (o repositório é público, não precisa de senha):
  `cd /opt && git clone --depth 1 -b <branch> https://github.com/Geffersonballes/Tutoriais.git tutoriais`
  e trabalhar em `/opt/tutoriais/robo-promocoes` (o `.env` e `dados/` não vão para o Git, então `git pull` atualiza sem apagar nada).
- `ls` não mostra o `.env.example` (arquivos que começam com ponto ficam ocultos). Isso é normal.
- Criar o `.env` e gerar senhas aleatórias **na própria VPS** (ninguém precisa digitar nem ver a senha):
  `cp .env.example .env && sed -i "s|^EVOLUTION_API_KEY=.*|EVOLUTION_API_KEY=$(openssl rand -hex 24)|; s|^POSTGRES_PASSWORD=.*|POSTGRES_PASSWORD=$(openssl rand -hex 24)|" .env`
  e depois `docker compose up -d postgres evolution` e `docker compose ps`.
- Conectar o chip **sem túnel SSH**: `git pull && bash conectar-whatsapp.sh` mostra o QR Code no próprio
  Terminal do navegador (se o QR sair deformado: `bash conectar-whatsapp.sh 55DDNUMERO` dá um código de 8 letras).
- Visto no cliente #1 (v2.3.7): o **QR Code funciona** (aparece também em `docker compose logs -f --tail 0 evolution`),
  mas o código de 8 letras veio `null` quando a instância tinha sido criada sem número. O script agora recria a
  instância com o número nesse modo. **Preferir o QR Code.** Não mandar print de QR para ninguém.
- Definir o grupo: `sed -i 's|^GRUPOS=.*|GRUPOS=<id>@g.us|' .env` e conferir com `grep ^GRUPOS= .env`.
  O robô **só** posta nos IDs de `GRUPOS`; os outros grupos do número são ignorados.
- Testar o envio antes da Shopee aprovar: `docker compose run --rm robo python -m robo enviar-teste`
  (manda 1 mensagem marcada como TESTE, com produto de exemplo).
- **Trocar o número do robô** (ex.: sair do número pessoal para o chip exclusivo): primeiro coloque o número novo
  no grupo como admin, depois `git pull && bash conectar-whatsapp.sh --trocar` e leia o QR com o celular do **número novo**.
  O ID do grupo não muda, então `GRUPOS` continua igual.
- Erro `no configuration file provided: not found` = terminal fora da pasta do robô (acontece a cada login novo).
  Sempre começar com `cd /opt/tutoriais/robo-promocoes`. Nos comandos passados ao cliente, incluir o `cd` no começo.
- **Terminal do navegador da Hostinger:** tem um botão **"Agent"** (assistente de IA da Hostinger). Comandos colados
  nele **não** rodam no terminal (ele recusou gravar o `.env`). Sempre colar na tela preta. O terminal também reconecta
  sozinho às vezes, e um comando que espera digitação (`read -p`) pode se perder; preferir comandos que não perguntam nada.
- Evolution API: imagem `evoapicloud/evolution-api:v2.3.7` (conferida no Docker Hub em 25/11/2026).
- ⚠️ Produto: o repositório hoje é **público**. Antes de vender, mover o código do robô para um repositório **privado**
  e usar uma deploy key só de leitura na VPS de cada cliente.

## 3.1 Formatos de mensagem (decididos pela equipe de agentes em 25/11/2026)

| Formato | Quando | Peso |
|---|---|---|
| `padrao` | frase + produto + de/por (-%) + ⭐ nota · vendidos + link | ~60% |
| `economia` | "ECONOMIZE R$ X": só se a economia for de R$ 20 ou mais **e** o desconto de 30% ou mais | ~15% |
| `atepreco` | "ACHADINHO ATÉ R$ 10/20/30": só se couber na faixa | ~15% |
| `pergunta` | pergunta que puxa reação + de/por | ~10% |
| `relampago` | só se a API disser que a oferta termina hoje | automático |
| `top_do_dia` | Top 5 do dia às `HORA_TOP` (20h), só texto | 1 por dia |

- Cada post leva subIds `canal / formato / pAAMMDDHHMM` no link → o analista mede o que vende.
- Ver todos: `python -m robo formatos`; enviar ao grupo de teste: `python -m robo enviar-teste --formato todos`.
- **Cupom:** `CUPOM_TEXTO` + `CUPOM_VALIDADE` no `.env` mostram "🎟️ Cupom: *…*" até a data. Só cupom real.
  A Open API (até onde se sabe) não traz cupons; conferir os campos na primeira chamada real. Depois: cupom por produto na fila manual.
- Frases em `robo/frases.py`: escritas pelo `promo-redator` e revisadas pelo `promo-critico` (nota 6 → corrigidas).
  Regras: genéricas, **sem "amigas"** (decisão do dono em 25/11: público aberto a todos), sem insinuar que a dona testou o produto, sem urgência falsa. O crítico chegou a sugerir
  "não dura" e "some rápido", e essas frases foram **rejeitadas** por serem urgência falsa.

## 3.2 Referência de mercado: "Promos da Beco" (grupo com mais de 500 mil seguidores), visto em 25/11/2026
- **Descrição:** boas-vindas, "se for promoção de verdade, a gente posta", links para **grupos por nicho**
  (Shopee, mamãe e bebê, automotivo, tech e games, fitness, moda e beleza), link do Instagram, **número oficial de
  atendimento**, **alerta antigolpe** ("nenhum admin chama no privado"), "só admins enviam", "não vendemos, divulgamos
  lojas parceiras" e prova social ("500 mil seguidores").
- **Ofertas:** a frase de efeito é **específica do produto** ("Protetor e cor num passo só, pra quem vive atrasada de
  manhã ☀️"), não genérica. Formato igual ao nosso padrão, mas com "⚠️ Promoção sujeita a alteração a qualquer momento".
- **Posts humanos** entre as ofertas (de outro admin): "Boa noite, gente 🌙 faltam 2 dias pra Black Friday, salva no
  carrinho e deixa o Pix pronto…" → conversa e calendário de datas.
- **Lições para o produto:** (1) frase por produto, gerada por IA a partir do nome; (2) posts de conversa
  programados (bom dia, boa noite, contagem para datas); (3) grupos por nicho quando crescer; (4) número oficial e
  alerta antigolpe na descrição; (5) manter a transparência sobre afiliado (a referência só diz "lojas parceiras").

## 3.3 Instagram do grupo (automação de postagens)

Função do Instagram: **vitrine e funil** → bio aponta para a **landing page** (sessão própria, `landing/PLANO-LANDING.md`), que leva ao grupo.
Plano (cliente #1 decidiu: Instagram **novo** "Achadinhos da Lay", com postagem automática):
1. Criar a conta com **e-mail** (não com o número do robô), @ curto e parecido com o nome do grupo.
2. Passar para **conta profissional** (Criador de conteúdo ou Empresa): exigida pela API e pelo Metricool.
3. Criar a **Página do Facebook** "Achadinhos da Lay" e vincular ao Instagram (exigido pela API da Meta).
4. Bio: o que é + "👇 Entre no grupo de ofertas" + link da **landing page** (não o convite direto do grupo).
   Medir com UTM por origem: bio `utm_source=instagram&utm_medium=bio`, story `utm_medium=story`, anúncio
   `utm_medium=paid_social` (tabela em `instagram/PLANO-IG.md`).
5. **Aquecer** 1 a 2 semanas com posts manuais (roteiro de 14 dias em `instagram/AQUECIMENTO.md`) antes de automatizar muito (contas novas que já começam
   automatizadas costumam sofrer restrição).
6. Automação: via **Metricool** (⚠️ conferir o limite de marcas do plano; cada marca aceita **um** Instagram) (o dono já usa no TikTok; conector disponível) ou pela Graph API da Meta.
   Ideias de post automático: carrossel "Top 5 achadinhos do dia" (imagem gerada), reels com produto e stories.
   ⚠️ Pela API não dá para colocar **figurinha de link** no story, então o link (da landing) fica na bio.

## 3.4 Amazon (Associados) — pesquisa de 27/11/2026

- A **PA-API 5** está sendo descontinuada (a documentação da Amazon fala em 15/05/2026). O caminho novo é a **Creators API**.
- A Creators API só fica disponível para associados **aceitos** (análise depois das primeiras vendas qualificadas).
  Os blogs brasileiros falam em 3 vendas em 180 dias; a página do Japão pede 10 vendas em 30 dias para a API. **Confirmar no
  portal associados.amazon.com.br → Ferramentas → Creators API.** O acesso precisa ser **solicitado**, não vem sozinho.
- Painel do cliente #1: "Sua conta será analisada em breve" → a análise acontece depois das primeiras vendas. Cadastrar em
  *Editar sites e apps* todos os canais onde os links serão postados (Instagram, grupo de WhatsApp, landing).
- Plano: (1) conta de Associados (usar o Instagram e a landing como "site"); (2) até liberar a API, **fila manual**:
  o dono cola links da SiteStripe (com a tag `-20`) numa planilha e o robô posta; (3) com a API, busca automática igual à Shopee.
- **Planilha da fila** (criada pelo Claude no Google Drive do dono pelo conector, em 27/11): abas "Fila" (colunas acima,
  com validação: loja em lista, data válida, ativo sim/não, preços `#,##0.00`, locale pt_BR, fuso de Cuiabá, linha 2 de
  exemplo com ativo=não) e "Como usar". Para o robô ler: Arquivo → Compartilhar → Publicar na Web → aba Fila → CSV →
  copiar o link para `FILA_CSV_URL` no `.env` da VPS. Não colocar o link da planilha no repositório (ele é público).
- ⚠️ Conformidade: as regras da Amazon restringem mostrar preço que não venha da API (preço desatualizado). A fila
  manual deve postar o preço no mesmo dia em que foi conferido, com "sujeito a alteração". Passar pelo `promo-conformidade`.

## 3.5 Mercado Livre (Programa de Afiliados e Criadores), pesquisa de 28/11/2026

- Cadastro: mercadolivre.com.br/l/afiliados-home (formulário com dados e redes sociais → e-mail de confirmação → ativar a
  conta). Requisito citado pelos blogs: conta ativa no ML e **não ser vendedor** na plataforma.
- Link: copiar a URL do produto → **gerador de links do painel de afiliados** → link curto. O link comum do produto
  **não** gera comissão, e o link de afiliado não pode ser alterado. É proibido anunciar o link em buscadores.
- Comissão de até ~16%, conforme a categoria (fonte: blogs; conferir a tabela no painel).
- **Não achei uma API pública para gerar links de afiliado.** Plano: usar a **fila manual** (planilha, `loja = mercadolivre`),
  igual à Amazon, com a mesma regra de preço conferido no dia. Foto: botão direito na imagem do anúncio (domínio mlstatic.com).

## 4. Conectores do Claude

- **Nenhum conector é necessário** para o robô funcionar: ele roda sozinho na VPS e
  fala direto com a Shopee (Open API) e com o WhatsApp (Evolution API).
- Não existe conector da Shopee. Úteis depois: **Hostinger** (gerenciar a VPS) e
  **Google Sheets** (fila manual de produtos e histórico).

## 5. Instalação (resumo; detalhes no README)

1. Docker na VPS → copiar a pasta `robo-promocoes/` → `cp .env.example .env` e preencher.
2. `docker compose up -d postgres evolution` → túnel SSH → `/manager` → criar a instância → ler o QR Code com o chip do robô.
3. `python -m robo grupos` → colocar os IDs em `GRUPOS`.
4. `python -m robo teste` → cliente aprova o formato.
5. `docker compose up -d robo` → teste num grupo só com o cliente → liberar nos grupos públicos.

## 6. Mensagem de pendências para o cliente (copiar e colar no WhatsApp)

```
*📋 PENDÊNCIAS – ROBÔ DE PROMOÇÕES (SHOPEE)*

*1️⃣ Acesso à API da Shopee* _(fazer primeiro, pode levar dias)_
☐ Entrar em affiliate.shopee.com.br (pelo navegador, não pelo app)
☐ Completar as *Informações de Pagamento* (faixa vermelha no topo)
☐ Abrir *Open API* e clicar em *Aplicar* (ou "entre em contato com a gente")
☐ Quando liberar, aparecerão o *AppID* e a *Senha*
⚠️ _Não mandar o AppID nem a Senha por mensagem para ninguém_

*2️⃣ Servidor (VPS)*
☐ Contratar uma VPS (ex.: Hostinger KVM 1, Ubuntu 24.04)
☐ Guardar o IP e a senha root em lugar seguro

*3️⃣ Chip do robô*
☐ Chip novo, só para o robô, com WhatsApp num celular reserva
☐ Usar o número normalmente por alguns dias antes de começar
⚠️ _Não usar o número pessoal nem o da empresa (risco de banimento)_

*4️⃣ Grupo de teste*
☐ Criar um grupo só com você e o número do robô
☐ Tornar o robô *admin* e marcar *só admins enviam mensagens*

*5️⃣ Com tudo pronto*
☐ Avisar para instalarmos, lermos o QR Code e fazermos o teste
```

## 7. Agentes de apoio (`.claude/agents/promo-*.md`)

| Agente | Para quê |
|---|---|
| `promo-coordenador` | Diz em que passo estamos e chama os outros |
| `promo-desenvolvedor` | Código do robô |
| `promo-instalador-vps` | VPS, Docker, Evolution API, QR Code, logs |
| `promo-curador-de-ofertas` | Filtros, nichos, palavras-chave, ritmo |
| `promo-redator` | Frases de efeito, boas-vindas, regras do grupo |
| `promo-divulgacao-instagram` | Stories, reels, anúncios para encher os grupos |
| `promo-conformidade` | Riscos (afiliados, WhatsApp, CDC, LGPD, Meta); tem veto |
| `promo-onboarding-cliente` | Coloca cada cliente novo no ar (`clientes/<apelido>/status.md`) |
| `promo-documentador` | Mantém este manual e o diário atualizados |
| `promo-minerador-de-produtos` | Garimpa produtos (placar desconto × vendas × nota × comissão) e monta a fila do dia |
| `promo-cacador-de-tendencias` | O que está em alta (TikTok, Trends, campanhas da Shopee, datas) |
| `promo-analista-de-metricas` | Cliques, pedidos e comissão por post, nicho e horário; relatório semanal |
| `promo-analista-de-postagens` | Reações e saídas por post; testes A/B |
| `promo-copywriter` | Copy de conversão (anúncios, chamadas, venda do produto) |
| `promo-roteirista` | Roteiros de vídeo magnéticos (gancho em 2 s, loop aberto, prova visual, CTA único; 3 ganchos para teste) |
| `promo-critico` | Lê como membro ou cliente cético; nota de 0 a 10, PODE IR ou REFAZER |
| `promo-gerente-de-produto` | Planos, preço, roteiro e metas do produto (`PRODUTO.md`) |
| `promo-gerente-de-operacoes` | Checagem diária 🟢🟡🔴 dos robôs de todos os clientes |
| `promo-minerador-de-palavras` | Palavras-chave que mais vendem (`./robo.sh minerar` + tendências) para o `SHOPEE_PALAVRAS` |

**Coleta de dados que ainda precisa ser programada** (para os analistas):
1. `subId` por post no link curto (medir cliques e pedidos de cada post).
2. Comando `relatorio` que puxa o `conversionReport` da Shopee.
3. Webhook da Evolution API → tabela `eventos` (reações, entradas e saídas de membros).
4. Comando `saude` para a checagem diária do gerente de operações.

## 8. Ideias para o produto (decidir depois)

- **Modelo de entrega:**
  (a) VPS do cliente, nós instalamos (cobrança de setup + mensalidade de suporte); ou
  (b) **plano gerenciado**: uma VPS nossa com vários clientes. A Evolution API aceita várias
  instâncias (um número por cliente) e cada cliente roda um container `robo` com o próprio `.env`.
  Uma KVM 2 deve aguentar vários clientes.
- **O que muda por cliente:** `.env` (chaves Shopee, instância, grupos, filtros, horários,
  palavras-chave, frases). O código é o mesmo.
- **A fazer para escalar:** script `novo-cliente.sh` que gera a pasta e o `.env` do cliente;
  painel ou planilha por cliente; comandos do dia a dia via skill do Claude.
- **Termos de uso para o cliente:** a Evolution API não é a API oficial do WhatsApp (risco de
  banimento, por conta do cliente); o cliente usa a **própria** conta de afiliado; preços
  sujeitos a alteração; LGPD dos membros dos grupos.
- **Robô de passagens e milhas (2º produto, ideia do dono em 08/12/2026; lembrete agendado para 22/12/2026):**
  segunda marca e segundo grupo, de "passagem barata" e "milhas em promoção", nichos que crescem e engajam muito.
  Reaproveita busca, filtros, regras e postagem. Falta: (1) fonte de ofertas de viagem (setor Viagem da Awin e
  outras redes); (2) regras próprias: preço muda em minutos (conferir na hora de postar) e cartão de crédito é
  produto financeiro (cuidado legal maior, passa pela `promo-conformidade`). **Quando:** depois que o Achadinhos
  rodar sozinho (Awin no automático e Amazon com a Creators API). Vira mais um modelo para vender a clientes.
- **Milhas no grupo da Lay (desde já):** (a) os "shoppings" da Livelo, Esfera e Smiles podem levar a comissão,
  porque vale o último clique; por isso não marcamos "Fidelidade" na Awin; (b) quando uma loja divulgada der pontos
  em dobro, dá para citar no post como motivo extra, como tempero e não como foco.

---

## Diário do cliente #1 (dono)

| Data | O que aconteceu |
|---|---|
| 23/11/2026 | Decidido começar **só pela Shopee**. Rascunho do robô pronto, com modo teste usando produtos de exemplo. |
| 24/11/2026 | Afiliado Shopee já aprovado (app mostra "Sua Performance"). Open API achada no site: sem acesso, botão "Aplicar" cinza, aviso para completar as Informações de Pagamento. |
| 24/11/2026 | Definida a VPS: Hostinger KVM 1, Ubuntu 24.04, sem placa de vídeo. Confirmado que nenhum conector do Claude é necessário. |
| 25/11/2026 | Informações de Pagamento completadas → botão "Aplicar" liberou → **pedido de acesso à Open API enviado**. Aguardando a Shopee. |
| 25/11/2026 | **VPS contratada:** Hostinger KVM 2 (2 vCPU, 8 GB, 100 GB), Ubuntu 24.04 LTS, estado "running". Conferida pelo conector Hostinger (`vps_virtual-machines_list`), sem precisar de senha. Firewall da Hostinger ainda não configurado. |
| 25/11/2026 | Docker 29.1.1 instalado na VPS. |
| 25/11/2026 | Robô baixado na VPS em `/opt/tutoriais/robo-promocoes` (git clone sem erro). |
| 25/11/2026 | **Marca:** grupo "Achadinhos da Lay"; logo já pronta. **Chip do robô pronto** com WhatsApp. |
| 25/11/2026 | `postgres` e `evolution` subiram (Up) na primeira tentativa. Criado `conectar-whatsapp.sh`. |
| 25/11/2026 | ✅ **Chip do robô conectado** à Evolution API pelo QR Code (o código de 8 letras veio vazio; ver §3). |
| 25/11/2026 | Lista de grupos OK. Grupo **Achadinhos da Lay** = `120363432803335927@g.us`. ⚠️ O número do robô **não é um chip novo**: está em vários outros grupos (família, escola, outros grupos de ofertas). Recomendado para os próximos clientes: chip exclusivo. |
| 25/11/2026 | ✅ `enviar-teste` rodou sem erro ("Teste enviado para ...@g.us"). O horário do log sai no fuso de Cuiabá (`FUSO`). |
| 25/11/2026 | ✅ Mensagem de teste chegou no grupo: imagem + ~tachado~ + *negrito* corretos. Observação: o remetente aparece como **"Laynner Balles"**, então o robô está no número pessoal (reforça: chip exclusivo). |
| 25/11/2026 | Dono deu autonomia para os agentes escolherem os formatos. Redator escreveu 30 frases e 15 perguntas, o crítico revisou e os ajustes foram aplicados. Pedido do dono: mostrar o cupom quando houver. |
| 25/11/2026 | ✅ **Formato aprovado pelo dono**: os 6 formatos chegaram perfeitos no celular (Passo 4 concluído). Falta só a Open API da Shopee para as ofertas reais. |
| 25/11/2026 | Textos do grupo (`textos-do-grupo.md`) ficaram como **rascunho**: o dono vai alterar antes de aprovar. Nada publicado. |
| 25/11/2026 | Referência analisada: "Promos da Beco" (§3.2). Decidido: **Instagram novo** do Achadinhos da Lay, com postagem automática (§3.3). |
| 25/11/2026 | Funil definido: Instagram → **landing page** → grupo. Criadas as sessões aninhadas do **Instagram** e da **Landing**. |
| 25/11/2026 | **Criativo de teste em vídeo** (`instagram/criativos/2026-11-25_teste-voz-laynner.mp4`): voz clonada "Laynner" no ElevenLabs (modelo eleven_v4, tag `[animada]`, cerca de 228 créditos ≈ US$ 0,04 por versão, 2 versões) + vídeo 1080x1920 de 12 s montado com ffmpeg (texto sincronizado com as pausas da fala via `silencedetect`). Receita automatizável: oferta → roteiro curto → voz → vídeo → Metricool. |
| 25/11/2026 | Capa do Facebook (1640x624, HTML → PNG com Playwright) e bios de Instagram, Facebook e TikTok em `instagram/marca/` (rascunho; cores provisórias até a identidade visual). |
| 25/11/2026 | Capa do Facebook v2 com a logo oficial (`landing/logo.webp`, preto + dourado). Identidade visual única: as cores estão em `landing/config.js` e valem para todas as peças. |
| 25/11/2026 | Dono informou: **Instagram e Facebook criados** (falta confirmar o @, a conta profissional e o vínculo com a Página). |
| 25/11/2026 | Metricool conferido pelo conector (`getBrandSettings`): marca id 8357037 (label "laycmballes") com Instagram `achadinhosdalay40`, Página do Facebook, TikTok, YouTube e conta de anúncios. ⚠️ O @ difere do registrado (@achadinhosdalay): a confirmar. Há uma marca extra sem nome (id 8368938, só YouTube). Lição: conferir no conector logo depois de conectar. |
| 25/11/2026 | Dono confirmou: a marca do Metricool é a **laycmballes** (id 8357037), com Instagram @achadinhosdalay40. O nome da marca fica como está. |
| 25/11/2026 | Criativo em vídeo v2 com as cores da marca (`instagram/criativos/…-v2-marca.mp4`): fundo preto com brilho dourado (PIL), logo pulsando no topo, cartão escuro com borda dourada, fonte Poppins (baixada do google/fonts), mesma narração da v1 (sem custo novo de voz). |
| 25/11/2026 | Regra da marca: **não usar "amigas"** (público aberto a todos). Removido de `robo/frases.py` (8 frases), de `textos-do-grupo.md` (2 trechos) e da narração. Criativo v3 com narração nova (cerca de 219 créditos por versão). |
| 26/11/2026 | ✅ **Chip exclusivo do robô** conseguido. Criado `STATUS.md` (sequência revisada) e a opção `--trocar` no `conectar-whatsapp.sh`. |
| 27/11/2026 | ✅ Robô trocado para o **chip exclusivo** (`conectar-whatsapp.sh --trocar`): número novo admin do grupo, com foto da logo e nome "Achadinhos da Lay". Número pessoal desconectado. |
| 27/11/2026 | ⚠️ Armadilha: havia **dois grupos "Achadinhos da Lay"**. O número novo estava só no novo (`120363414222856167@g.us`), e o `.env` apontava para o antigo: o teste "saiu", mas não chegou. Dono escolheu o **grupo novo**. O robô agora confere se participa dos `GRUPOS` antes de enviar (`conferir_grupos`). |
| 27/11/2026 | ✅ Teste chegou no **grupo novo** enviado pelo **chip exclusivo**. Robô 100% pronto, faltando só a Open API da Shopee. |
| 27/11/2026 | Dono quer incluir a **Amazon**. Pesquisa feita (§3.4): API só depois de vendas qualificadas; começar pela fila manual. |
| 27/11/2026 | Amazon Associados do cliente #1: tag `laynnerballes-20`, aviso "Sua conta será analisada em breve", 0 vendas, sem API. Criada a **fila manual** (`robo/fila.py`: planilha publicada como CSV → robô posta, só com preço conferido HOJE; comando `python -m robo fila`). A fila tem prioridade sobre a Shopee e funciona mesmo sem as chaves da Shopee. |
| 28/11/2026 | ✅ Fila manual funcionando na VPS: 1º produto Amazon (Box Shakespeare, link `link.amazon/…`) montado no formato padrão. Armadilha: `conferido_em` vazio → ignorado (o comando `fila` agora mostra o motivo). Criado `postar-agora`. |
| 28/11/2026 | ✅ **Primeira oferta REAL postada** (Amazon, pela fila): a foto da Amazon (m.media-amazon.com) baixou certinho, o link `link.amazon` funcionou e o formato ficou perfeito no celular. Remetente: o chip exclusivo, com a logo. |
| 28/11/2026 | ✅ **Robô ligado no automático** (`docker compose up -d robo`), por enquanto só com a fila da Amazon e só no grupo de teste. |
| 28/11/2026 | Dono quer incluir o **Mercado Livre**. Pesquisa (§3.5): sem API pública de links de afiliado; entra pela fila manual. |
| 29/11/2026 | Criado o **gestor de processos** (agente + `docs/processos.md` + mural + travas). Primeira auditoria: 6 achados, indicadores e 5 propostas (P1–P3 prioritárias). |
| 29/11/2026 | Dono aprovou as propostas P1–P6 do gestor: `robo.sh`, relatório diário no WhatsApp do dono (`DONO_NUMERO`), guia da marca, 1 versão de voz e STATUS por sessão. |
| 28/11/2026 | ✅ **Relatório diário chegou no WhatsApp do dono** (P2): posts de ontem, fila, preço não conferido e lembrete da Shopee. `./robo.sh status` também conferido. Armadilhas: comando colado no "Agent" da Hostinger e terminal reconectando (§5). |
| 29/11/2026 | Dono aprovou as 3 melhorias do vídeo da Amanda Moita: revisão obrigatória (regra 26), responsável e próximo passo no STATUS (regra 27, trava `conferir_status.py`) e organograma (`docs/organograma.md`). |
| 29/11/2026 | Dono já tem conta de afiliado no **Mercado Livre**. Enviou o link `wa.me/message/…` do chip do robô (link de mensagem do WhatsApp Business; não é convite do grupo), candidato a número oficial de atendimento. |
| 29/11/2026 | **Atendimento oficial = chip do robô** (decisão do dono), pelo link de mensagem do WhatsApp Business. Alguém precisa olhar o celular do chip todo dia, porque o robô não responde. Para cada cliente: decidir isso no onboarding. |
| 29/11/2026 | Link de convite do grupo recebido. Limpar os parâmetros de rastreio (`?s=sh&p=a&iam=2`) antes de usar. Ele entrou na descrição v2. O aviso de "grupo cheio" fica com [LINK DO PRÓXIMO GRUPO]. A revisão de conformidade foi pedida antes de pôr o link no botão da landing (regra 5). |
| 29/11/2026 | **Parecer da conformidade antes de abrir o grupo: aprovado com condições.** Principal lição: na Amazon, sem API, não mostrar preço nem imagem copiada (Requisitos 2(b), 2(h), 6). Isso virou o modo seguro padrão. Também: sem desconto real, sem frase de desconto; "preço de" só o da página; textos citando as 3 lojas. |
| 29/11/2026 | Dono reforçou: na prática, **Amazon e Mercado Livre não têm API de afiliado** disponível para nós (Amazon só depois de vendas; ML não tem pública). Portanto a fila manual é o caminho fixo dessas duas lojas, e a Amazon fica no modo seguro por tempo indeterminado. A busca automática fica só na Shopee. |
| 29/11/2026 | 🚀 **Grupo aberto ao público**: o botão da landing foi liberado (`grupoLiberado: true` em `landing/config.js`). Para valer na VPS: `cd /opt/tutoriais && git pull`. |
| 29/11/2026 | ✅ `git pull` na VPS: a landing no ar já serve `grupoLiberado: true` com o convite do grupo (o Claude conferiu por fora com `curl` no config.js publicado). |
| 30/11/2026 | **Marca 2 decidida:** funil próprio de beleza coreana (anúncios → landing → grupo), só com produtos da Shopee de lojas oficiais da lista branca. É o 1º teste de replicação (`clientes/kbeauty/PLANO.md`). Lição: seguidores e tamanho da loja não garantem original; o que vale é o selo Mall + a lista de distribuidores autorizados + ANVISA. |
| 01/12/2026 | 🎉 **Shopee liberou a Open API** (pedido em 25/11: **6 dias** de espera). Próximo passo: `./robo.sh chaves-shopee` → `./robo.sh teste` (1ª chamada real, para confirmar os campos). |
| 01/12/2026 | 1ª chamada real à Shopee: a autenticação passou, mas `productOfferV2` deu `error [10000]: System Error`. A consulta foi reescrita com os argumentos direto no texto (sem `variables` do GraphQL) e foi criado o `./robo.sh diagnostico`, que testa a API por partes. |
| 01/12/2026 | Diagnóstico da Shopee BR: aceitou a busca mínima, `keyword`, `page` e `generateShortLink`. Recusou com o erro 10000: `sortType: 2`, `limit: 50`, o conjunto de campos do robô, `periodEndTime` e `shopId/shopType`. Lição: a API BR responde 10000 (e não um erro de validação) para campo ou valor inválido. Solução: o robô agora **descobre sozinho** os campos, a ordenação e o limite aceitos (`shopee.descobrir()`), o que serve para qualquer país e cliente. |
| 01/12/2026 | ✅ **Shopee BR funcionando.** Campos aceitos: itemId, productName, priceMin, priceMax, priceDiscountRate, imageUrl, offerLink, sales, shopName, shopType, periodStartTime, periodEndTime. Recusados: price, productLink, ratingStar, commissionRate, commission, shopId, productCatIds. sortType 2 (mais vendidos) OK, limite 40. 1ª busca: 40 ofertas. Link curto OK. Sem `ratingStar` não há filtro de nota; `shopType` permite filtrar loja oficial (marca 2). |
| 01/12/2026 | O `teste` com 'beleza', página aleatória (1–3) e ordenação deu 10000 de novo, enquanto o diagnóstico ('garrafa térmica', página 1) funcionou. Lição: na Shopee BR, o 10000 às vezes é **passageiro** ou depende da combinação de página e ordenação. Solução: a busca tenta de novo com combinações mais simples (repete; página 1; sem ordenação com limite 20; limite 10), e a descoberta de campos repete o teste antes de recusar um campo. |
| 01/12/2026 | ✅ **1º `teste` real da Shopee OK** ('maquiagem': 50 ofertas, 36 passaram no filtro, links `s.shopee.com.br`, formatos certos). Observações: `shopType` veio vazio `[]` em todas (inclusive em "Choice Oficial"), então o filtro de loja oficial da marca 2 precisa de outro caminho; descontos de 82–91% ("de" provavelmente inflado); a descoberta de campos levou cerca de 80 s (só na partida). |
| 01/12/2026 | Dono aprovou: **desconto máximo de 80%** (regra 32) e a Shopee no automático. |
| 01/12/2026 | Dono definiu o horário de postagem do cliente #1: **06h às 23h** (`HORA_INICIO=6` no `.env` da VPS; o padrão do código continua 8h). O relatório continua às 8h. |
| 01/12/2026 | Dono mudou a faixa de desconto do cliente #1 para **20% a 80%** (`DESCONTO_MINIMO=20` no `.env` da VPS; o teto de 80% segue a regra 32). O formato "ECONOMIZE R$" continua exigindo 30% ou mais e R$ 20 de economia. |
| 01/12/2026 | Dono pediu posts **a cada 5 minutos** (`INTERVALO_MINUTOS=5`): até cerca de 200 posts por dia das 06h às 23h. Riscos avisados: banimento do chip (a conformidade recomendou volume moderado), membros saindo do grupo por excesso, e a fila manual/top 5 diluídos. Acompanhar no relatório das 8h e nas saídas do grupo. |
| 01/12/2026 | **Boas-vindas no grupo** (pedido do dono na sessão Painel). Crítico: rodada 1 nota 6 (preço sem hora, sem aviso de afiliado, repetição) e rodada 2 nota 8. Conformidade: aprovado com condições (sem "promoção" no rodapé, só Shopee até o ML declarar o canal, nunca ler nem gravar quem entrou, teste em privado). Fica desligada até a prévia ser aprovada. |
| 01/12/2026 | Robô no automático com "40 ofertas, 0 passaram no filtro" em toda busca. Causa provável: a descoberta campo a campo pegou um 10000 passageiro e descartou desconto/vendas. Correção: testar primeiro o conjunto já confirmado numa chamada só (até 3 vezes) e nunca descartar campo essencial. O log agora mostra **por que** cada oferta ficou fora. |
| 01/12/2026 | Algumas palavras deram 10000 mesmo com o plano B ('brinquedo educativo', 'toalha de banho'), e outras funcionaram ('kit escolar', 'bolsa feminina', 'smartwatch'). O robô agora troca de palavra na hora (até 3 por ciclo), e o `./robo.sh diagnostico` testa cada palavra do `.env`, mostrando quantas ofertas passam no filtro. |
| 01/12/2026 | ✅ Diagnóstico por palavra: a maioria trouxe 40 ofertas com 24–39 passando no filtro (o "0 passaram" era mesmo a descoberta de campos). O 10000 é **intermitente**: 'toalha de banho' falhou antes e agora passou; 'brinquedo educativo' e 'organizador de geladeira' falharam desta vez. 'kit escolar' e 'mixer' deram 0 no filtro (sugerido tirar). |
| 01/12/2026 | Dono: os textos não podem dizer "garimpos da Shopee", porque o grupo terá **Amazon, TikTok Shop e Mercado Livre**. Descrição do grupo, bios e guia da marca atualizados para as 4 lojas; o post 1 do Instagram ("Quem somos") ficou com a sessão Instagram. Nova frente A4 (TikTok Shop). |
| 01/12/2026 | ⚠️ **O convite do grupo foi redefinido** no WhatsApp e o botão da landing quebrou ("o link de convite foi redefinido"). Lição: **nunca redefinir o convite sem trocar o link na landing, na descrição e nas bios**. Criado `./robo.sh convite`, que mostra o link atual pela Evolution. Ideia para o produto: o robô sincronizar o convite com a landing sozinho. |
| 01/12/2026 | Convite novo do grupo (`chat.whatsapp.com/Ie5bsCpuFpV4iznHP67iVo`): trocado na landing (sessão Landing), na descrição do grupo e no STATUS. O antigo está morto. |
| 01/12/2026 | Criados o agente `promo-minerador-de-palavras` e o `./robo.sh minerar` (cerca de 120 candidatas por categoria, ranking por vendas das ofertas que passam no filtro; resultado em `dados/palavras_ranking.json`). |
| 01/12/2026 | Dono aprovou a **mineração automática diária às 05h** (regra 34): lista do dia em `dados/palavras_ativas.json`, ~30% por categoria, proibidas fora, `.env` como reserva, resumo no relatório das 8h. |
| 01/12/2026 | Categoria **ano novo** nas candidatas da mineração (roupa branca, decoração, taças, agenda/planner 2027…). Fogos, rojão e bombinha entraram nas proibidas (risco e regra de venda). Sugestão de `PALAVRAS_FIXAS` de Natal + Ano Novo até 31/12; trocar em janeiro por volta às aulas. |
| 01/12/2026 | 1ª mineração real: as campeãs foram pisca pisca, travesseiro, lençol, jogo de cama, maquiagem, árvore e enfeite de natal, protetor solar… Lição: toda busca que caía no plano B "sem ordenação, limite 20" voltava "20 ofertas, 0 passam" (air fryer, fone e bolsa apareceram como ruins, mas antes tinham passado). O plano B agora mantém a ordenação, e a mineração dá uma 2ª chance a quem falhou. A sugestão manual também respeita as proibidas (tirou 'brinquedo bebê'). |
| 05/12/2026 | **Incidente 2:** depois da correção, saiu 1 post e parou de novo (mais de 30 min). Causa provável: a mineração em paralelo disputava a cota por hora da API, e o HTTP 429 não era tratado como erro passageiro. Correção: controle de ritmo em `shopee._chamar` (posts com prioridade, ≤1 s; mineração a cada 4 s e esperando os posts) e erros HTTP viram `ErroShopee`. |
| 05/12/2026 | Dono: "ofertas muito baixas, cadê um PS5?". Lição: % de desconto favorece produto barato; ordenar por **economia em reais** e ter um filtro próprio para o caro (≥ R$ 500 com 5%). Nicho "alto valor" sempre em destaque (regra 40). |
| 05/12/2026 | Edição de vídeo no PC do dono (a pasta via Remote Control não é oferecida à nuvem): Claude Code no Windows. Receita: `winget install --id Git.Git -e` → `irm https://claude.ai/install.ps1 \| iex` → `winget install --id Gyan.FFmpeg -e` → pôr `C:\Users\<usuário>\.local\bin` no PATH do usuário (o instalador avisa, mas não põe) → `cd` na pasta e `claude`. Funcionou de primeira depois do PATH. |
| 05/12/2026 | Incidente resolvido: depois do `atualizar`, o robô voltou a postar ("Postado em" no log) com a mineração rodando em paralelo. |
| 05/12/2026 | **Incidente:** o robô ficou sem postar desde 8h40. Causa provável: a mineração de ~420 palavras rodava no mesmo fluxo dos posts e, com a Shopee lenta, cada palavra podia levar ~2 min de tentativas. Correção: mineração em thread separada, 2 tentativas por palavra, disjuntor (15 erros seguidos → pausa; 4ª vez → para) e nova tentativa só após 3 h. **Regra de ouro para o produto: nada demorado no fluxo dos posts.** |
| 04/12/2026 | Pedido do dono: almofada de leitura (+ encosto de leitura, almofada encosto cama) no nicho cama mesa e banho. |
| 04/12/2026 | Bebê com tudo o que é permitido (regra 39). Aprendizado para qualquer cliente: a **NBCAL** (Lei 11.265/2006) proíbe promover mamadeira, chupeta, bico, protetor de mamilo e fórmula infantil. A trava `PROIBIDOS_NO_PRODUTO` olha o nome do produto, não só a palavra buscada. |
| 04/12/2026 | Dono tirou a faixa de preço (regra 38). Atenção na replicação: o valor no `.env` vale mais que o padrão do código, então mudar o padrão não basta, é preciso editar o `.env` do cliente. |
| 04/12/2026 | Mais 9 nichos: 43 nichos e 391 palavras. A mineração guarda quantas candidatas havia (`candidatas`) e refaz a lista na hora quando o número muda: nicho novo entra no mesmo dia do `atualizar`. |
| 04/12/2026 | `./robo.sh lojas` achou as 4 lojas pelo nome via `shopOfferV2` (tipo [1] = loja oficial). Glory of Seoul: só 2 de 20 produtos passaram (desconto de loja oficial é baixo). |
| 04/12/2026 | Mais 6 nichos (geek, moda masculina, moda menino/menina, calçados femininos/infantis): 34 nichos e 293 palavras. Atenção: a mineração diária faz uma busca por palavra, e com ~300 palavras leva vários minutos. |
| 04/12/2026 | Lojas favoritas (regra 37): `productOfferV2(shopId: …)` traz os produtos de uma loja; o `shopId` vem do `shopOfferV2(keyword)` (`./robo.sh lojas <nome>`) ou do link do produto (`…-i.<shopId>.<itemId>`). Fica em `dados/lojas_favoritas.json`. Para um cliente novo: cadastrar as lojas dele no primeiro dia. Nicho "coreanos" adicionado. |
| 04/12/2026 | Comparamos com o menu de categorias da Shopee (não há lista oficial nem campo de categoria na API de afiliados) e entraram mais 5 nichos: moda feminina, moda praia, calçados masculinos, celular e informática (só acessórios até R$ 300) e motos. Total: 27 nichos e 235 palavras. |
| 04/12/2026 | Dono pediu mais nichos. Antes: 12 nichos, 3 palavras sorteadas por post e teto de 30% por nicho (poucos nichos dominavam). Agora (regra 36): 22 nichos, piso de 2 palavras por nicho na lista do dia, rodízio de nichos por post e destaque da época com vez dobrada. Para um cliente de outro nicho, ajuste `CANDIDATAS` e `CALENDARIO_DESTAQUE` em `robo/mineracao.py`. |
| 04/12/2026 | Dono notou produto repetido em pouco tempo: o filtro só olhava o ID do anúncio, e o mesmo produto de outro vendedor passava. Regra 35: nome 70% igual fica fora por 3 dias + variedade nos últimos 6 posts + `./robo.sh repetidos`. |
| 02/12/2026 | Criado o agente `promo-roteirista` (roteiros de vídeo magnéticos, sem urgência falsa nem promessa sem prova). |
| 01/12/2026 | Dono atualizou a VPS: mineração automática diária + Ano Novo + plano B corrigido no ar. |
| 25/11/2026 | Criados mais 8 agentes (mineração, tendências, métricas, postagens, copy, crítico, gerentes de produto e de operações). |
| 25/11/2026 | Criados 9 agentes de apoio `promo-*` (ver §7). |
| 25/11/2026 | Textos do grupo prontos em `textos-do-grupo.md` (descrição, boas-vindas fixada, aviso de grupo cheio, abertura), com aviso de link de afiliado. Modelo reaproveitável para os próximos clientes (trocar o nome). |
| 25/11/2026 | **Landing:** rascunho do template pronto em `landing/` (`index.html` genérico + `config.js` por cliente, ~19 KB, sem fontes externas). Rodízio de grupos = primeiro grupo com `cheio: false`; Pixel só carrega com `pixelId`; UTMs por origem (ver `landing/README.md`). Aguardando o dono escolher o domínio. Nada publicado. |
| 25/11/2026 | **Landing:** dono escolheu **subdomínio do ballestech.com.br** (opção sem custo) e enviou a logo (preto + dourado). Página trocada para fundo preto e botão dourado; a logo entra com as bordas esfumadas (o fundo dela é quadrado). DNS do ballestech.com.br está na Hostinger (`dns-parking.com`). `achadinhos.ballestech.com.br` está livre. O conector Hostinger pediu novo login. Lição para o produto: pedir a logo em PNG com fundo transparente. |
| 25/11/2026 | **Landing:** endereço escolhido: `achadinhosdalay.ballestech.com.br` (livre). Decidido hospedar **na própria VPS do robô** (já paga; no futuro o robô troca o grupo sozinho), com Caddy (HTTPS automático) em `landing/docker-compose.yml`, separado do robô. Não testado aqui (o ambiente do Claude não tem Docker): testar na VPS. Falta: registro DNS tipo A → IP da VPS (precisa do conector Hostinger reconectado). |
| 25/11/2026 | **Landing:** conector Hostinger reconectado. Conferido: zona DNS do ballestech.com.br (operação `dns_records_list`) e IP da VPS (`vps_virtual-machines_list`). Registro proposto: `achadinhosdalay` tipo A → IP da VPS, TTL 300, sem sobrescrever nada (`overwrite: false`). Passou na validação (`dns_records_validate`). Aguardando o OK do dono para criar. |
| 25/11/2026 | ✅ **Landing:** dono aprovou e o registro DNS `achadinhosdalay` (A → VPS) foi criado pelo conector (`dns_records_update`, `overwrite: false`). Já resolvia **em menos de 1 minuto** (dns.google), e os outros registros ficaram intactos. A VPS não tem firewall da Hostinger (`firewall_group_id: null`), então as portas 80 e 443 estão abertas. |
| 25/11/2026 | ✅ **Landing no ar (sem divulgar):** o dono rodou 1 comando no Terminal do navegador (`git pull` + `.env` com `DOMINIO` + `docker compose up -d` na pasta `landing/`). O Caddy emitiu o HTTPS na primeira tentativa, e o HTTP redireciona para HTTPS. Conferido de fora: a página tem 6,7 KB comprimida (zstd), e com config e logo o total é ~33 KB, carregando em ~1,3 s no celular simulado; `config.js` sem cache e logo com cache de 7 dias; README, Caddyfile e .env dão 404. Botão em modo prévia (sem link do grupo). Textos enviados ao crítico e à conformidade. |
| 25/11/2026 | **Landing:** o dono pediu um visual **3D futurista**, e a página foi refeita só com CSS (grade em perspectiva, anéis em volta da logo, cartões de vidro, botão com brilho), com 2 colunas no computador e ~45 KB no total. **Crítico** deu nota 6: aplicado o que era técnico (metas estáticas + `og.jpg` para a prévia do link, botão visível na 1ª tela em celular pequeno, cores aplicadas antes de desenhar). **Conformidade** VETOU a divulgação até: (1) haver link real do grupo; (2) tirar "Shopee" do título (aplicado); (3) ter banner de consentimento e `privacidade.html` antes do Pixel; (4) fazer anúncios só pela conta cadastrada no afiliado. Os pontos de texto do crítico (volume de mensagens, voz em 1ª pessoa da Lay, paleta clara) foram levados ao dono. |
| 25/11/2026 | ✅ **Landing 3D no ar (sem divulgar):** para atualizar basta `cd /opt/tutoriais && git pull` na VPS, sem reiniciar o Caddy. Conferido que o site no ar é idêntico ao Git (md5) e que `og.jpg` responde. Aguardando a aprovação visual do dono no celular. |
| 25/11/2026 | **Landing:** o dono pediu **uma página só, curta, com frase de impacto que não seja "achadinhos"**. Refeita como tela única: "A gente garimpa. **Você só aproveita.**", 3 selos de destaque e o botão "Quero entrar no grupo". O aviso obrigatório vai em letra pequena na mesma tela. Conferido que cabe sem rolar em 360×640, 390×664 e 1440×860. O HTML tem 16 KB. Lição para o produto: o cliente prefere uma tela única, com a frase forte, a menos texto. |
| 25/11/2026 | **Landing:** o dono escolheu a frase **"Pare de caçar promoção. Ela chega até você."** (opção 1 de 3). Com frase mais longa, título e logo reduzidos em telas baixas para continuar cabendo em 360×640. |
| 25/11/2026 | ✅ **IG-1 concluído:** Instagram **@achadinhosdalay40** criado (o @ sem número já existia) e em conta profissional. Para ver o vínculo com a Página, use o app do celular ou o Facebook (Página → Configurações → Contas vinculadas): o Editar perfil do Instagram na web não mostra. Desligar "Perfil gerado por IA" se a conta não apresenta uma pessoa criada por IA. O Metricool já tinha 3 marcas de outros projetos, então o Achadinhos ganha uma **marca própria** (uma marca por cliente). |
| 25/11/2026 | ✅ **IG-2 concluído:** achadinhosdalay40 e a Página no Metricool. O IG entrou na marca "laycmballes" no lugar do @os_discipulados, e o dono aceitou. Uma 4ª marca chegou a ser criada (id 8368938, só com YouTube), então o plano **permite** mais marcas: o erro foi conectar o IG fora da marca nova. **Para o produto:** criar a marca, entrar nela e só então conectar; usar 1 marca por cliente. Plano de aquecimento em `instagram/AQUECIMENTO.md`. |
| 29/11/2026 | **Landing:** como o robô agora também posta **Amazon** (fila manual), o aviso do rodapé passou a citar "Shopee e Amazon", com a frase exigida pelo Contrato Operacional dos Associados ("Como Associado da Amazon, ganho com compras qualificadas") e "não somos a Shopee nem a Amazon". Regra para o produto: o aviso lista só as lojas que o robô usa, e quando entrar loja nova (ex.: Mercado Livre) é preciso atualizar `aviso` em `config.js`. |
| 29/11/2026 | **Landing:** alinhada ao `docs/guia-da-marca.md` (regra 25): **Poppins** servida da própria VPS (3 × 8 KB, sem Google Fonts) e frase de preço oficial. A Poppins é mais larga, então foi preciso reduzir título e selos e esconder o selo "grupo gratuito" em telas baixas para caber em 360×640. Lição: com a fonte trocada, sempre medir de novo se a página cabe na tela. |
| 29/11/2026 | **Landing:** com o OK do dono, o chip do robô virou o **número oficial de atendimento** (link `wa.me/message/…` do WhatsApp Business). O link entrou no rodapé ("Atendimento: WhatsApp", campo `marca.atendimento` em `config.js`) e o antigolpe virou "Só atendemos pelo número oficial abaixo e nunca pedimos Pix". Atenção: link `wa.me` abre conversa no privado e **não serve** de convite do grupo (o convite é `chat.whatsapp.com/…`). |
| 29/11/2026 | **Landing:** conformidade APROVOU COM CONDIÇÕES. Incluído o Mercado Livre no rodapé ("não somos a Shopee, a Amazon nem o Mercado Livre"). Como a Amazon sai sem preço (regra 31) e não se fala em desconto sem desconto mostrado (regra 30), o subtítulo e o selo deixaram de prometer "desconto". O convite do grupo ficou em `config.js` atrás de uma **trava** `grupoLiberado: false`: o link fica pronto e só abre com o OK do dono (testado travado e liberado). |
| 29/11/2026 | **Landing:** criados o **aviso de consentimento** (Aceitar/Recusar, com o mesmo peso) e o `privacidade.html` (responsável, o que o Pixel coleta, finalidade, base legal consentimento, Meta fora do Brasil, prazo, como retirar, direitos do art. 18, número visível no grupo, links de afiliado). O Pixel só carrega depois do Aceitar. "Mudar minha escolha" apaga `_fbp`/`_fbc` e mostra o aviso de novo. Testado com Playwright (o Pixel bloqueado na rede do teste). Para o produto: o cliente só precisa preencher `responsavel` e `pixelId` em `config.js`. |
| 29/11/2026 | **Landing:** a conformidade VETOU o 1º rascunho do Pixel por 4 pontos, todos corrigidos: (1) o `_fbp` fica no domínio-**raiz** (`.ballestech.com.br`), então para apagar é preciso percorrer todos os níveis do domínio; (2) o banner precisa citar a mesma finalidade da política (medir **e** remarketing, com dados indo para fora do Brasil); (3) "Recusar" com o mesmo destaque do "Aceitar" (Guia de Cookies da ANPD); (4) política com portabilidade, bloqueio, ANPD e prazos (90 dias para o `_fbp`, até 180 para os públicos). Extras: `autoConfig false` e trava "sem responsável, sem Pixel". Lição para o produto: subdomínio compartilha o `_fbp` com o site principal, então para cada cliente o melhor é um domínio próprio. |
| 01/12/2026 | **Painel:** prévia do painel de métricas em `painel/site/` (cópia da estrutura do painel low-ticket com a marca do Achadinhos: preto, dourado, creme, Poppins e a logo da landing). Página única que lê um `dados.json`; o exemplo vem com `"exemplo": true` e mostra a faixa "PRÉVIA COM DADOS DE EXEMPLO". O "Status do projeto" é lido do `STATUS.md` por `painel/etapas_do_status.py`. Os alertas de "O que fazer hoje" são calculados na página a partir das metas, para não ficarem desatualizados. Para o produto: cada cliente troca só logo, cores e metas. Lição: no celular, o título e o seletor de período precisam ficar em linhas separadas (grade), senão se sobrepõem. |
| 01/12/2026 | **Painel:** o dono escolheu publicar em `painel.ballestech.com.br/lay/`, dentro do painel das ofertas low-ticket (mesma senha e mesmo "lembrar de mim", sem DNS novo). Descoberta: a VPS tem **um único Caddy** (projeto `ofertas-web`, configurado em `ofertas-low-ticket/infra/`), que também serve a landing; o projeto `landing` daqui está parado. Por isso, publicar qualquer página nova exige mudar aquele repositório (rota `handle_path /lay/*` no `Caddyfile`, já no `main`) e acrescentar 1 volume no compose da VPS (`/opt/tutoriais/robo-promocoes/painel/site:/painel-lay:ro`). O compose da VPS guarda a senha do painel, então esse volume é acrescentado na VPS pelo dono e nunca via API pelo Claude. Para o produto: cada cliente pode ter `/<cliente>/` no mesmo painel, ou um Caddy próprio. |
| 01/12/2026 | **Painel:** o `.gitignore` da raiz ignora toda pasta `site/`, então a página do painel não tinha subido e a VPS ficou sem ela. Corrigido com a exceção `!robo-promocoes/painel/site/`. Como o repositório é público, os dados reais (`dados.json`) continuam ignorados e ficam só na VPS. Sem esse arquivo, a página mostra `dados-exemplo.json`. Lição: depois de criar pasta nova, conferir com `git ls-files` se ela entrou no commit. |
| 01/12/2026 | **Painel com dados reais:** `robo/painel.py` gera `painel/site/dados.json` dentro do robô, a cada 30 min (`PAINEL_MINUTOS`) e com `./robo.sh painel`. Fontes: posts da tabela `postados`; pedidos e comissão do `conversionReport` da Shopee (o formato sai do subId `canal-formato-post`); membros pela Evolution, com 1 número por dia gravado na tabela `painel_membros` (o histórico começa no dia em que liga); saúde; e o STATUS. **A Open API da Shopee não informa cliques**, por isso o painel mostra "sem dado" e esconde as colunas de cliques. Para ver os cliques, só no painel de afiliado. O compose do robô monta `./painel/site` (escrita) e a pasta do projeto (leitura). A página mostra "DADOS PARADOS" se o arquivo tiver mais de 90 min. As metas ficam no `.env` (`META_POSTS_DIA` etc.). |
| 01/12/2026 | **Painel e grupo:** a API do Metricool só existe no plano Advanced, e o dono decidiu não usar. O Instagram fica fora do painel automático e o Claude lê os números pelo conector quando o dono pedir. O dono também perguntou se dava para mandar o histórico do grupo a quem entra. O WhatsApp não mostra mensagens antigas a membro novo, e mandar no privado arrisca banir o chip e esbarra na LGPD. A alternativa aprovada é uma boas-vindas **no grupo** com as 5 melhores ofertas do dia, no máximo 1 vez a cada 3 h, encaminhada para a sessão principal. Para o produto: oferecer as boas-vindas no grupo como recurso padrão. |
| 01/12/2026 | **Painel por mês:** o dono pediu um menu com os dados de cada mês. O `dados.json` passou a trazer o histórico inteiro, desde o mês do 1º post, com o `detalhe` por dia, loja e formato e as `vendas` por produto. A página soma o período escolhido: últimos 7 dias, últimos 30 dias ou cada mês. Na comparação, o mês é medido contra o mês anterior. A API da Shopee só devolve cerca de 3 meses, por isso o robô guarda cada conversão na tabela `painel_conversoes` do SQLite e os meses antigos continuam no painel. Cancelamentos atualizam o registro, porque a chave é o `conversionId`. Amazon e Mercado Livre ficam sem planilha de vendas (decisão do dono) e o painel mostra só os posts dessas lojas. |
| 01/12/2026 | **Landing:** entrou o **TikTok Shop** (4 lojas). Para não estourar a tela única, o subtítulo passou a dizer "nas lojas parceiras" e só o rodapé lista as 4, com "Grupo independente: não somos nenhuma dessas lojas". Regra para o produto: título e subtítulo genéricos ("lojas parceiras") e a lista de lojas só no rodapé, porque muda com o tempo. |
| 01/12/2026 | **Landing:** o convite do grupo foi **redefinido** no WhatsApp e o botão passou a dar "o link de convite foi redefinido". Trocado em `config.js` pelo link novo, sem os parâmetros de compartilhamento (`?s=cl&p=a&iam=2`). Lições: (1) nunca tocar em "Redefinir link" com o grupo divulgado; (2) `./robo.sh convite` mostra o link atual pela Evolution; (3) proposta: o robô sincronizar o convite com a landing sozinho. |
| 01/12/2026 | ⚠️ O botão da landing parou de funcionar ("o link de convite foi redefinido"): o convite do grupo foi redefinido no WhatsApp depois de publicado. Correção: pegar o convite novo (app ou `./robo.sh convite`), trocar em `landing/config.js` e rodar `git pull` na VPS. **Para o produto:** nunca tocar em "Redefinir link" com a landing no ar; depois de qualquer troca, testar o botão pela bio do IG. |
| 07/12/2026 | **Amazon, tag automática:** `AMAZON_TAG` no `.env` faz o robô pôr a tag do cliente em todo link `amazon.com.br` da planilha (troca a de outra pessoa; link curto `link.amazon` fica igual). Pesquisa do mesmo dia: a PA-API foi desligada em 2026; a **Creators API** (busca automática) exige 10 vendas em 30 dias. Mercado Livre e Shein não têm API oficial de afiliados (só via login/cookies, com risco de bloqueio); Magalu converte o link só com os 2 códigos do parceiro, sem login. |
| 07/12/2026 | **Magalu (Influenciador Magalu):** os links levam `partner_id` (programa) e `promoter_id` (a conta). O link curto `magazineluiza.onelink.me` não abre fora do navegador; peça ao cliente para abrir e copiar o endereço longo. `MAGALU_PARTNER_ID`/`MAGALU_PROMOTER_ID` no `.env` fazem o robô converter qualquer link da Magalu. Busca automática: o site responde 403 a robôs e não há API de afiliados; não burlamos bloqueio. Aviso de conta PJ no painel é opcional (só tributação). |
| 07/12/2026 | **Lojas sem API própria → redes de afiliados.** Mercado Livre, Shein, Magalu e C&A não têm API de afiliados. Automatizar pelo login do cliente (cookies) arrisca bloqueio, e o site da Magalu bloqueia robôs. O caminho oficial são as redes: a **Awin** tem SHEIN BR, C&A, Renner, Netshoes, Nike, KaBuM, Leroy Merlin, Boticário e outras, com feed de produtos e gerador de links por API; a **Lomadee** tem SHEIN, Mobly, Electrolux e outras. Receita: o cliente cria a conta na rede, pede cada programa e põe a chave da API no `.env`; o robô lê os feeds. |
| 07/12/2026 | **Awin, cadastro:** o país vem como **Reino Unido** por padrão; troque para **Brasil**, senão a conta não vê as lojas daqui. Tipo promocional principal: **Comunidades e conteúdo gerado pelo usuário** (o grupo), mais **Criadores de conteúdo e influenciadores** (o Instagram); nada em Exibir, E-mail e Pesquisar (é para quem compra anúncio). URL: a landing do grupo. Código: `robo/awin.py` lê o feed do Create-a-Feed (CSV gzip), cujo `aw_deep_link` já é o link com comissão. |
| 08/12/2026 | **Awin, pedidos às lojas:** o Claude do PC (no navegador do dono) pediu 190 programas de varejo e leu os termos de cada um; 3 aprovaram na hora. Descobertas: SHEIN, Netshoes, Leroy Merlin e Camicado **não estão** na Awin Brasil, ao contrário de listas de terceiros (sempre conferir no painel); muitas lojas **não aceitam pessoa física** (conta PJ ajuda); Vivara e Ferreira Costa proíbem sites de cupom. O painel da Awin não tem opção de foto de perfil. Como entram lojas de todo tipo, o robô barra erótico, fumo, arma, fogos e brinquedo de bebê nos produtos da Awin, e no Create-a-Feed só entram lojas do perfil do grupo. |
| 08/12/2026 | **Lomadee:** conta no CNPJ; em **Meus canais** criar um canal de WhatsApp (pede o número do chip, não o convite do grupo) e um de Instagram; cada link gerado fica ligado ao canal, e as vendas aparecem separadas. SHEIN, Mobly e Dyson aceitam grupos de WhatsApp. A API oficial (docs.lomadee.com.br, host `api.lomadee.com.br`, header `x-api-key`) tem catálogo de produtos (`/affiliate/products`, 10 req/min, preços em centavos) e encurtador (`POST /affiliate/shortener/url`, tipo `Custom`), que devolve um link por canal. Chave em Credenciais de API com products:read, brands:read e shortener:write. Lição: o Claude no Chrome do PC do dono faz bem esses cadastros longos (190 pedidos na Awin, canais na Lomadee); a sessão na nuvem prepara as instruções e o código. |
| 08/12/2026 | **Awin, 1º feed real (Carraro, móveis):** no Create-a-Feed só dá para marcar lojas que **já aprovaram e têm feed**; Clovis e Phyto não apareceram. O feed veio no **formato Google** (`title`, `price` "344.07 BRL", `sale_price`, `availability`, `adult`), e o robô passou a aceitar os dois formatos. A Carraro manda 1.723 produtos **sem `sale_price`**, ou seja, sem desconto, e o robô não posta nenhum: loja sem preço promocional no feed não serve para grupo de ofertas. O link do feed tem uma chave no caminho; se for parar no chat, não pode ir para o Git. |
| 08/12/2026 | **Awin, um link por formato:** no Create-a-Feed só dá para juntar lojas com o **mesmo formato de feed** (Awin ou Google). As outras ficam cinza, e não é falta de aprovação. Faça um link por formato e ponha todos em `AWIN_FEED_URL`, separados por espaço; o robô baixa e junta. |
| 08/12/2026 | **Lomadee na prática:** a API de produtos só tem catálogo das marcas que o integram (em 08/12, só a Friopeças); SHEIN, Mobly e Dyson voltam 0 produtos. As campanhas exigem a permissão **campaigns:read**: sem ela, dá 403. Em 08/12: SHEIN 0 campanhas, Mobly 1 ("Bota Fora"), Dyson 0. O que a Lomadee entrega de verdade é o **encurtador**: link normal da loja → link de afiliado do canal. Por isso a SHEIN entra pela planilha, com o link convertido sozinho. Antes de prometer automação de uma rede, rode `./robo.sh lomadee`. |
| 08/12/2026 | **Roteiros magnéticos (regra 42):** o `promo-roteirista` v2 entrega 3 ganchos com nota e o crítico aponta o segundo em que o vídeo arrasta. Os números de cada vídeo vão para `trafego/ganchos.md`. **Cliente novo:** copie `trafego/ganchos.md`, zere os aprovados e os números e mantenha os reprovados (o que já falhou não precisa falhar de novo). |
| 11/12/2026 | **Awin, links com vírgula:** o link do Create-a-Feed tem vírgulas por dentro (lista de feeds `fid/1,2,3` e de colunas). O robô separava `AWIN_FEED_URL` também por vírgula, picava o link em 70 pedaços e só lia 1 loja (Continental). Corrigido: os links se separam **por espaço** (a vírgula só separa quando vem colada antes de outro `http`). Depois de trocar os links, apague `dados/awin_feed*.csv.gz`, senão o robô usa o arquivo velho por até 6 h. Link A (formato Awin) = 44 lojas; link B (formato Google) = 6 lojas. |
| 11/12/2026 | **Awin, escolher lojas pelo feed:** das 47 lojas aprovadas, 24 não mandam "preço de" (`rrp_price`/`product_price_old` vazios), entre elas KaBuM, Lego e Carraro, e por isso nunca geram post. Libere só quem aparece com desconto na tabela do `./robo.sh redes`. Desconfie de loja com mais de 50% do catálogo "em promoção" (Posthaus, Fut Fanatics): o "preço de" costuma ser inflado. **Atenção ao nome:** `liberar` casa por pedaço do nome e sem tirar acento, então use o nome como está no feed ("Loja do Mecanico") e seja específico quando um nome contém outro ("Continental BR", senão "Webcontinental" também entra). |
| 11/12/2026 | **Divisão entre lojas:** `AWIN_PROPORCAO` e `LOMADEE_PROPORCAO` definem a fatia de cada rede, e a Shopee fica com o resto. Rede sem catálogo (a Lomadee hoje) deve ficar em 0, senão a fatia dela cai na Shopee sem ninguém perceber. Mudou o `.env`? Rode `docker compose up -d --force-recreate robo` para o robô ler de novo. O cliente #1 está com 40% Shopee e 60% Awin. |
| 11/12/2026 | **Teto de preço por loja:** `AWIN_PRECO_MAXIMO_LOJA="Loja do Mecanico=10000,Outra=500"` limita o preço "por" de cada loja (use pedaço do nome como está no feed, sem acento). Escreva o valor **sem ponto de milhar** (`10000`, não `10.000`, que o robô leria como 10). A tabela do `./robo.sh redes` já conta só o que passa no teto. |
| 12/12/2026 | **Foto "sem imagem" e teto geral:** algumas lojas da Awin mandam no feed uma foto genérica "No image available" no lugar da foto do produto, e o post sai feio. O robô agora descarta foto cujo endereço tem `noimage`, `placeholder`, `sem-imagem` etc. e foto usada em 5 ou mais produtos da mesma loja (é a genérica). E o `PRECO_MAXIMO` passou a valer para todas as fontes (Shopee, Awin, Lomadee e planilha), não só a Shopee: num cliente novo, combine o teto já na instalação (aqui: R$ 10.000). |
| 12/12/2026 | **Lomadee manda preço como texto às vezes:** a API costuma mandar o preço em centavos como número, mas alguns produtos vêm com texto, e um único produto assim derrubou a varredura inteira do catálogo (`TypeError: '>' not supported between str and int`). Agora o robô aceita número ou texto (texto com vírgula ou ponto = reais) e, se um produto vier esquisito, pula só ele. Regra geral para integrar rede nova: nunca confie no tipo do campo; um produto ruim não pode parar a leitura. |
| 12/12/2026 | **Planilha manual desligada:** o dono decidiu não usar a fila manual (dá trabalho todo dia e é o contrário do "zero trabalho manual"). Para desligar, basta deixar `FILA_CSV_URL=` vazio no `.env` e recriar o robô: o robô, o relatório e o painel já entendem vazio como "sem planilha". Num cliente novo, ofereça a planilha só como opcional; o produto padrão é 100% automático (Shopee + Awin + Lomadee). |
| 12/12/2026 | **Foto genérica derrubou a Fastshop inteira:** depois do filtro de foto "sem imagem", a Fastshop caiu de 630 para 0 ofertas (StudioZ de 3.493 para 1.107): a foto principal (`merchant_image_url`) dessas lojas é a mesma genérica em muitos produtos. O robô agora tenta as outras colunas de foto da linha (`aw_image_url`, `large_image`, `image_link`…) antes de descartar o produto. Ao gerar o feed (Create-a-Feed) de um cliente novo, marque também as colunas `aw_image_url` e `large_image`. |
| 12/12/2026 | **Cupons automáticos:** Awin = `POST https://api.awin.com/publisher/{id}/promotions` com `filters` (`membership: joined`, `regionCodes: ["BR"]`, `type: voucher`, `status: active`) e `pagination` (pageSize até 200), token Bearer da página API Credentials; o código só vem para lojas que te aprovaram; o link é o `urlTracking`; descarte cupom com `voucher.attributable` (ver a linha de correção abaixo). Lomadee = `GET /affiliate/campaigns?types=GenericCoupon&status=onTime` (limit máx. 20; a chave precisa do escopo `campaigns:read`); o link é o `shortUrls` do canal do WhatsApp. Datas das APIs vêm em UTC: converta para o fuso do grupo antes de escrever "Válido até". Num cliente novo: `CUPOM_PROPORCAO=0.1` e rode `./robo.sh cupons` para mostrar a lista ao cliente. |
| 12/12/2026 | **Escolher marcas da Lomadee:** rode `./robo.sh lomadee varrer` (catálogo inteiro, ~35 min, em segundo plano) e mostre ao cliente a tabela marca, produtos e com desconto. Descarte: marcas que aparecem só com código (não têm parceria com a conta, sem comissão), marcas com quase 100% dos produtos "com desconto" (preço "de" inflado), farmácia/saúde e bebida alcoólica. Prefira o que combina com o público e a época (aqui: ar-condicionado em Cuiabá, brinquedos no Natal). As escolhidas vão em `LOMADEE_MARCAS` (nome como aparece na tabela) e a fatia em `LOMADEE_PROPORCAO`. |
| 12/12/2026 | **Lomadee dá 504 de vez em quando:** a listagem de campanhas (`/affiliate/campaigns`) às vezes demora e volta HTTP 504. O robô tenta de novo até 3 vezes nos erros 502/503/504 e filtra por `organizationIds` (só as marcas escolhidas), o que reduz as páginas. Se ainda falhar, os cupons dessa rodada ficam para a próxima e o post vira oferta normal. |
| 12/12/2026 | **Cupom da Awin de loja liberada some:** a API de promoções pode trazer o cupom sem `urlTracking` sem `urlTracking`. Nesse caso o robô monta o link oficial `https://www.awin1.com/cread.php?awinmid=<id da loja>&awinaffid=<seu ID>&ued=<url>`. O `./robo.sh cupons` mostra o motivo de cada cupom que ficou de fora. |
| 12/12/2026 | **CORREÇÃO, `attributable` não quer dizer "sem comissão":** pela documentação da Awin, `attributable=true` faz a venda com o código contar para o afiliado mesmo sem clique no link (atribuição por cupom). Com `false`, a comissão vem normalmente quando a pessoa clica no seu link de rastreio antes de comprar, e por isso o post sempre leva o `urlTracking`. O robô descartava esses cupons por engano (28 cupons de 5 lojas liberadas); agora entram. Cupom com título de recado para o afiliado ("cupom perfeito para você divulgar") continua fora. Fastshop: 97,6% do arquivo vem sem "preço de". |
| 12/12/2026 | **Texto e validade dos cupons:** lojas escrevem "por tempo limitado" no título: entra na lista de urgência e o cupom fica fora (guia da marca). Validade em outro ano sai como dd/mm/aaaa. Loja da Awin com o feed sem `rrp_price`/`product_price_old` (Kabum) não tem como mostrar desconto: aproveite só os cupons dela. |
| 12/12/2026 | **Validade "infinita":** algumas lojas da Awin cadastram o cupom com fim daqui a um ano ou mais. O post só mostra "Válido até" quando faltam 60 dias ou menos; fora isso, a linha some para não prometer uma data em que nem a loja acredita. |
| 12/12/2026 | **Foto do feed quebrada:** o Evolution devolve 500 quando a URL da foto dá 404 na loja, e o ciclo morria sem postar. Agora o post vai só com texto e a prévia do link. **Catálogo da Lomadee:** a leitura leva ~10 min (9 marcas x até 10 páginas, 10 req/min). Depois de instalar ou atualizar, deixe o robô rodar uns 15 min sem reiniciar e procure `[lomadee] catálogo atualizado` no log. Com isso, a leitura grava marca por marca e uma marca com erro não derruba as outras. |
| 12/12/2026 | **Loja da Awin com zero ofertas mesmo liberada (caso Fastshop):** rode o diagnóstico em três passos: colunas de foto, faixa de desconto e foto dos que estão na faixa. Na Fastshop, o "preço de" só vinha nas linhas sem foto. Nesse caso o problema está no arquivo da loja: avise a Awin ou a loja e não force. Para liberar uma loja que o dono pedir: `./robo.sh redes liberar <parte do nome>`. |
| 11/12/2026 | **Lomadee para todas as lojas:** a planilha aceita link de **qualquer** marca da Lomadee. O robô lista as marcas da conta (`GET /affiliate/brands`, campo `site`, 20 por página, guardado 24 h), acha a marca pelo domínio e gera o link do canal WhatsApp (guardado em `dados/lomadee_links.json`, para não gerar de novo a cada leitura). Shopee, Amazon, Magalu e Awin ficam de fora, porque têm caminho próprio. Uma vez por semana, o robô varre o catálogo geral (`/affiliate/products`, 10 req/min, 30 páginas ≈ 3,5 min, em segundo plano) e o relatório avisa quais marcas passaram a ter produtos. `./robo.sh redes` mostra as marcas que a conta enxerga e a última varredura. A doc está em docs.lomadee.com.br/api-reference/... (as URLs curtas dão 404). |
| 12/12/2026 | **Lomadee, 1ª varredura real (11/12):** 3.000 produtos de 3 marcas: Friopeças 1.614, Ferramentas Kennedy 852 e Candide 534. SHEIN, Mobly e Dyson não têm produtos na API. O número redondo era o teto de 30 páginas, que agora é 300 (até ~35 min em segundo plano). A varredura também conta quantos produtos têm desconto real. A conta enxerga 125 marcas, e os links de todas viram link de afiliado na planilha. Para varrer na hora: `./robo.sh lomadee varrer` (em segundo plano: `nohup docker compose run --rm -T robo python -m robo lomadee varrer > /tmp/varredura.txt 2>&1 &`). |
| — | **Próximo:** enquanto a Shopee analisa: contratar a VPS → chip e grupo de teste. Anotar quantos dias a aprovação levou. |
