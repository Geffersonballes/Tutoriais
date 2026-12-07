# Aprendizados — Negócio Peça por Peça e Automação Peça por Peça

Cada lição tem data, o que aconteceu e a mudança de processo que evita repetir. Mantido pelo `gestor-de-processos`.

| Data | Lição | Mudança de processo |
|---|---|---|
| 27/11 | O Facebook usa o 1º quadro como miniatura. O açaí saiu com "R$ 0,00". | Regra 8: o 1º quadro mostra o gancho completo e toda entrega leva capa.jpg. |
| 27/11 | O bastidores foi produzido inteiro e reprovado. | Roteiro aprovado antes de voz e render (feito na automação 01; formalizar: P2). |
| 27/11 | A prévia em 540x960 com passo 2 economiza horas antes da aprovação. | `PREVIA=1 RES=540x960` no cena.py e `compor.py previa`. |
| 28/11 | O Blender do PC (4.2 e 5) mudou o nome do EEVEE e a API de fcurves. O Blender da Steam confundiu o caminho. | O motor aceita as duas versões (`_fcurves`, try/except). Caminho fixo do 4.2 no LEIA. |
| 28/11 | Em cena com material fosco, o perfil de qualidade alta quase não aparece. O dono não viu diferença. | Para mostrar qualidade: mesa brilhante, metal, vidro e telas acesas (testes/demo_qualidade.py). |
| 28/11 | Peças 3D numa fileira horizontal não cabem no 9:16. | Montar em coluna (eixo y), com a câmera acompanhando. |
| 28/11 | O vidro transparente saiu escuro no EEVEE. | Feito 29/11: vidro sem refração (no EEVEE sem ray tracing ela escurece), só reflexo e coat. |
| 29/11 | O nome das chaves no ambiente (`PIXABAY_KEY`) era diferente do nome usado no agente (`PIXABAY_API_KEY`). | O agente aceita os dois nomes. Ao criar uma chave, registrar o nome exato no LEIA. |
| 29/11 | A 1ª versão da trava dos portões aprovou um roteiro pendente porque leu a linha inteira do status.md. | A trava lê só as colunas Data e Decisão. Toda trava nova é testada também com o modelo preenchido de verdade, não só com casos feitos à mão. |
| 29/11 | O vigia do render usou `pgrep -f "a\|b"`, que não casa (pgrep usa regex estendida), e montou uma prévia com 301 de 1126 quadros. | Vigiar pelo trecho comum do comando (`pgrep -f "cena.py -- render"`) e conferir o número de quadros antes de montar. |
| 29/11 | Texturas reaproveitadas de outro vídeo (maquininha e nota do Pix) mostravam R$ 100 num vídeo de R$ 40. | Ao copiar textura de outro vídeo, conferir valores e textos no 1º teste de quadro. |
| 30/11 | O PC parou às 03:07Z (936/1534, provável suspensão). Religado, o worker não retomou: ele só pega pedidos de `pendente/`, e o pedido ficou em `em_andamento/`. | Devolvi o pedido para `pendente/` e o PC retomou dos quadros prontos (952). Proposta P6: o worker retoma sozinho o próprio pedido de `em_andamento/` ao ligar. Lembrete ao dono: energia do PC em "nunca suspender". |
| 30/11 | Causa real das paradas do render: 4 workers no mesmo repositório disputando o `.git/FETCH_HEAD` (diagnóstico do Claude do PC). | Worker com instância única (porta 47613), leitura por `origin/<branch>` e confirmação dupla antes de largar o pedido. |
| 01/12 | Depois de formatar o PC, o worker pegava o pedido mas não conseguia confirmar: o Git novo não tinha `user.name`/`user.email`, o commit falhava calado, e a cada 20 s o worker achava que "a nuvem assumiu" e parava o Blender. A tarefa "abrir render" também não foi criada, porque `onlogon` exige administrador. | No LEIA do render: checklist de PC novo ou formatado (instalar Python, Git e Blender 4.2; `git config --global user.name/email`; rodar `instalar_automatico.bat` **como administrador**; conferir as 2 tarefas). O nome do PC agora é BALLESTECH. |
| 07/12 | No 1º dia da rotina de 3 notícias, o formato mudou 3 vezes (Plantão IA azul, tutorial escuro, BALLES) e os 3 vídeos foram refeitos. | Formato novo entra no dia seguinte, salvo pedido do dono (P11). Na refação, reaproveitar a narração: as 4 refações custaram 0 crédito. |
| 07/12 | A trava dos portões não sabia da autonomia da regra 31 e bloqueava todas as notícias, então deixou de ser usada. | Regra nova do dono que muda um portão precisa mudar a trava no mesmo dia (P10). |
| 07/12 | O saldo do ElevenLabs no plano (57 mil) estava velho: o real era 23.460, e os games dividem o mesmo saldo. | Ler o saldo (`account_get_usage`, grátis) antes de cada lote e gravar no plano com a data. |
