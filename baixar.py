"""Baixa apenas o AppImage selecionado no catálogo local."""
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
import urllib.request

catalog = json.loads(Path(__file__).with_name("catalog.json").read_text())
if len(sys.argv) != 2 or sys.argv[1] not in catalog:
    sys.exit("Escolha um aplicativo: " + ", ".join(catalog))
app = catalog[sys.argv[1]]
name = app["appimage"]
if Path(name).name != name or not name.endswith(".AppImage"):
    sys.exit("Nome inválido")
url = f"https://github.com/rgnldo/kelowa-appimages/releases/download/{app['tag']}/{name}"
with tempfile.NamedTemporaryFile(dir=".") as tmp:
    digest = hashlib.sha256()
    with urllib.request.urlopen(url, timeout=60) as response:
        while block := response.read(1024 * 1024):
            digest.update(block)
            tmp.write(block)
    if digest.hexdigest() != app["sha256"][name]:
        sys.exit("SHA-256 incorreto. Download descartado.")
    tmp.flush()
    os.fchmod(tmp.fileno(), 0o755)
    os.link(tmp.name, name)
print(f"{name}: SHA-256 verificado.")
