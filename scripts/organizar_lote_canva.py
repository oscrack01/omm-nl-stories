"""Organiza automaticamente los ZIP descargados de Canva Bulk Create (Stories 9:16) por dia y horario.

Uso:
1. Exporta desde Canva como PNG (ZIP) tus lotes en descargas_canva/:
   - 01_stories_manana_solo_texto.zip
   - 02_stories_manana_con_figura.zip
   - 03_stories_tarde_soluciones_solo_texto.zip
   - 04_stories_tarde_soluciones_con_figura.zip
   - 05_stories_pistas_3pm_30dias.zip  (opcional)
2. Ejecuta:  python scripts/organizar_lote_canva.py
3. Genera publicaciones_listas/dia_01/ con subcarpetas 01_manana_930/, 02_tarde_1500/ y 03_noche_1930/
   y un archivo stickers.txt en cada dia indicando exactamente que encuesta/pregunta colocar.
"""
import csv
import os
import re
import shutil
import zipfile

DESC_DIR = "descargas_canva"
OUT_BASE = "publicaciones_listas"
CSV_DIR = "canva_lote"

LOTES = [
    ("01_stories_manana_solo_texto.zip", "01_stories_manana_solo_texto.csv", "01_manana_930"),
    ("02_stories_manana_con_figura.zip", "02_stories_manana_con_figura.csv", "01_manana_930"),
    ("03_stories_tarde_soluciones_solo_texto.zip", "03_stories_tarde_soluciones_solo_texto.csv", "03_noche_1930"),
    ("04_stories_tarde_soluciones_con_figura.zip", "04_stories_tarde_soluciones_con_figura.csv", "03_noche_1930"),
    ("05_stories_pistas_3pm_30dias.zip", "05_stories_pistas_3pm_30dias.csv", "02_pista_1500"),
]


def natural_key(name):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", name)]


def main():
    if not os.path.isdir(DESC_DIR):
        os.makedirs(DESC_DIR, exist_ok=True)
        print(f"Coloca los ZIP exportados de Canva dentro de '{DESC_DIR}/' y vuelve a ejecutar.")
        return

    cal = {}
    with open(os.path.join(CSV_DIR, "07_calendario_stories_30dias.csv"), encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            cal[int(row["dia"])] = row

    total = 0
    for zip_name, csv_name, sub in LOTES:
        zp = os.path.join(DESC_DIR, zip_name)
        if not os.path.exists(zp):
            print(f"[OMITIDO] No encontrado: {zp}")
            continue
        with open(os.path.join(CSV_DIR, csv_name), encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f))
        with zipfile.ZipFile(zp, "r") as zf:
            pngs = sorted([n for n in zf.namelist() if n.lower().endswith(".png")], key=natural_key)
            for img_name, row in zip(pngs, rows):
                dia = int(row.get("dia_num") or row["id"].split("-")[1])
                dest_dir = os.path.join(OUT_BASE, f"dia_{dia:02d}", sub)
                os.makedirs(dest_dir, exist_ok=True)
                rid = row["id"]
                prefix = "01_Calentamiento_" if rid.endswith("-F") else ("02_Reto_" if rid.endswith("-R") else "01_Pista_")
                dest = os.path.join(dest_dir, f"{prefix}{rid}.png")
                with zf.open(img_name) as src, open(dest, "wb") as dst:
                    shutil.copyfileobj(src, dst)
                total += 1

    for dia, row in cal.items():
        day_dir = os.path.join(OUT_BASE, f"dia_{dia:02d}")
        if os.path.isdir(day_dir):
            txt = (
                f"=== DÍA {dia:02d} · GUÍA DE STICKERS DE INSTAGRAM ===\n\n"
                f"9:30 AM · Story 1 (Calentamiento): {row['sticker_930_1']}\n"
                f"9:30 AM · Story 2 (Reto)         : {row['sticker_930_2']}\n"
                f"3:00 PM · Story Intermedia       : {row['story_1500_intermedia']}\n"
                f"          Sticker 3:00 PM        : {row['sticker_1500']}\n"
                f"7:30 PM · Story 4 (Solución Reto): {row['sticker_1930_2']}\n"
            )
            with open(os.path.join(day_dir, "stickers_y_horarios.txt"), "w", encoding="utf-8") as sf:
                sf.write(txt)

    print(f"OK: {total} historias organizadas en '{OUT_BASE}/'.")


if __name__ == "__main__":
    main()
