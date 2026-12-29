#!/usr/bin/env bash
set -euo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export TRACE="$tmp/trace"
printf abc >"$tmp/package"
hash=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
cat >"$tmp/driver" <<'DRIVER'
#!/usr/bin/env bash
printf '%s ' "$1" >>"$TRACE"
case "$1" in
  health) [[ $CASE == ok ]] || grep -q 'rollback ' "$TRACE" ;;
  rollback-compatible) [[ $CASE == safe ]] ;;
  migrate) [[ $CASE != migration ]] ;;
esac
DRIVER
chmod +x "$tmp/driver"
check() {
  : >"$TRACE"
  rc=0
  CASE="$1" bash ci/release.sh "$tmp/package" "${4:-$hash}" "$tmp/driver" >"$tmp/log" 2>&1 || rc=$?
  if [[ $rc != "$2" || $(cat "$TRACE") != "$3" ]]; then
    cat "$TRACE" "$tmp/log" >&2
    exit 1
  fi
  echo "OK $1"
}
check ok 0 'preflight stage migrate activate health '
check safe 1 'preflight stage migrate activate health rollback-compatible rollback health '
check unsafe 1 'preflight stage migrate activate health rollback-compatible suspend '
check migration 1 'preflight stage migrate '
check corrupt 2 '' "0${hash:1}"
