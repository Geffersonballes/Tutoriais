# Instruções para o Claude

## Área de Trabalho do OneDrive

O dono deste repositório autoriza o Claude, em qualquer sessão, a **ler e gravar**
arquivos em toda a pasta **Área de Trabalho** do OneDrive, incluindo todas as
subpastas (por exemplo, `Editor de vídeo`, onde ficam os vídeos da Balistec).

- Caminho no OneDrive: `Área de Trabalho`
- URI (conector Microsoft 365): `file:///49EB6D02466CAE02/49EB6D02466CAE02!7418`
- Subpasta de vídeos da Balistec: `Área de Trabalho/Editor de vídeo`
  (`file:///49EB6D02466CAE02/49EB6D02466CAE02!sec55428fef2f418bb77ff9f4718171f9`)

Acesse pelo conector **Microsoft 365** (`read_resource` para listar/ler,
`sharepoint_upload_file` / `sharepoint_update_file` para gravar).

Excluir arquivos (`sharepoint_delete_item`) **não** está pré-autorizado:
confirme com o usuário antes.

## Robô de promoções (`robo-promocoes/`)

Vai virar um produto para vender a outras contas. A cada passo ou descoberta
(tela diferente, erro, ajuste), registre o aprendizado e o status em
`robo-promocoes/MANUAL-DE-REPLICACAO.md` e faça commit, para que montar o
próximo cliente seja só seguir a receita.

## Gestor de processos (robô de promoções)

Regra nova do dono ("nova regra", "padronize", "a partir de agora") → agente `gestor-de-processos`. Ele registra a regra em
`robo-promocoes/docs/processos.md` e a aplica onde precisa ser cumprida (CLAUDE.md, manual, agentes `promo-*`, código do
robô). Quando der, cria uma trava em `robo-promocoes/ferramentas/`. Também escreve no
`robo-promocoes/docs/mural-de-mudancas.md`, audita as etapas, mede tempo, custo e retrabalho, e propõe melhorias. Antes de
commitar uma mudança de processo, rode `python3 robo-promocoes/ferramentas/conferir_tudo.py --staged`. No começo de cada
sessão, leia o mural e conte ao dono o que é novo. Antes de criar texto, arte, vídeo ou página da marca, leia
`robo-promocoes/docs/guia-da-marca.md`. Cada sessão (principal, Instagram, Landing) atualiza a própria seção do
`robo-promocoes/STATUS.md` no mesmo commit da entrega.
