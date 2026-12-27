#!/usr/bin/env bash
# Compare Lucent with an Omarchy release and report upstream drift:
#   - official icons (icons/papercraft, icons/arcade) missing from icons/lucent or icons/lucent-glass
#   - shell.toml.tpl sections/keys that Lucent's section overrides would drop
#   - new default/themed/*.tpl templates Lucent does not ship
#   - Omarchy CLI helpers used by install.sh, uninstall.sh, install-boot.sh,
#     app/lucent-settings and app/lucent-auto-theme that no longer exist
#   - splash/login files the boot emblem relies on
#
# Usage:
#   scripts/check-upstream.sh [--ref latest|vX.Y.Z] [--omarchy-dir DIR] [--report FILE]
#
# Without --omarchy-dir the script shallow-clones https://github.com/basecamp/omarchy.
# "latest" resolves the newest v* tag. Exit status: 0 no drift, 1 drift found, 2 error.
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REF="latest"
SRC=""
REPORT=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --ref) REF="$2"; shift 2 ;;
    --omarchy-dir) SRC="$2"; shift 2 ;;
    --report) REPORT="$2"; shift 2 ;;
    -h|--help) sed -n '2,14p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) echo "Unknown option: $1" >&2; exit 2 ;;
  esac
done

TMP=""
cleanup() { if [[ -n $TMP ]]; then rm -rf "$TMP"; fi; return 0; }
trap cleanup EXIT

if [[ -z $SRC ]]; then
  TMP="$(mktemp -d)"
  if [[ $REF == "latest" ]]; then
    REF="$(git ls-remote --tags --refs https://github.com/basecamp/omarchy 'v*' | awk -F/ '{print $NF}' | sort -V | tail -n 1)"
    [[ -n $REF ]] || { echo "Could not resolve the latest Omarchy tag" >&2; exit 2; }
  fi
  git clone --quiet --depth 1 --branch "$REF" https://github.com/basecamp/omarchy "$TMP/omarchy"
  SRC="$TMP/omarchy"
else
  REF="$REF (local $SRC)"
fi

OUT="$(mktemp)"
DRIFT=0
note() { printf '%s\n' "$*" >>"$OUT"; }
drift() { DRIFT=1; note "$*"; }

note "# Lucent upstream drift report"
note ""
note "Compared against Omarchy: $REF"
note ""

# 1. Icons
note "## Icons"
icon_names() { find "$1" -maxdepth 1 -type f \( -name '*.svg' -o -name '*.svg.tpl' \) -printf '%f\n' 2>/dev/null | sed -E 's/\.svg(\.tpl)?$//' | sort -u; }
official="$( { [[ -d $SRC/icons/papercraft ]] && icon_names "$SRC/icons/papercraft"; [[ -d $SRC/icons/arcade ]] && icon_names "$SRC/icons/arcade"; } | sort -u)"
for set in lucent lucent-glass; do
  ours="$(icon_names "$HERE/icons/$set")"
  missing="$(comm -23 <(printf '%s\n' "$official") <(printf '%s\n' "$ours") | sed '/^$/d')"
  if [[ -n $missing ]]; then
    drift "- icons/$set is missing $(wc -l <<<"$missing") official icon(s):"
    sed 's/^/    - /' <<<"$missing" >>"$OUT"
  else
    note "- icons/$set covers all $(wc -l <<<"$official") official icon names"
  fi
done
note ""

# 2. shell.toml.tpl
note "## Shell template"
TPL="$SRC/default/themed/shell.toml.tpl"
if [[ -f $TPL ]]; then
  if ! python3 - "$TPL" "$HERE" >>"$OUT" <<'PY'
import os, re, sys
tpl_path, repo = sys.argv[1], sys.argv[2]
sec_re = re.compile(r"^\s*\[([A-Za-z0-9_-]+)\]")
key_re = re.compile(r"^\s*([A-Za-z0-9_-]+)\s*=")
def parse(path):
    out, cur = {}, None
    for line in open(path, encoding="utf-8"):
        m = sec_re.match(line)
        if m:
            cur = m.group(1); out.setdefault(cur, set()); continue
        k = key_re.match(line)
        if cur and k:
            out[cur].add(k.group(1))
    return out
