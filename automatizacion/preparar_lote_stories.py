"""Prepara las 152 Stories del proyecto unico de Canva y genera:
  - automatizacion/slides_jpg/*.jpg (JPEG sRGB 1080x1920 listo para Instagram Graph API)
  - automatizacion/schedule_30_dias.csv (calendario completo con URLs publicas .jpg)
  - automatizacion/auto_respuestas_dm.json (hints limpios por fecha para DM opcional)

Uso recomendado (usando las imagenes ya descargadas en automatizacion/slides/):
  python automatizacion/preparar_lote_stories.py --inicio 2026-12-20 --base-url https://TU-USUARIO.github.io/TU-REPO/automatizacion/slides_jpg

Si vuelves a exportar un ZIP desde Canva:
  python automatizacion/preparar_lote_stories.py --zip descargas_canva/OMMNL_30_Dias_152_Stories.zip --inicio 2026-12-20 --base-url https://TU-USUARIO.github.io/TU-REPO/automatizacion/slides_jpg
"""
import argparse
import csv
import datetime as dt
import json
import os
import re
import shutil
import zipfile
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
ROOT_DIR = BASE_DIR.parent


def natural_key(name: str):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", name)]


def convert_pngs_to_srgb_jpg(png_dir: Path, jpg_dir: Path, orden: list):
    from PIL import Image, ImageCms

    jpg_dir.mkdir(parents=True, exist_ok=True)
    srgb_icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
    converted = 0
    for row in orden:
        png_path = png_dir / row["archivo_png"]
        if not png_path.exists():
            continue
        jpg_name = Path(row["archivo_png"]).with_suffix(".jpg").name
        jpg_path = jpg_dir / jpg_name
        with Image.open(png_path) as im:
            if im.mode in ("RGBA", "LA", "P"):
                bg = Image.new("RGB", im.size, (255, 255, 255))
                rgba = im.convert("RGBA")
                bg.paste(rgba, mask=rgba.split()[-1])
                rgb = bg
            else:
                rgb = im.convert("RGB")
            rgb.save(
                jpg_path,
                format="JPEG",
                quality=95,
                subsampling=0,
                optimize=True,
                icc_profile=srgb_icc,
            )
        converted += 1
    return converted


