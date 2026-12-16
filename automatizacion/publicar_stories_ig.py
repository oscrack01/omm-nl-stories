"""Publicador 100% automatico de Instagram Stories via Meta Instagram Graph API oficial.

Variables de entorno (GitHub Secrets o entorno local):
  IG_USER_ID         -> ID numerico de la cuenta Profesional de Instagram (@omm_nl)
  IG_ACCESS_TOKEN    -> Token de acceso (System User o larga duracion 60 dias)
                        Permisos (Facebook Login / graph.facebook.com):
                          instagram_basic, instagram_content_publish, pages_show_list
                        Permisos (Instagram Login / graph.instagram.com):
                          instagram_business_basic, instagram_business_content_publish
  IG_API_HOST        -> Opcional (default: graph.facebook.com; alternativa: graph.instagram.com)
  IG_GRAPH_VERSION   -> Opcional (default: v22.0)

Uso:
  python automatizacion/publicar_stories_ig.py --check-auth
  python automatizacion/publicar_stories_ig.py --dry-run --ahora 2026-12-20T09:30
  python automatizacion/publicar_stories_ig.py --ventana 90
  python automatizacion/publicar_stories_ig.py --publicar-pagina 1
"""
import argparse
import csv
import datetime as dt
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCHED_CSV = os.path.join(BASE_DIR, "schedule_30_dias.csv")
API_HOST = os.getenv("IG_API_HOST", "graph.facebook.com").strip()
GRAPH_VER = os.getenv("IG_GRAPH_VERSION", "v22.0").strip()
CST_OFFSET = dt.timezone(dt.timedelta(hours=-6))  # Monterrey / Nuevo Leon (UTC-6 permanente)


def _decode_http_error(err: urllib.error.HTTPError) -> str:
    try:
        body = err.read().decode("utf-8", errors="replace")
        parsed = json.loads(body)
        if "error" in parsed:
            e = parsed["error"]
            return (
                f"HTTP {err.code} | code={e.get('code')} subcode={e.get('error_subcode')} "
                f"| {e.get('message')} (type={e.get('type')}, fbtrace={e.get('fbtrace_id')})"
            )
        return f"HTTP {err.code}: {body[:400]}"
    except Exception:
        return f"HTTP {err.code}: {err.reason}"


