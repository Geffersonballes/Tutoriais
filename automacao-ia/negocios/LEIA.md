# Negócios da Automação Peça por Peça (regra 24, dono 01/12)

Ideia do dono: **cada vídeo que chama para uma automação pode virar um negócio.** Cada negócio tem uma pasta aqui com:

| Arquivo | O que tem |
|---|---|
| `oferta.md` | Para quem é, os pacotes com preço sugerido (implantação e mensalidade), o que entregamos em cada um, o custo estimado e o roteiro do Direct adaptado. |
| `pautas.md` | Mais vídeos para atrair cliente desse mesmo negócio: cada serviço gera uma série de conteúdos. |
| `clientes/` | Uma subpasta por cliente fechado (`AAAA-MM-DD_nome/`), com diagnóstico, proposta, roteiro de implantação e acompanhamento. Sem senhas ou chaves no repositório. |

## Como funciona
1. **Vídeo novo de automação** → a pasta do negócio é criada (ou atualizada) junto com o vídeo, e o `status.md` do vídeo aponta para ela.
2. **Cliente chegou** → o dono avisa "veio um cliente pelo vídeo X: [informações]". O Claude abre a pasta do negócio e monta, junto com o dono:
   - o roteiro da conversa;
   - a proposta com o preço;
   - o plano de implantação.
   Tudo fica em `clientes/`.
3. **Novos vídeos** saem do `pautas.md` do negócio, e cada vídeo novo reforça a mesma oferta.

Os preços são **sugestões** baseadas no mercado (`../comercial/roteiro_negocio_e_precos.md`); quem decide é o dono.
Palavras dos vídeos: **AUTOMAÇÃO** = PDF grátis; **NEGÓCIO** = quer contratar; **DIAGNÓSTICO** = quer saber quais IAs servem pro negócio dele (consultoria).

## Negócios abertos
| Pasta | Vídeo de origem | Serviço |
|---|---|---|
| `atendimento-ia-whatsapp/` | Automação 01, "Cliente mandou mensagem às 22h" | IA que responde o WhatsApp fora do horário |
| `agenda-salao/` | Automação 02, "A agenda que se preenche sozinha" | Agenda automática para salão, barbearia, estética e consultório |
| `anuncios-animados/` | análise de referências (04/12) | Reels e comerciais animados para negócios locais |
| `time-de-agentes/` | análise de referências (04/12) | Um agente de IA por setor da PME (próximo passo depois dos pacotes Completo) |
| `consultoria-ia/` | direção do dono (07/12) | Consultoria de IA da Balles Tech: qual IA serve pra cada empresa ou pessoa (palavra DIAGNÓSTICO) |
