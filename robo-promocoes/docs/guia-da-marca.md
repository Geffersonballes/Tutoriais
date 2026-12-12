# Guia da marca: Achadinhos da Lay

**Passo 0** de todo agente ou sessão que escreve texto, cria arte, vídeo ou página para a marca. Para um cliente
novo, copie este arquivo e troque os valores. Regras com trava são conferidas por `ferramentas/conferir_textos.py`.

## Identidade
- **Nome:** Achadinhos da Lay. Instagram @achadinhosdalay40; marca "laycmballes" no Metricool.
- **Logo:** `landing/logo.webp` (círculo preto e dourado). Use sempre a oficial, sem redesenhar.
- **Cores:** fundo `#0B0B0B` (preto), destaque e botões `#FFC21A` (dourado), texto `#FFF6DD` (creme), texto do botão `#111111`.
- **Fonte:** Poppins (ExtraBold nos títulos, Bold e Medium no resto).
- **Frase principal:** "Pare de caçar promoção. Ela chega até você." (landing, capa do Facebook).
- **Voz:** ElevenLabs "Laynner" (`ky8uyzPbdC63TyithSkF`), modelo eleven_v4, tag `[animada]`.

## Tom
- Brasileiro, animado, curto, com 1 ou 2 emojis por frase.
- Fala com "vocês" e "você", aberto a todo mundo.
- **Não usar "amigas"** (regra 10, com trava).
- **Sem urgência ou escassez falsa:** nada de "corre", "últimas unidades", "só hoje", "acaba em" ou "não dura" (regra 8, com trava).
- **Não insinuar que a Lay testou ou aprovou o produto** (regra 11). Pode usar "a Lay achou e separou".
- Sem alegação de saúde, sem promessa de ganho, sem "dinheiro fácil".
- Frases de oferta **genéricas**, que servem para qualquer produto (o robô sorteia sem olhar a categoria).

## Transparência (obrigatória)
- Onde houver texto institucional (descrição do grupo, Sobre do Facebook, landing, destaque "Dúvidas" do IG):
  avisar que os links são **de afiliado**, sem custo extra para quem compra.
- Se citar a Amazon: incluir **"Como Associado da Amazon, ganho com compras qualificadas"** (regra 22, com trava).
- Preço sempre com "Promoção sujeita a alteração de preço e estoque".

## Lojas
- Lojas do grupo: **Shopee, Amazon, Mercado Livre e TikTok Shop** (TikTok Shop decidido em 01/12/2026). Em textos de
  apresentação, nunca dizer "só Shopee" ou "garimpadas da Shopee": citar as lojas ou dizer "lojas parceiras".
- **Amazon:** modo seguro (sem preço e sem imagem, só link e a frase de Associado) até liberar a API (regra 31).
- **Sem desconto real:** nada de frase de "desconto" ou "promoção" (regra 30). O "preço de" é sempre o da página (regra 29).

## Formatos aprovados
- Ofertas: os 6 formatos de `robo/mensagem.py` (padrão, economize, achadinho até R$, pergunta, relâmpago só com
  prazo real, Top 5 do dia). Ver com `./robo.sh` ou `python -m robo formatos`.
- Cupom (12/12/2026): `🎟️ CUPOM <LOJA>` / título da loja / código / "Válido até" só com a data real da API / link / "Cupom sujeito às regras e ao estoque da loja". Cupom cujo texto da loja tenha urgência ("só hoje", "corre"…) não entra.
- Vídeo: modelo v3 (`instagram/criativos/…-v3-sem-amigas.mp4`). O vídeo de teste **não** será postado.
- Capa do Facebook v2 e bios (`instagram/marca/`).

## Custos
- Nada que gaste crédito ou dinheiro sem o dono aprovar na conversa (regra 14).
- **Voz (P5):** com o roteiro já aprovado, gere **1 versão** (`generations_count: 1`). Peça 2 só quando o dono quiser comparar.
