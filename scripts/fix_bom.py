"""Quita el BOM UTF-8 de todos los archivos JSON de /data.
PowerShell lo añade al escribir con Out-File -Encoding UTF8.
Uso: python scripts/fix_bom.py
"""
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
fixed = 0
for f in DATA.glob("*.json"):
    content = f.read_bytes()
    if content.startswith(b'\xef\xbb\xbf'):  # BOM UTF-8
        f.write_bytes(content[3:])
        print(f"  ✓ BOM eliminado de {f.name}")
        fixed += 1
    else:
        print(f"  · {f.name} (sin BOM)")

print(f"\n{fixed} archivo(s) limpiado(s).")