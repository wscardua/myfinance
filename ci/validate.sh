#!/usr/bin/env bash
set -euo pipefail
for script in ci/*.sh; do bash -n "$script"; done
if [[ -d docs ]]; then
  python3 ci/check_docs.py
  python3 -B tools/harness.py validate
  python3 -B tools/test_harness.py
fi
bash ci/test-release.sh
if [[ -f ci/application.mk ]]; then
  make -f ci/application.mk test test-migrations
elif [[ -d backend || -d apps/admin || -d contracts ]]; then
  echo 'Falta ci/application.mk para testar os componentes presentes.' >&2
  exit 1
else
  echo 'Sem aplicação no checkout. Apenas a infraestrutura de CI foi testada.'
fi
