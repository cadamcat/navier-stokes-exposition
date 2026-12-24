#!/usr/bin/env bash
# Run the exact checks, rebuild the article PDF, restore the narration, or rebuild the film. See README.md for the requirements.
# verify-unforced repeats the checks of article/evidence/unforced that need the sources of the unforced claim.
set -euo pipefail
cd "$(dirname "$0")"
LEAN_REPO=https://github.com/openai/NavierStokesAndEuler.git
LEAN_COMMIT=f9e8bc5b38b6e212696e8a30e3e91517af887bbd
case "${1:-}" in
  verify)
    # the source audit and the article check read the pinned Lean source without rebuilding it
    if [ ! -d refs/NavierStokesAndEuler ]; then
      git clone --quiet "$LEAN_REPO" refs/NavierStokesAndEuler
      git -C refs/NavierStokesAndEuler checkout --quiet "$LEAN_COMMIT"
    fi
    test "$(git -C refs/NavierStokesAndEuler rev-parse HEAD)" = "$LEAN_COMMIT"
    # the evidence scripts run in a scratch copy of the article's evidence package, as its README describes
    # (check_identities.py rewrites verify/environment.json); their outputs must equal the released ones
    tmp="$(mktemp -d)"; cp -R article/evidence/. "$tmp/"; ln -s "$PWD/refs/NavierStokesAndEuler" "$tmp/refs/NavierStokesAndEuler"
    (cd "$tmp" && "${PYTHON:-python3}" verify/check_identities.py > identities.json)
    cmp "$tmp/identities.json" verify/identities.json && echo "exact calculations: output identical to verify/identities.json"
    (cd "$tmp" && "${PYTHON:-python3}" verify/source_audit.py --self-test && "${PYTHON:-python3}" verify/source_audit.py > source-audit.json)
    "${PYTHON:-python3}" -c 'import json,sys; a=json.load(open(sys.argv[1])); b=json.load(open(sys.argv[2])); sys.exit(0 if a==b else 1)' "$tmp/source-audit.json" verify/source-audit.json && echo "source audit: output identical to verify/source-audit.json"
    rm -r "${tmp:?}"
    "${PYTHON:-python3}" verify/check_article.py ;;
  verify-unforced)
    AB_REPO=https://github.com/tristanbuckmaster/navier-stokes.git AB_COMMIT=ad53419de079eb8f95f60313473374624a348546
    MATHDB_REPO=https://github.com/mathdb-lean/problems.git
    [ -d refs/alpoge-buckmaster ] || git clone --quiet "$AB_REPO" refs/alpoge-buckmaster
    git -C refs/alpoge-buckmaster checkout --quiet "$AB_COMMIT"
    [ -d refs/mathdb-problems ] || git clone --quiet "$MATHDB_REPO" refs/mathdb-problems
    export PYTHONDONTWRITEBYTECODE=1
    U=article/evidence/unforced; tmp="$(mktemp -d)"
    "${PYTHON:-python3}" "$U/check_selfsimilar.py" --self-test
    "${PYTHON:-python3}" "$U/check_selfsimilar.py" > "$tmp/selfsimilar.json"
    cmp "$tmp/selfsimilar.json" "$U/selfsimilar.json" && echo "exact calculations: output identical to $U/selfsimilar.json"
    "${PYTHON:-python3}" "$U/audit_package.py" --self-test
    "${PYTHON:-python3}" "$U/audit_package.py" refs/alpoge-buckmaster > "$tmp/package-audit.json"
    cmp "$tmp/package-audit.json" "$U/package-audit.json" && echo "source audit: output identical to $U/package-audit.json"
    "${PYTHON:-python3}" "$U/make_bridge.py" refs/alpoge-buckmaster refs/mathdb-problems > "$tmp/UnforcedStatements.lean"
    "${PYTHON:-python3}" -c 'import hashlib,json,sys; sys.exit(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest() != json.load(open(sys.argv[2]))["assembled_file_sha256"])' \
      "$tmp/UnforcedStatements.lean" "$U/bridge-check.json" && echo "statement bridge: assembled file has the recorded SHA-256"
    mv "$tmp/UnforcedStatements.lean" refs/UnforcedStatements.lean; rm -r "${tmp:?}"
    echo "to check it in Lean: lake env lean refs/UnforcedStatements.lean, in a project with Mathlib" ;;
  article)
    NODE_MODULES="${NODE_MODULES:-$PWD/studio/node_modules}" article/build.sh ;;
  narration)
    # the narration as released: navier-stokes-exposition-narration.flac from the release assets
    "${PYTHON:-python3}" film/tools/narration_flac.py unpack "${2:-navier-stokes-exposition-narration.flac}" ;;
  film)
    (cd film && "${PYTHON:-python3}" tools/assemble.py) ;;
  *)
    echo "usage: ./build.sh verify | verify-unforced | article | narration [FLAC] | film" >&2
    exit 2 ;;
esac
