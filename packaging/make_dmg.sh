#!/bin/bash
# dist/Vorleser.app → dist/Vorleser-<Version>-mac.dmg (mit Verknüpfung zu „Programme“ zum Hineinziehen)
set -euo pipefail
cd "$(dirname "$0")/.."
VERSION="$(cat VERSION)"
APP="dist/Vorleser.app"
OUT="dist/Vorleser-${VERSION}-mac.dmg"
[ -d "$APP" ] || { echo "$APP fehlt – erst PyInstaller laufen lassen"; exit 1; }

# Signatur über das ganze Paket (nötig, damit es auf Apple-Chips startet). Mit dem eigenen Zertifikat „Vorleser Code
# Signing“ (selbst erstellt, kein Apple-Konto; packaging/neuer_mac_zertifikat.sh) bleibt die Anforderung der App über
# Updates gleich → macOS behält die Erlaubnis „Bedienungshilfen“. Ad hoc hing sie an der Prüfsumme jedes Builds und
# galt nach jedem Update nicht mehr (Simon, 29.11.2026). Ohne Zertifikat (lokal/Fork) weiter ad hoc;
# VORLESER_SIGN_REQUIRED=1 (Release) bricht dann ab. MAC_SIGN_KEYCHAIN: Schlüsselbund aus dem Workflow.
CERT="Vorleser Code Signing"
KC_ARGS=(); [ -n "${MAC_SIGN_KEYCHAIN:-}" ] && KC_ARGS=(--keychain "$MAC_SIGN_KEYCHAIN")
ID="$(security find-identity -p codesigning ${MAC_SIGN_KEYCHAIN:+"$MAC_SIGN_KEYCHAIN"} 2>/dev/null \
      | awk -v c="\"$CERT\"" 'index($0, c) {print $2; exit}')"
if [ -n "$ID" ]; then
  codesign --force --deep --timestamp=none ${KC_ARGS[@]+"${KC_ARGS[@]}"} --sign "$ID" "$APP"
  codesign -dr - "$APP" 2>&1 | grep -q 'certificate leaf' || { echo "Signatur ohne festes Zertifikat"; exit 1; }
  echo "Signiert mit „${CERT}“"
elif [ "${VORLESER_SIGN_REQUIRED:-}" = "1" ]; then
  echo "::error::Zertifikat „${CERT}“ fehlt (Secrets MAC_SIGN_P12/MAC_SIGN_PASSWORD)"; exit 1
else
  codesign --force --deep --sign - "$APP"
  echo "Ad hoc signiert (kein Zertifikat „${CERT}“ gefunden)"
fi
codesign --verify --deep --strict "$APP"

STAGE="$(mktemp -d)"
cp -R "$APP" "$STAGE/"
ln -s /Applications "$STAGE/Programme"
rm -f "$OUT"
hdiutil create -volname "Vorleser" -srcfolder "$STAGE" -ov -format UDZO -fs HFS+ "$OUT" >/dev/null
rm -rf "$STAGE"
echo "Fertig: $OUT ($(du -h "$OUT" | cut -f1))"
