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

## Fase do produto
Quando o dono iniciar a fase de transformar a automação em produto, instale e use automaticamente o pacote **Superpowers** (github.com/obra/superpowers), conforme `melhorias/decisoes_do_dono.md` (25/11). Leia o pacote antes de instalar. Não use na produção diária dos vídeos.

## Render: avisar quando trocar entre o PC e a nuvem
Os renders dos vídeos vão para a fila do PC do dono (`render_fila/LEIA.md`). **Toda vez** que um vídeo sair do PC e for renderizado na nuvem (plano B: PC não pegou em 20 min, passou de 6 h em andamento ou faltam menos de 4 h para o post ou voltou com erro) — ou quando um vídeo voltar a ser feito no PC depois de outro ter ido para a nuvem — **avise o dono na hora**: notificação no celular (ferramenta PushNotification, se existir) **e** uma linha na conversa, com qual vídeo, de onde para onde, o motivo e o novo horário previsto. Vale para qualquer sessão ou conversa nova.

## Gestor de processos
Regra nova do dono ("nova regra", "padronize", "a partir de agora") → agente `gestor-de-processos`: ele registra em `docs/processos.md`, aplica onde precisa ser cumprida (CLAUDE.md, fluxo, skills, agentes), cria uma trava em `ferramentas/` quando der, e escreve no `docs/mural-de-mudancas.md`. Ele também audita as etapas, mede tempo, custo e retrabalho, e propõe melhorias. No começo de cada sessão, leia o mural e conte ao dono o que é novo.

O registro tem duas partes em `docs/processos.md`: Parte 1 (Negócio e Automação, na sessão própria) e Parte 2 (games, guerra, Metricool, Kwai, YouTube longo e render no PC, na sessão principal). Cada sessão cuida só da sua parte.

Regras fixas (dono, 29/11): nada que gaste dinheiro ou crédito sem aprovação do dono na conversa; não apagar nada sem perguntar. Antes de push que mexa em processo, rode `python3 ferramentas/conferir_mural.py`.
