# Marca 2: grupo de beleza coreana (K-beauty), plano

Segundo funil do dono, com marca própria, e o **primeiro teste de replicação do produto**: o mesmo código e o
mesmo manual servem para montar um funil completo novo. Decidido em 30/11/2026.

## Funil
Anúncios e criativos próprios (Instagram/Meta) → **landing própria** → **grupo de WhatsApp próprio**, só de beleza coreana.

## Regra de curadoria (o que pode entrar)
1. **Só lojas da lista branca:** os distribuidores autorizados que as marcas coreanas divulgam (o dono citou a Kokeshi;
   o segundo nome ainda está para confirmar). A lista fica em `lojas.md`, com o link de cada loja na Shopee e a fonte.
2. **Só selo Shopee Mall / Loja Oficial** (garantia de original da Shopee).
3. Nota da loja de 4,8 ou mais, com muitas avaliações; só categoria beleza e cuidados pessoais.
4. Seguidores e quantidade de produtos **não** garantem originalidade: são só informação complementar.
5. Cosmético importado precisa de regularização na **ANVISA**; não postar produto "importado direto" fora da lista.

## Como roda
- **Segundo robô** na mesma VPS (outro container com `.env` próprio: `GRUPOS` do grupo coreano, palavras de beleza,
  lista branca de lojas, planilha própria `FILA_CSV_URL`, banco próprio). Pode usar a mesma instância/chip
  (volume moderado nos dois grupos somados) ou um chip novo.
- Antes da Shopee liberar a API: planilha com links de afiliado das lojas oficiais da lista. Depois: busca automática
  `productOfferV2` por `shopId` das lojas da lista + filtro de loja oficial (os campos `shopId`/`shopType` serão confirmados
  na 1ª chamada real).
- **Landing:** cópia do template (`landing/`), mudando só o `config.js` (nome, logo, cores, textos, grupo) num subdomínio
  próprio.
- **Anúncios:** criativos próprios. Regras da Meta para beleza: sem antes/depois, sem promessa de resultado e sem
  "original garantido" sem prova. Passa pelo `promo-critico` e pelo `promo-conformidade` (regras 5 e 26).

## Pendências do dono (uma por vez)
1. 👉 Lista das lojas confiáveis (nome + link da loja na Shopee + de onde veio a lista).
   Já conferidas pelo dono em 04/12 (lojas oficiais, tipo 1 na API):
   - **GLORY OF SEOUL** (gloryofseoul.br, shopId 920292999): reservada para este robô; tirada do Achadinhos da Lay em 04/12.
   - koksara.kbeauty (457864097, vende Medicube e Arencia) e KOKESHI OFICIAL (395166866): estão também no Achadinhos.
   - Para cadastrar neste robô: `./robo.sh lojas "glory of seoul" koksara kokeshi`. O código já busca por `shopId`
     (regra 37).
2. Nome da marca/grupo e @ do Instagram (se houver um perfil próprio).
3. Logo e cores (ou peço para criar).
4. Subdomínio da landing (sugestão: `kbeauty.ballestech.com.br` ou um domínio próprio).
5. Mesmo chip ou chip novo.