def main():
    ap = argparse.ArgumentParser(description="Prepara calendario y JPGs sRGB para publicacion automatica OMMNL")
    ap.add_argument("--zip", default="", help="Opcional: ZIP de PNGs exportado desde Canva")
    ap.add_argument("--inicio", default=dt.date.today().isoformat(), help="Fecha de Dia 1 (YYYY-MM-DD)")
    ap.add_argument(
        "--dia0-antes",
        action="store_true",
        help="Si se indica, Dia 0 (Bienvenida + Guia) se programa 1 dia antes de --inicio; por defecto sale el mismo dia a las 09:00",
    )
    ap.add_argument(
        "--base-url",
        default="https://TU-USUARIO.github.io/TU-REPO/automatizacion/slides_jpg",
        help="URL HTTPS publica donde se alojan los JPGs (GitHub Pages / Cloudflare R2 / S3)",
    )
    ap.add_argument("--reconvertir-jpg", action="store_true", help="Fuerza reconvertir los 152 PNG de slides/ a JPG sRGB en slides_jpg/")
    args = ap.parse_args()

    orden_csv = ROOT_DIR / "canva_lote" / "09_orden_proyecto_unico_152_slides.csv"
    with open(orden_csv, encoding="utf-8-sig") as f:
        orden = list(csv.DictReader(f))

    slides_png_dir = BASE_DIR / "slides"
    slides_jpg_dir = BASE_DIR / "slides_jpg"
    slides_png_dir.mkdir(parents=True, exist_ok=True)
    slides_jpg_dir.mkdir(parents=True, exist_ok=True)

    if args.zip and os.path.exists(args.zip):
        with zipfile.ZipFile(args.zip, "r") as zf:
            imgs = sorted(
                [n for n in zf.namelist() if n.lower().endswith((".png", ".jpg", ".jpeg"))],
                key=natural_key,
            )
            if len(imgs) != len(orden):
                print(f"[AVISO] El ZIP tiene {len(imgs)} imagenes y el orden espera {len(orden)}.")
            for img_name, row in zip(imgs, orden):
                dest = slides_png_dir / row["archivo_png"]
                with zf.open(img_name) as src, open(dest, "wb") as dst:
                    shutil.copyfileobj(src, dst)
        print(f"[OK] {len(imgs)} imagenes extraidas en orden a {slides_png_dir}")
        n_jpg = convert_pngs_to_srgb_jpg(slides_png_dir, slides_jpg_dir, orden)
        print(f"[OK] {n_jpg} JPGs sRGB generados en {slides_jpg_dir}")
    elif args.reconvertir_jpg or len(list(slides_jpg_dir.glob("*.jpg"))) < len(orden):
        n_jpg = convert_pngs_to_srgb_jpg(slides_png_dir, slides_jpg_dir, orden)
        print(f"[OK] {n_jpg} JPGs sRGB verificados/generados en {slides_jpg_dir}")
    else:
        print(f"[OK] {len(list(slides_jpg_dir.glob('*.jpg')))} JPGs sRGB ya listos en {slides_jpg_dir}")

    start_date = dt.date.fromisoformat(args.inicio)
    base_url = args.base_url.rstrip("/")

    sched_rows = []
    for row in orden:
        dia = int(row["dia"])
        if dia == 0:
            pub_date = (start_date - dt.timedelta(days=1)) if args.dia0_antes else start_date
        else:
            pub_date = start_date + dt.timedelta(days=dia - 1)
        jpg_name = Path(row["archivo_png"]).with_suffix(".jpg").name
        sched_rows.append(
            {
                "pagina": row["pagina"],
                "fecha_cst": pub_date.isoformat(),
                "hora_cst": row["hora"],
                "dia": dia,
                "slot": row["slot"],
                "archivo_png": jpg_name,
                "image_url": f"{base_url}/{jpg_name}",
                "estado": "PENDIENTE",
                "ig_media_id": "",
                "publicado_en_cst": "",
                "fb_estado": "PENDIENTE",
                "fb_story_id": "",
            }
        )

    sched_path = BASE_DIR / "schedule_30_dias.csv"
    with open(sched_path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(sched_rows[0].keys()))
        w.writeheader()
        w.writerows(sched_rows)
    print(f"[OK] {sched_path} ({len(sched_rows)} publicaciones .jpg programadas desde {start_date})")

    # Generar JSON de auto-respuestas DM usando los HINTs limpios de 05_stories_hints_3pm_30dias.csv
    hints_csv = ROOT_DIR / "canva_lote" / "05_stories_hints_3pm_30dias.csv"
    hints_by_dia = {}
    with open(hints_csv, encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            hints_by_dia[int(r["dia_num"])] = r

    with open(ROOT_DIR / "banco_problemas" / "banco_30_dias.json", encoding="utf-8") as f:
        dias = json.load(f)

    dm_map = {}
    for d in dias:
        dia_num = d["dia"]
        pub_date = (start_date + dt.timedelta(days=dia_num - 1)).isoformat()
        h = hints_by_dia.get(dia_num, {})
        h1 = h.get("hint_calentamiento", "")
        h2 = h.get("hint_reto", "")
        dm_map[pub_date] = {
            "dia": dia_num,
            "hint_dm": (
                f"💡 HINT · Día {dia_num:02d} OMMNL\n\n"
                f"• {h1}\n\n"
                f"• {h2}\n\n"
                f"Hoy a las 7:30 PM salen las soluciones paso a paso."
            ),
            "respuestas_validas_n1": d["facil"]["respuesta"],
            "respuestas_validas_n2": d["reto"]["respuesta"],
            "respuesta_recibida_dm": (
                f"¡Gracias por responder al reto del Día {dia_num:02d} de @omm_nl! 🙌 "
                f"Hoy a las 7:30 PM publicamos las soluciones paso a paso para comparar tu método."
            ),
        }

    dm_path = BASE_DIR / "auto_respuestas_dm.json"
    with open(dm_path, "w", encoding="utf-8") as f:
        json.dump(dm_map, f, ensure_ascii=False, indent=2)
    print(f"[OK] {dm_path} ({len(dm_map)} dias de respuestas automaticas DM limpias)")


if __name__ == "__main__":
    main()
