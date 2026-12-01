# Criativos e tráfego pago do "Achadinhos da Lay": plano e passagem de sessão

Frente **aninhada** ao projeto Robô de Promoções, criada pelo dono em 01/12/2026: produzir criativos e rodar anúncios
pagos (Meta: Instagram/Facebook) que levam pessoas para o **grupo de WhatsApp**.

## Funil
Anúncio (Reels/Stories/Feed) → landing https://achadinhosdalay.ballestech.com.br (UTM `utm_source=instagram` ou
`facebook`, `utm_medium=paid_social`, `utm_campaign=<nome>`) → botão → grupo (`chat.whatsapp.com/…`, já liberado).
**Métrica-chave: custo por membro novo no grupo.** Métricas secundárias: CTR, custo por clique e chegada na landing.

## Ativos que já existem
- Marca: `robo-promocoes/docs/guia-da-marca.md` (passo 0, regra 25). Logo em `landing/logo.webp`. Preto, dourado e creme. Fonte Poppins.
- Voz: ElevenLabs "Laynner" (`ky8uyzPbdC63TyithSkF`, eleven_v4). **1 versão por roteiro aprovado** (regra 23).
- Modelo de vídeo: `instagram/criativos/…-v3-sem-amigas.mp4`. O dono **não quer postar** esse teste; serve só de modelo.
  Ver também `instagram/criativos/ROTEIROS.md` (roteiros A/B da sessão Instagram).
- Contas: Página do Facebook + @achadinhosdalay40; conta de anúncios ligada à marca "laycmballes" no Metricool;
  conector Windsor.ai (paid media `facebook`) para ler os resultados.
- Referência de processo: o repositório `Geffersonballes/ofertas-low-ticket` (agentes `gestor-de-trafego`,
  `roteirista-de-criativos`, `analista-de-criativos`, skills `top5-criativos`, `revisar-criativos`). Para consultar, anexe
  **só para leitura** e não altere nada lá.

## Regras (inegociáveis)
1. **Dinheiro só com o dono:** campanhas, conjuntos e anúncios são criados **pausados/rascunho**. Ativar, publicar e mudar
   orçamento só com o pedido explícito do dono na conversa (regra 14).
2. Revisão: cada criativo passa pelo `promo-critico` (nota 8 ou mais, regra 26) e pelo `promo-conformidade` (veto) antes de subir.
3. Conformidade (parecer de 29/11):
   - sem marca da Amazon/Shopee/ML no anúncio;
   - sem promessa de % de desconto e sem urgência falsa;
   - sem "ganhe dinheiro";
   - a Amazon aparece sem preço.
   - Há indício de que a Shopee proíbe tráfego pago direto para link de afiliado: o anúncio leva para a **landing/grupo**,
     nunca para o link de afiliado. Confirmar a regra no painel da Shopee.
4. **Pixel:** só com o banner de consentimento e a página de privacidade no ar (sessão Landing; está esperando dados do dono).
   Até lá, medir por UTM e pelo crescimento do grupo.
5. Sem prova inventada (depoimentos, prints, número de membros falso). Sem "amigas". Sem urgência falsa.
6. Atenção ao ritmo do robô (5 min, decisão do dono): muita gente entrando de uma vez + muitos posts aumenta a chance de
   saída e de banimento. Alinhar o volume do anúncio com a capacidade do grupo (cerca de 1.024 por grupo; rodízio na landing).

## Primeiros passos sugeridos (um por vez com o dono)
1. Orçamento de teste (diário e total) e objetivo (tráfego para a landing).
2. 3 ângulos de criativo (ex.: "pare de caçar promoção", "achadinhos do dia no seu WhatsApp", "grupo só de ofertas, sem spam")
   × formatos (Reels com a voz Laynner e telas de produto real da Shopee; estático para Stories).
3. Público inicial: Brasil (ou região), 18–45, interesses em compras online e Shopee, com Advantage+ como alternativa.
4. Campanha em rascunho → prévia para o dono → ligar só com o OK.
5. Leitura diária: custo por membro, CTR e criativo vencedor → `promo-analista-de-metricas` e gestor de processos.
