#!/bin/bash
# Einmalig (oder wenn es ersetzt werden muss): eigenes Zertifikat „Vorleser Code Signing“ für die Mac-App erzeugen.
# Selbst erstellt, kein Apple-Konto – Gatekeeper warnt bei der Erstinstallation wie bisher. Es sorgt nur dafür, dass
# die Signatur über Updates gleich bleibt und macOS die Erlaubnis „Bedienungshilfen“ behält (DECISIONS 29.11.2026).
#   - Zertifikat + privater Schlüssel (.p12) → GitHub-Secrets MAC_SIGN_P12 (base64) + MAC_SIGN_PASSWORD (Repo vorleser)
#   - Sicherung auf dem Homeserver (~/vorleser-signing/, nur für simon lesbar, kommt ins nächtliche Backup)
#   - in den Anmelde-Schlüsselbund dieses Macs → lokale Builds (make_dmg.sh) signieren genauso
# Achtung: Ein NEUES Zertifikat heißt, dass alle Nutzer die Erlaubnis nach dem nächsten Update einmal neu geben müssen.
set -euo pipefail
cd "$(dirname "$0")/.."
CN="Vorleser Code Signing"
OPENSSL=/usr/bin/openssl          # LibreSSL von macOS: dessen .p12 liest der Schlüsselbund (OpenSSL 3+ nur mit -legacy)

if security find-identity -p codesigning 2>/dev/null | grep -q "\"$CN\""; then
  read -r -p "Im Schlüsselbund gibt es schon „$CN“. Wirklich ein neues erzeugen? (ja/nein) " a
  [ "$a" = "ja" ] || { echo "Abgebrochen."; exit 1; }
fi

TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT; chmod 700 "$TMP"
umask 077
cat > "$TMP/c.cnf" <<EOF
[req]
distinguished_name=dn
x509_extensions=ext
prompt=no
[dn]
CN=$CN
[ext]
basicConstraints=critical,CA:false
keyUsage=critical,digitalSignature
extendedKeyUsage=critical,codeSigning
subjectKeyIdentifier=hash
EOF
"$OPENSSL" req -x509 -newkey rsa:3072 -nodes -keyout "$TMP/key.pem" -out "$TMP/cert.pem" -days 7300 \
  -config "$TMP/c.cnf" 2>/dev/null
PW=$("$OPENSSL" rand -hex 24)
"$OPENSSL" pkcs12 -export -inkey "$TMP/key.pem" -in "$TMP/cert.pem" -name "$CN" -out "$TMP/sign.p12" -passout "pass:$PW"
SHA1=$("$OPENSSL" x509 -in "$TMP/cert.pem" -noout -fingerprint -sha1 | cut -d= -f2 | tr -d :)

base64 < "$TMP/sign.p12" | tr -d '\n' | gh secret set MAC_SIGN_P12 -R SimonSchneZzer/vorleser
printf '%s' "$PW" | gh secret set MAC_SIGN_PASSWORD -R SimonSchneZzer/vorleser
echo "✓ GitHub-Secrets MAC_SIGN_P12 + MAC_SIGN_PASSWORD gesetzt"

ssh -o HostName=192.168.8.50 homeserver 'umask 077; mkdir -p ~/vorleser-signing && cat > ~/vorleser-signing/mac-sign.p12' < "$TMP/sign.p12"
printf '%s\n' "$PW" | ssh -o HostName=192.168.8.50 homeserver 'umask 077; cat > ~/vorleser-signing/mac-sign.password'
# README nur in ASCII (Anführungszeichen/Umlaute über ssh + printf gingen beim ersten Lauf verloren, 29.11.2026)
ssh -o HostName=192.168.8.50 homeserver "printf '%s\n' '' 'mac-sign.p12 + mac-sign.password: Zertifikat Vorleser Code Signing fuer die Mac-App (= GitHub-Secrets MAC_SIGN_P12 base64 / MAC_SIGN_PASSWORD).' 'SHA-1: $SHA1 - neu erzeugen heisst: alle geben die Erlaubnis Bedienungshilfen einmal neu.' >> ~/vorleser-signing/README.txt; chmod 600 ~/vorleser-signing/*"
echo "✓ Sicherung auf dem Homeserver (~/vorleser-signing/)"

security import "$TMP/sign.p12" -k "$HOME/Library/Keychains/login.keychain-db" -P "$PW" -T /usr/bin/codesign >/dev/null
echo "✓ Im Anmelde-Schlüsselbund – lokale Builds signieren damit (SHA-1 $SHA1)"
echo "Fertig. Wirkt ab dem nächsten Release; danach die Erlaubnis einmal neu geben, dann bleibt sie."
