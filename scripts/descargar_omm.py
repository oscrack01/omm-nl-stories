"""Descarga los materiales introductorios oficiales de ommenlinea.org."""
import os
import urllib.request
import ssl

BASE = "https://www.ommenlinea.org"
OUT_DIR = "fuentes_omm"
os.makedirs(OUT_DIR, exist_ok=True)

FILES = {
    # Canguro Matematico - Nivel Escolar (3o-4o / 5o primaria, muy amigable)
    "escolar18.pdf": "/wp-content/uploads/practica/canguro/escolar18.pdf",
    "escsol18.pdf": "/wp-content/uploads/practica/canguro/escsol18.pdf",
    "escolar17.pdf": "/wp-content/uploads/practica/canguro/escolar17.pdf",
    "escsol17.pdf": "/wp-content/uploads/practica/canguro/escsol17.pdf",
    "escolar16.pdf": "/wp-content/uploads/practica/canguro/escolar16.pdf",
    "escsol16.pdf": "/wp-content/uploads/practica/canguro/escsol16.pdf",
    # Canguro Matematico - Nivel Benjamin (5o-6o primaria / 1o sec)
    "benjamin18.pdf": "/wp-content/uploads/practica/canguro/benjamin18.pdf",
    "bensol18.pdf": "/wp-content/uploads/practica/canguro/bensol18.pdf",
    "benjamin17.pdf": "/wp-content/uploads/practica/canguro/benjamin17.pdf",
    "bensol17.pdf": "/wp-content/uploads/practica/canguro/bensol17.pdf",
    "benjamin16.pdf": "/wp-content/uploads/practica/canguro/benjamin16.pdf",
    "bensol16.pdf": "/wp-content/uploads/practica/canguro/bensol16.pdf",
    "benjamin15.pdf": "/wp-content/uploads/practica/canguro/benjamin15.pdf",
    "bensol15.pdf": "/wp-content/uploads/practica/canguro/bensol15.pdf",
    # Examenes eliminatorios OMM (introductorio secundaria/prepa)
    "olimpico16.pdf": "/wp-content/uploads/practica/eliminatorios/olimpico16.pdf",
    "olimpsol16.pdf": "/wp-content/uploads/practica/eliminatorios/olimpsol16.pdf",
    "olimpico15.pdf": "/wp-content/uploads/practica/eliminatorios/olimpico15.pdf",
    "olimpsol15.pdf": "/wp-content/uploads/practica/eliminatorios/olimpsol15.pdf",
    "olimpico14.pdf": "/wp-content/uploads/practica/eliminatorios/olimpico14.pdf",
    "olimpsol14.pdf": "/wp-content/uploads/practica/eliminatorios/olimpsol14.pdf",
    # Pagina de folletos introductorios (referencia)
    "folletos_introductorios.html": "/publicaciones/folletos-introductorios/",
}

headers = {"User-Agent": "Mozilla/5.0 (OMM-NL Educational Content Pipeline)"}
ctx = ssl.create_default_context()

ok, fail = 0, 0
for fname, path in FILES.items():
    dest = os.path.join(OUT_DIR, fname)
    if os.path.exists(dest) and os.path.getsize(dest) > 1000:
        print(f"[SKIP] {fname} ({os.path.getsize(dest)} bytes)")
        ok += 1
        continue
    url = BASE + path
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=20, context=ctx) as resp:
            data = resp.read()
        with open(dest, "wb") as f:
            f.write(data)
        print(f"[OK]   {fname} ({len(data)} bytes)")
        ok += 1
    except Exception as e:
        print(f"[ERR]  {fname}: {e}")
        fail += 1

print(f"\nResumen: {ok} descargados, {fail} errores.")
