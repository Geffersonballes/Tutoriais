# Painel de métricas do "Achadinhos da Lay": plano e passagem de sessão

Frente **aninhada** ao projeto Robô de Promoções (sessão principal). O dono pediu, em 01/12/2026, um painel
**igual ao painel de métricas das ofertas low-ticket**, mas com a **logo e as cores do Achadinhos da Lay**.

## Referência (copiar a estrutura)
- Repositório `Geffersonballes/ofertas-low-ticket`, pasta `painel/site/`: `index.html` (cerca de 72 KB, página única),
  `dados.json` (chaves: `atualizado_em`, `fonte`, `metas`, `ofertas`, `alertas`, `aprendizados`, `diagnosticos`,
  `leitura_ref`), `manifest.webmanifest` e ícones (funciona como app no celular), fontes Baloo2/Nunito e `logo.svg`.
  Também há `painel/etapas_do_status.py`.
- Publicado em `painel.ballestech.com.br`, com senha. Confira naquele repositório como ele é publicado e protegido
  (sessão de origem: "Painel de métricas — continuação (senha + melhorias)").
- Anexe o repositório só para leitura (`add_repo` com access read) e **não altere nada nele**.

## O que o painel do Achadinhos deve mostrar (adaptar as seções)
- **Funil:** Instagram (seguidores e alcance, via Metricool ou Windsor `instagram`) → landing (visitas e cliques no botão,
  quando houver Pixel ou contador) → grupo (membros) → cliques nos links → pedidos e comissão.
- **Robô:** posts por dia, por loja (Shopee, Amazon, ML) e por formato (padrão, economia, até R$, pergunta, relâmpago,
  Top 5). Fonte: a tabela `postados` do SQLite na VPS (`robo-promocoes/dados/historico.db`).
- **Vendas:** Shopee via `conversionReport` da Open API (as chaves estão no `.env` da VPS; o painel nunca vê as chaves),
  com cliques e pedidos por subId (canal/formato/post). Amazon e ML: valores digitados pelo dono (sem API).
- **Saúde:** robô ligado, WhatsApp conectado, último post, fila da planilha (o mesmo que o relatório das 8h).
- **Metas e alertas** no estilo do painel original (ex.: posts/dia, membros/semana, conversão).
- **Checklist do STATUS.md** (frentes A, A2, A3, B, C, E) com responsável e próximo passo.

## Restrições
- Identidade: `robo-promocoes/docs/guia-da-marca.md` (preto `#0B0B0B`, dourado `#FFC21A`, creme `#FFF6DD`, Poppins,
  logo `landing/logo.webp`). Leia no passo 0 (regra 25).
- Dados sensíveis: sem chaves, sem números de telefone, sem dados de membros. O painel é protegido por senha.
- Como os dados ficam na VPS, a sugestão é um script no robô que gera o `dados.json` periodicamente e o Caddy
  (que já serve a landing na VPS) publica num subdomínio com senha, por exemplo `painel-lay.ballestech.com.br`.
  Decida com o dono.
- Nada vai ao ar sem prévia aprovada pelo dono. Revisão pelo `promo-critico` antes do ✅ (regra 26).

## Decisão de publicação (01/12/2026)
O dono escolheu `painel.ballestech.com.br/lay/`, dentro do painel das ofertas low-ticket (mesma senha). Rota no `infra/Caddyfile` do repositório `ofertas-low-ticket` (commit no `main`, autorizado pelo dono) + volume `/opt/tutoriais/robo-promocoes/painel/site:/painel-lay:ro` no projeto `ofertas-web` da VPS.
