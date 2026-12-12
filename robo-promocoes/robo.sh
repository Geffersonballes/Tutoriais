#!/usr/bin/env bash
# Atalho único do robô na VPS (proposta P1 do gestor de processos).
# Uso:  ./robo.sh <comando>
#   atualizar      baixa a versão nova, remonta e reinicia o robô (mostra o log)
#   status         containers, WhatsApp conectado e últimas linhas do log
#   logs           acompanha o log ao vivo (Ctrl+C para sair)
#   fila           mostra o que a planilha postaria hoje (não envia)
#   postar         posta 1 oferta de verdade agora
#   teste          busca na Shopee e só mostra (não envia)
#   enviar-teste   manda 1 mensagem de TESTE ao grupo
#   painel         atualiza agora os números do painel (painel.ballestech.com.br/lay/)
#   relatorio      manda agora o relatório diário para o WhatsApp do dono
#   grupos         lista os grupos do número do robô
#   diagnostico    testa a API da Shopee por partes (mostra o que ela rejeita)
#   convite        mostra o link de convite ATUAL do grupo (use se o convite for redefinido)
#   lojas          cadastra lojas favoritas: ./robo.sh lojas medicube "glory of seoul" (--nome X <link>; --remover X)
#   redes          lojas da Awin: ./robo.sh redes | redes liberar Clovis | redes bloquear Carraro (regra 41)
#   lomadee        diagnóstico da Lomadee (não mostra a chave); "lomadee varrer" = catálogo por marca agora
#   cupons         mostra os cupons da Awin (lojas liberadas) e da Lomadee e o exemplo do post (não envia)
#   repetidos      mostra os posts repetidos ou parecidos das últimas 48 h
#   minerar        ranqueia ~120 palavras-chave pelo que mais vende na Shopee e sugere a lista (não posta)
#   boasvindas     manda a prévia da boas-vindas só para o WhatsApp do dono
#   conectar       mostra o QR Code para conectar o chip
#   trocar-numero  desconecta o número atual e mostra o QR para o novo
#   chaves-shopee  pede o AppID e a Senha da Shopee e grava no .env (a senha não aparece)
set -uo pipefail
cd "$(dirname "$(readlink -f "$0")")" || exit 1
R=(docker compose run --rm robo python -m robo)
case "${1:-ajuda}" in
  atualizar)     git pull --no-edit && docker compose build robo && docker compose up -d robo && sleep 3 && docker compose logs --tail 15 robo ;;
  status)        docker compose ps; KEY=$(grep '^EVOLUTION_API_KEY=' .env | cut -d= -f2-)
                 echo -n "WhatsApp: "; curl -s localhost:8080/instance/connectionState/robo -H "apikey: $KEY"; echo
                 docker compose logs --tail 10 robo ;;
  logs)          docker compose logs -f --tail 30 robo ;;
  fila)          "${R[@]}" fila ;;
  postar)        "${R[@]}" postar-agora ;;
  teste)         "${R[@]}" teste --quantidade 3 ;;
  enviar-teste)  "${R[@]}" enviar-teste ;;
  painel)        "${R[@]}" painel ;;
  relatorio)     "${R[@]}" relatorio ;;
  grupos)        "${R[@]}" grupos ;;
  diagnostico)   "${R[@]}" diagnostico-shopee ;;
  convite)       "${R[@]}" convite ;;
  lojas)         shift; "${R[@]}" lojas "$@" ;;
  redes)         shift; "${R[@]}" redes "$@" ;;
  lomadee)       "${R[@]}" lomadee "${@:2}" ;;
  cupons)        "${R[@]}" cupons ;;
  repetidos)     "${R[@]}" repetidos ;;
  minerar)       "${R[@]}" minerar ;;
  boasvindas)    "${R[@]}" boasvindas-previa ;;
  conectar)      bash conectar-whatsapp.sh ;;
  trocar-numero) bash conectar-whatsapp.sh --trocar ;;
  chaves-shopee) read -p "AppID: " A && read -s -p "Senha: " S && echo && \
                 sed -i "s|^SHOPEE_APP_ID=.*|SHOPEE_APP_ID=$A|; s|^SHOPEE_SECRET=.*|SHOPEE_SECRET=$S|" .env && unset A S && \
                 echo "Chaves gravadas. Agora rode: ./robo.sh teste" ;;
  *)             sed -n '2,24p' "$0" ;;
esac