def _request_json(req: urllib.request.Request, retries: int = 3):
    for attempt in range(1, retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as err:
            msg = _decode_http_error(err)
            if err.code >= 500 and attempt < retries:
                wait = 5 * attempt
                print(f"   [RETRY {attempt}/{retries}] {msg} -> esperando {wait}s...")
                time.sleep(wait)
                continue
            raise RuntimeError(msg) from err
        except urllib.error.URLError as err:
            if attempt < retries:
                wait = 5 * attempt
                print(f"   [RETRY {attempt}/{retries}] Error de red: {err} -> esperando {wait}s...")
                time.sleep(wait)
                continue
            raise RuntimeError(f"Error de red al contactar {API_HOST}: {err}") from err


def api_post(url: str, params: dict):
    data = urllib.parse.urlencode(params).encode("utf-8")
    req = urllib.request.Request(url, data=data, method="POST")
    return _request_json(req)


def api_get(url: str):
    req = urllib.request.Request(url, method="GET")
    return _request_json(req)


def verify_image_url(image_url: str):
    """Comprueba que la URL publica responda 200 OK con image/jpeg (< 8 MB)."""
    if not image_url.startswith("https://") or "TU-DOMINIO" in image_url or "TU-USUARIO" in image_url:
        return False, f"URL no configurada aun: {image_url}"
    req = urllib.request.Request(
        image_url,
        method="HEAD",
        headers={"User-Agent": "facebookexternalhit/1.1 (+http://www.facebook.com/externalhit_uatext.php)"},
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            ctype = resp.headers.get("Content-Type", "")
            clen = int(resp.headers.get("Content-Length", "0") or 0)
            if resp.status != 200:
                return False, f"HTTP {resp.status} en {image_url}"
            if "jpeg" not in ctype.lower() and "jpg" not in ctype.lower():
                return False, f"Content-Type inesperado '{ctype}' (Meta exige image/jpeg) en {image_url}"
            if clen > 8 * 1024 * 1024:
                return False, f"Archivo demasiado grande ({clen} bytes > 8 MB)"
            return True, f"HTTP 200 | {ctype} | {clen/1024:.1f} KB"
    except Exception as e:
        return False, f"No se pudo acceder a {image_url}: {e}"


def check_auth(ig_user_id: str, token: str, rows: list):
    if not ig_user_id or not token:
        raise SystemExit("ERROR: Faltan IG_USER_ID o IG_ACCESS_TOKEN en variables de entorno.")

    fields = "id,username,name" if API_HOST == "graph.facebook.com" else "id,username,account_type"
    url = f"https://{API_HOST}/{GRAPH_VER}/{ig_user_id}?fields={fields}&access_token={urllib.parse.quote(token)}"
    info = api_get(url)
    print(f"[OK] Autenticacion Meta ({API_HOST}/{GRAPH_VER}): id={info.get('id')} username=@{info.get('username')} ({info.get('name') or info.get('account_type', '')})")

    sample = next((r for r in rows if r["estado"] == "PENDIENTE"), rows[0] if rows else None)
    if sample:
        ok, detail = verify_image_url(sample["image_url"])
        if ok:
            print(f"[OK] Imagen de prueba accesible ({sample['archivo_png']}): {detail}")
        else:
            print(f"[AVISO] Imagen de prueba fallo verificacion: {detail}")
            raise SystemExit(1)


def publish_story(ig_user_id: str, token: str, image_url: str) -> str:
    base = f"https://{API_HOST}/{GRAPH_VER}/{ig_user_id}"

    # 1) Crear contenedor de Historia
    container = api_post(
        f"{base}/media",
        {
            "media_type": "STORIES",
            "image_url": image_url,
            "access_token": token,
        },
    )
    cid = container["id"]

    # 2) Esperar a que Meta descargue y procese el JPEG
    last_code = ""
    for _ in range(20):
        status = api_get(
            f"https://{API_HOST}/{GRAPH_VER}/{cid}?fields=status_code,status&access_token={urllib.parse.quote(token)}"
        )
        last_code = status.get("status_code", "")
        if last_code in ("FINISHED", "PUBLISHED"):
            break
        if last_code in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"Contenedor {cid} fallo con estado {last_code}: {status}")
        time.sleep(3)
    else:
        raise RuntimeError(f"Timeout esperando procesamiento de contenedor {cid} (ultimo estado: {last_code})")

    # 3) Publicar la Historia
    published = api_post(
        f"{base}/media_publish",
        {
            "creation_id": cid,
            "access_token": token,
        },
    )
    return published["id"]


def save_schedule(rows: list, fields: list):
    tmp_path = SCHED_CSV + ".tmp"
    with open(tmp_path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    os.replace(tmp_path, SCHED_CSV)


def main():
    ap = argparse.ArgumentParser(description="Publicador automatico de Instagram Stories OMMNL")
    ap.add_argument("--dry-run", action="store_true", help="Simula sin publicar en Instagram")
    ap.add_argument("--check-auth", action="store_true", help="Verifica token Meta y accesibilidad de URL publica")
    ap.add_argument("--ventana", type=int, default=90, help="Minutos de tolerancia hacia adelante tras la hora programada (default: 90)")
    ap.add_argument("--ahora", default="", help="Override ISO Monterrey para pruebas (ej. 2026-12-20T09:30)")
    ap.add_argument("--publicar-pagina", type=int, default=0, help="Fuerza publicar una sola pagina por numero (1..152) para prueba manual")
    args = ap.parse_args()

    with open(SCHED_CSV, encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
        fields = list(rows[0].keys())

    if "publicado_en_cst" not in fields:
        fields.append("publicado_en_cst")
        for r in rows:
            r.setdefault("publicado_en_cst", "")

    ig_user_id = os.getenv("IG_USER_ID", "").strip()
    token = os.getenv("IG_ACCESS_TOKEN", "").strip()

    if args.check_auth:
        check_auth(ig_user_id, token, rows)
        return

    now = (
        dt.datetime.fromisoformat(args.ahora).replace(tzinfo=CST_OFFSET)
        if args.ahora
        else dt.datetime.now(CST_OFFSET)
    )
    print(f"Hora Monterrey (CST): {now.strftime('%Y-%m-%d %H:%M')} | API: {API_HOST}/{GRAPH_VER} | Ventana: {args.ventana} min")

    candidates = []
    if args.publicar_pagina > 0:
        for row in rows:
            if int(row["pagina"]) == args.publicar_pagina:
                candidates.append(row)
                break
        if not candidates:
            raise SystemExit(f"ERROR: No existe la pagina {args.publicar_pagina} en schedule_30_dias.csv")
    else:
        for row in rows:
            estado = row["estado"].strip().upper()
            if estado != "PENDIENTE":
                continue
            target = dt.datetime.fromisoformat(f"{row['fecha_cst']}T{row['hora_cst']}").replace(tzinfo=CST_OFFSET)
            diff_min = (now - target).total_seconds() / 60.0
            # Publica si ya llego la hora (o hasta -2 min antes) y dentro de la ventana de tolerancia
            if -2.0 <= diff_min <= float(args.ventana):
                candidates.append(row)

    if not candidates:
        print("Sin historias pendientes en esta ventana.")
        return

    published_count = 0
    for idx, row in enumerate(candidates):
        print(f"-> Toca publicar pag {row['pagina']} ({row['slot']}) | {row['image_url']}")
        if args.dry_run:
            print("   [DRY-RUN] Simulacion OK.")
            continue

        if not ig_user_id or not token:
            raise SystemExit("ERROR: Faltan IG_USER_ID o IG_ACCESS_TOKEN en variables de entorno.")

        if not row["image_url"].lower().endswith((".jpg", ".jpeg")):
            print("   [AVISO] La URL no termina en .jpg/.jpeg; Meta recomienda JPEG sRGB para Stories.")

        media_id = publish_story(ig_user_id, token, row["image_url"])
        row["estado"] = "PUBLICADO"
        row["ig_media_id"] = media_id
        row["publicado_en_cst"] = dt.datetime.now(CST_OFFSET).strftime("%Y-%m-%d %H:%M")
        # Guardar inmediatamente tras cada Story publicada para evitar duplicados ante fallos parciales
        save_schedule(rows, fields)
        published_count += 1
        print(f"   [PUBLICADO] ig_media_id={media_id} (estado guardado en CSV)")

        if idx < len(candidates) - 1:
            time.sleep(8)  # Pausa entre Story 1 y Story 2 para respetar el orden exacto

    if published_count > 0:
        print(f"[OK] {published_count} historia(s) publicada(s) y registradas en schedule_30_dias.csv.")


if __name__ == "__main__":
    main()
