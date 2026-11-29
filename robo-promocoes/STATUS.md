# Status do cliente #1: Achadinhos da Lay (atualizado em 29/11/2026)

Sequência revisada. ✅ feito · ⏳ aguardando terceiros · 👉 próximo · ⬜ a fazer

## A. Robô e WhatsApp (sessão principal)
- ✅ Afiliado Shopee + informações de pagamento + pedido da Open API enviado
- ⏳ **Aprovação da Open API pela Shopee** (bloqueia as ofertas reais)
- ✅ VPS Hostinger KVM 2 + Docker + Evolution API + robô instalado
- ✅ Formatos de mensagem aprovados (6 formatos + cupom), frases sem "amigas"
- ✅ Grupo "Achadinhos da Lay" criado
- ✅ **Chip exclusivo do robô** conseguido (26/11)
- ✅ Robô trocado para o chip novo (27/11)
- ✅ Teste de envio pelo número novo no grupo novo `120363414222856167@g.us` (27/11)
- 👉 Aquecer o chip novo enquanto a Shopee não libera
- ⬜ Descrição final do grupo (dono vai alterar), foto, "só admins", mensagem de abertura
- ⬜ Definir o número oficial de atendimento (pode ser o próprio chip do robô, atendido no celular)
- ⬜ Com a API: colocar as chaves no `.env` → `python -m robo teste` (ofertas reais) → aprovar → `docker compose up -d robo`
- ⬜ Teste real alguns dias só no grupo → depois divulgar

## A2. Amazon
- ✅ Conta no Amazon Associados (tag laynnerballes-20), canais cadastrados
- ✅ Fila manual (planilha → robô posta): 1ª oferta real postada em 28/11
- ✅ Robô no automático (28/11), por enquanto só no grupo de teste
- ✅ Relatório diário às 8h no WhatsApp do dono + atalho `./robo.sh` (28/11)
- ⬜ Creators API depois das primeiras vendas → busca automática

## A3. Mercado Livre
- 👉 Conta no Programa de Afiliados e Criadores (o dono já tem?)
- ⬜ Produtos na fila manual (`loja = mercadolivre`, link do gerador do painel)

## B. Instagram e Facebook (sessão Instagram)
- ✅ @achadinhosdalay40 profissional + Página do Facebook vinculada
- ✅ Metricool conectado (marca "laycmballes")
- ✅ Capa do Facebook v2 e bios (rascunho)
- ✅ Post 1 "Quem somos" (Dia 1 do aquecimento)
- 👉 Aquecimento de 1 a 2 semanas (posts manuais)
- ⬜ Link da landing na bio (quando a landing estiver no ar)
- ⬜ Reels automáticos com produto real (modelo do criativo v3 pronto; a voz só depois da aprovação)

## C. Landing page (sessão Landing)
- ✅ No ar desde 25/11 em https://achadinhosdalay.ballestech.com.br (Caddy na VPS, pasta `landing/`)
- ✅ Rodapé com Shopee, Amazon e a frase de Associado da Amazon (28/11)
- ✅ Alinhada ao guia da marca (29/11): fonte Poppins hospedada na própria página (3 arquivos de 8 KB) e "Promoção sujeita a alteração de preço e estoque"
- 👉 Link de convite do grupo (dono decide se coloca agora)
- ⬜ Banner de consentimento + `privacidade.html` antes do Pixel da Meta (veto da conformidade)
- ⬜ Atualizar a VPS depois de cada mudança: `cd /opt/tutoriais && git pull` (o Caddy lê a pasta direto)

## D. Depois que tudo estiver no ar
- ⬜ Anúncios no Instagram para encher o grupo (com o crítico e a conformidade)
- ⬜ Coleta de métricas (subId por post já pronto; relatório da Shopee, reações, checagem de saúde)
- ⬜ Frase de efeito por produto via IA; posts de conversa (bom dia, datas)
- ⬜ Antes de vender: código em repositório **privado**
