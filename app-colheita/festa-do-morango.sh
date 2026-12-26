#!/usr/bin/env bash
# Simula o pico de acessos da Festa do Morango contra uma URL do Colheita.
# Uso: ./festa-do-morango.sh http://IP:8000 [requisicoes] [concorrencia]
set -euo pipefail
URL="${1:?informe a URL base, ex.: http://1.2.3.4:8000}"
TOTAL="${2:-2000}"
CONC="${3:-50}"
echo "Disparando $TOTAL requisições ($CONC simultâneas) contra $URL ..."
inicio=$(date +%s)
seq "$TOTAL" | xargs -P "$CONC" -I{} sh -c \
  "curl -s -o /dev/null -w '%{http_code}\n' -X POST -H 'Content-Type: application/json' \
   -d '{\"cliente\":\"visitante-{}\",\"produto_id\":1,\"quantidade\":1}' $URL/api/pedidos" \
  | sort | uniq -c
fim=$(date +%s)
echo "Tempo total: $((fim - inicio))s"
