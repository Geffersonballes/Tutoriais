# Modelo "Plantão IA" para notícias e tutoriais de IA (proposta, 07/12)

**Status: APROVADO PELO DONO em 07/12** ("Sim, mas vamos melhorando ele depois"). É o padrão dos vídeos de notícias e tutoriais de IA. As melhorias entram aos poucos e ficam registradas abaixo.

Feito a partir das 3 referências do dono (07/12):
1. editor automático (fundo escuro, cofre, legenda com itálico);
2. "Achado do GitHub" (fundo azul quadriculado, cartões de "troca", contador 1/9, "PRESTA ATENÇÃO", "A REGRA");
3. "O Mapa da Empresa" (painel neon, "MÓDULO 1", contadores subindo, legenda em CAIXA ALTA, "COMENTA MAPA" dourado).

## Elementos fixos (motor `automacao-ia/motor/noticia.py`)
- **Fundo:** azul de planta técnica, quadriculado e com vinheta.
- **No alto:** etiqueta da série, com letras espaçadas (ex.: "MUSE NA PRÁTICA #2", "IA DO DIA #12"); selo "Conteúdo gerado com IA" e @ do perfil.
- **Gancho nos 3 primeiros segundos:** o 1º quadro já mostra a promessa completa (título grande e amarelo) e um **loop aberto visual**, como uma lista de itens TRANCADOS que vão abrindo durante o vídeo. Há zoom de entrada no 1º segundo.
- **Cartão do passo:** rótulo espaçado em amarelo ("PEDIDO 2/5"), título branco num cartão escuro e um chip colorido com o benefício.
- **Celular** com a gravação de tela e **zoom de ênfase** no ponto que a fala explica (regra 29).
- **Bolinhas de progresso** (●●○○○) mostram quanto falta.
- **Legenda em CAIXA ALTA**, de 1 a 3 palavras, com contorno preto, palavra-chave em amarelo e um leve pulo na palavra falada.
- **"PRESTA ATENÇÃO"**, que escurece e bate na tela com tremida, no ponto mais importante.
- **Clarão** (flash) na troca de passo.
- **Pagamento do loop** no final: a lista abre inteira.
- **CTA:** "COMENTA" + a PALAVRA em dourado gigante, com brilho, e o motivo embaixo.

## Ideias para depois (dependem do dono)
- **Avatar caricatura do dono** para os momentos "PRESTA ATENÇÃO" e o CTA, como na referência 2. O dono precisa mandar uma foto do rosto. A caricatura pode ser gerada com IA, com custo de créditos e só com o ok dele.

## Melhorias (histórico)
- 07/12: versão 1 aprovada (Muse 5 pedidos).

## 07/12 — Formato BALLES aprovado pelo dono
- Video 2 de 07/12 refeito no formato tutorial escuro com a identidade do painel BALLES (motor `motor/painel.py`, B oficial da Balles Tech em `motor/marca/`). Dono: "Aí agora ficou muito bom o vídeo, muito bom o vídeo."
- Exemplo pronto: `producao/07-musica-ia/compor_painel.py`. Voz sempre a do dono (nunca a da referência).
- Falta o dono decidir se vira o padrão de todos os vídeos da rotina diária.