tpl = parse(tpl_path)
bad = False
for theme in ("lucent-dark", "lucent-light"):
    tdir = os.path.join(repo, "themes", theme)
    if os.path.isfile(os.path.join(tdir, "shell.toml")):
        print(f"- {theme}: ships a full shell.toml, which hides keys added upstream later"); bad = True
    for section, keys in tpl.items():
        f = os.path.join(tdir, f"shell.{section}.toml")
        if not os.path.isfile(f):
            continue
        # Override files may omit the [section] header (the filename decides it).
        text = open(f, encoding="utf-8").read()
        if not sec_re.search(text) and not any(sec_re.match(l) for l in text.splitlines()):
            text = f"[{section}]\n" + text
        tmp = f + ".check"
        have = set(k.group(1) for k in (key_re.match(l) for l in text.splitlines()) if k)
        missing = sorted(keys - have)
        if missing:
            print(f"- {theme}: shell.{section}.toml lacks upstream key(s): {', '.join(missing)} (re-run scripts/sync-shell-toml.py)")
            bad = True
    for f in sorted(os.listdir(tdir)):
        m = re.match(r"shell\.([A-Za-z0-9_-]+)\.toml$", f)
        if m and m.group(1) not in tpl:
            print(f"- {theme}: {f} targets a section no longer in shell.toml.tpl")
            bad = True
    plain = sorted(s for s in tpl if not os.path.isfile(os.path.join(tdir, f"shell.{s}.toml")))
    print(f"- {theme}: {len(plain)} section(s) come straight from the upstream template: {', '.join(plain) or 'none'}")
sys.exit(1 if bad else 0)
PY
  then
    DRIFT=1
  fi
else
  drift "- default/themed/shell.toml.tpl not found upstream"
fi
note ""

# 3. Theme templates
note "## Theme templates"
new_tpl=()
for tpl in "$SRC"/default/themed/*.tpl; do
  name="$(basename "$tpl" .tpl)"
  [[ $name == shell.toml ]] && continue
  if [[ ! -f $HERE/themes/lucent-dark/$name && ! -f $HERE/themes/lucent-light/$name ]]; then
    new_tpl+=("$name")
  fi
done
if (( ${#new_tpl[@]} )); then
  note "- Lucent does not ship these templates; Omarchy generates them from colors.toml: ${new_tpl[*]}"
else
  note "- every default/themed template is either shipped by Lucent or generated from colors.toml"
fi
note ""

# 4. CLI helpers
note "## CLI helpers"
helpers="$(grep -ohE '\bomarchy-[a-z0-9-]+' "$HERE/install.sh" "$HERE/uninstall.sh" "$HERE/install-boot.sh" "$HERE/app/lucent-settings" "$HERE/app/lucent-auto-theme" "$HERE/app/lucent-shortcuts.lua" | sort -u)"
missing_helpers=()
for h in $helpers; do
  [[ -e $SRC/bin/$h ]] || missing_helpers+=("$h")
done
if (( ${#missing_helpers[@]} )); then
  drift "- helpers no longer in upstream bin/: ${missing_helpers[*]}"
else
  note "- all $(wc -w <<<"$helpers") Omarchy helpers Lucent calls still exist"
fi
note ""

# 5. Boot splash & login
note "## Boot splash & login screen"
for f in default/splash/ui/Logo.qml default/splash/ui/Splash.qml default/splash/ui/greeter.qml bin/omarchy-update-boot-splash bin/omarchy-theme-set-splash; do
  if [[ -e $SRC/$f ]]; then
    note "- present: $f"
  else
    drift "- missing upstream: $f (boot emblem installer may need updating)"
  fi
done
if [[ -f $SRC/default/splash/ui/Logo.qml ]] && ! grep -q 'property color color' "$SRC/default/splash/ui/Logo.qml"; then
  drift "- Logo.qml no longer declares 'property color color'; check boot/splash/Logo.qml"
fi
note ""

if (( DRIFT )); then
  note "Result: drift found."
else
  note "Result: no drift found."
fi

cat "$OUT"
if [[ -n $REPORT ]]; then
  cp "$OUT" "$REPORT"
fi
rm -f "$OUT"
exit "$DRIFT"
