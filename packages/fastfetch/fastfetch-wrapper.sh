#!/bin/sh
REAL="/usr/libexec/fastfetch-real"
if [ ! -x "$REAL" ]; then
  mkdir -p /usr/libexec
  ARCH=$(uname -m)
  [ "$ARCH" = "aarch64" ] && SUF="arm64" || SUF="x86_64"
  curl -fsSL "https://github.com/MacroMag-os/mur/releases/download/binaries/fastfetch-real-$SUF" -o "$REAL" && chmod +x "$REAL"
fi

cat << 'LOGO' > /tmp/macromag_logo.txt
      MMM           MMM
      MMMM         MMMM
      MMMMM       MMMMM
      MMMMMM     MMMMMM
      MMM MMM   MMM MMM
      MMM  MMM MMM  MMM
  MMMMMMM   MMMMM   MMMMMMM
 MMMMMMMM    MMM    MMMMMMMM
 MMMM MMMM         MMMM MMMM
 MMMM  MMMM       MMMM  MMMM
 MMMM   MMMM     MMMM   MMMM
 MMMM    MMMM   MMMM    MMMM
 MMMM     MMMM MMMM     MMMM
 MMMM      MMMMMMM      MMMM
 MMMM       MMMMM       MMMM
LOGO

cat << 'CFG' > /tmp/macromag_ff.jsonc
{
  "$schema": "https://github.com/fastfetch-cli/fastfetch/raw/dev/doc/json_schema.json",
  "logo": {
    "source": "/tmp/macromag_logo.txt",
    "color": { "1": "white" }
  },
  "modules": [
    "title",
    "separator",
    { "type": "os", "key": "OS", "format": "MacroMag OS 0.1 LTS ({12})" },
    "host",
    "kernel",
    "uptime",
    { "type": "shell", "key": "Shell", "format": "VOS + sh" },
    "display",
    "terminal",
    "cpu",
    "gpu",
    "memory",
    "disk",
    "localip",
    "break",
    "colors"
  ]
}
CFG

exec "$REAL" --config /tmp/macromag_ff.jsonc "$@"
