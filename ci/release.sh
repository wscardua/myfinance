#!/usr/bin/env bash
# Executado na máquina de destino, sob bloqueio exclusivo do agente.
set -euo pipefail
bundle=${1:?Informe o pacote}
digest=${2:?Informe o SHA-256}
driver=${3:-/opt/myfinance/bin/application}
[[ $digest =~ ^[a-f0-9]{64}$ && -x $driver && -f $bundle ]] || exit 2
actual=$(python3 - "$bundle" <<'PY'
import hashlib, sys
with open(sys.argv[1], 'rb') as stream:
    print(hashlib.file_digest(stream, 'sha256').hexdigest())
PY
)
[[ $actual == "$digest" ]] || { echo 'Pacote divergente' >&2; exit 2; }
"$driver" preflight "$bundle"
"$driver" stage "$bundle"
"$driver" migrate
if "$driver" activate && "$driver" health; then
  echo 'Versão validada'
  exit 0
fi
echo 'Falha ao ativar ou verificar a versão' >&2
if "$driver" rollback-compatible; then
  "$driver" rollback
  "$driver" health
  echo 'Versão anterior recuperada' >&2
else
  "$driver" suspend
  echo 'Operação suspensa. Requer correção validada.' >&2
fi
exit 1
