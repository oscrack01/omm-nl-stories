"""Publicador 100% automatico de Stories en Instagram (@omm_nl) y Pagina de Facebook (OMMNL)
via Meta Graph API oficial.

Variables de entorno (GitHub Secrets o entorno local):
  IG_USER_ID         -> ID numerico de la cuenta Profesional de Instagram (@omm_nl)
  IG_ACCESS_TOKEN    -> Token de acceso (System User o larga duracion 60 dias)
                        Permisos requeridos (graph.facebook.com):
                          - Para Instagram: instagram_basic, instagram_content_publish,
                                            pages_show_list, pages_read_engagement
                          - Extra para Facebook Stories: pages_manage_posts
  FB_PAGE_ID         -> Opcional (si se omite, se detecta automaticamente la Pagina vinculada a IG_USER_ID)
  PUBLICAR_FB        -> Opcional: "true" (default) o "false" para publicar solo en Instagram
  IG_API_HOST        -> Opcional (default: graph.facebook.com; alternativa solo-IG: graph.instagram.com)
  IG_GRAPH_VERSION   -> Opcional (default: v22.0)

Uso:
  python automatizacion/publicar_stories_ig.py --check-auth
  python automatizacion/publicar_stories_ig.py --dry-run --ahora 2026-12-17T15:00
  python automatizacion/publicar_stories_ig.py --ventana 90
  python automatizacion/publicar_stories_ig.py --solo-fb-pendientes
  python automatizacion/publicar_stories_ig.py --publicar-pagina 5
"""
import argparse
import csv
import datetime as dt
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCHED_CSV = os.path.join(BASE_DIR, "schedule_30_dias.csv")
API_HOST = os.getenv("IG_API_HOST", "graph.facebook.com").strip()
GRAPH_VER = os.getenv("IG_GRAPH_VERSION", "v22.0").strip()
ENABLE_FB = os.getenv("PUBLICAR_FB", "true").strip().lower() not in ("0", "false", "no")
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


def resolve_fb_page(token: str, ig_user_id: str, explicit_page_id: str = ""):
    """Obtiene (page_id, page_name, page_access_token) a partir del token del Usuario del sistema."""
    if API_HOST != "graph.facebook.com":
        return None
    fields = urllib.parse.quote("id,name,access_token,instagram_business_account{id,username}", safe="")
    url = f"https://{API_HOST}/{GRAPH_VER}/me/accounts?fields={fields}&access_token={urllib.parse.quote(token)}"
    data = api_get(url).get("data", [])
    if not data:
        return None

    chosen = None
    if explicit_page_id:
        chosen = next((p for p in data if str(p.get("id")) == str(explicit_page_id)), None)
    if not chosen and ig_user_id:
        chosen = next(
            (p for p in data if str((p.get("instagram_business_account") or {}).get("id", "")) == str(ig_user_id)),
            None,
        )
    if not chosen:
        chosen = data[0]

    if not chosen.get("access_token"):
        return None
    return chosen["id"], chosen.get("name", "Facebook Page"), chosen["access_token"]


def get_granted_permissions(token: str) -> set:
    if API_HOST != "graph.facebook.com":
        return set()
    try:
        url = f"https://{API_HOST}/{GRAPH_VER}/me/permissions?access_token={urllib.parse.quote(token)}"
        res = api_get(url)
        return {p["permission"] for p in res.get("data", []) if p.get("status") == "granted"}
    except Exception:
        return set()


def check_auth(ig_user_id: str, token: str, fb_page_id: str, rows: list):
    if not ig_user_id or not token:
        raise SystemExit("ERROR: Faltan IG_USER_ID o IG_ACCESS_TOKEN en variables de entorno.")

    fields = "id,username,name" if API_HOST == "graph.facebook.com" else "id,username,account_type"
    url = f"https://{API_HOST}/{GRAPH_VER}/{ig_user_id}?fields={fields}&access_token={urllib.parse.quote(token)}"
    info = api_get(url)
    print(
        f"[OK] Instagram ({API_HOST}/{GRAPH_VER}): id={info.get('id')} "
        f"username=@{info.get('username')} ({info.get('name') or info.get('account_type', '')})"
    )

    if ENABLE_FB and API_HOST == "graph.facebook.com":
        perms = get_granted_permissions(token)
        page_info = resolve_fb_page(token, ig_user_id, fb_page_id)
        if page_info and "pages_manage_posts" in perms:
            pid, pname, _ = page_info
            print(f"[OK] Facebook Page Stories listo: page_id={pid} ({pname}) | pages_manage_posts=granted")
        elif page_info:
            pid, pname, _ = page_info
            print(
                f"[AVISO] Pagina detectada ({pname}, id={pid}), pero FALTA el permiso 'pages_manage_posts' "
                f"en IG_ACCESS_TOKEN. Instagram funcionara normal, pero Facebook Stories se omitira hasta agregar ese permiso."
            )
        else:
            print("[AVISO] No se pudo obtener Page Access Token para Facebook Stories.")

    sample = next((r for r in rows if r["estado"] == "PENDIENTE"), rows[0] if rows else None)
    if sample:
        ok, detail = verify_image_url(sample["image_url"])
        if ok:
            print(f"[OK] Imagen de prueba accesible ({sample['archivo_png']}): {detail}")
        else:
            print(f"[AVISO] Imagen de prueba fallo verificacion: {detail}")
            raise SystemExit(1)


def publish_ig_story(ig_user_id: str, token: str, image_url: str) -> str:
    base = f"https://{API_HOST}/{GRAPH_VER}/{ig_user_id}"

    # 1) Crear contenedor de Historia en Instagram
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
            raise RuntimeError(f"Contenedor IG {cid} fallo con estado {last_code}: {status}")
        time.sleep(3)
    else:
        raise RuntimeError(f"Timeout esperando procesamiento de contenedor IG {cid} (ultimo estado: {last_code})")

    # 3) Publicar la Historia en Instagram
    published = api_post(
        f"{base}/media_publish",
        {
            "creation_id": cid,
            "access_token": token,
        },
    )
    return published["id"]


def publish_fb_story(page_id: str, page_token: str, image_url: str) -> str:
    base = f"https://graph.facebook.com/{GRAPH_VER}/{page_id}"

    # 1) Subir foto NO publicada al almacenamiento de la Pagina
    photo = api_post(
        f"{base}/photos",
        {
            "url": image_url,
            "published": "false",
            "access_token": page_token,
        },
    )
    photo_id = photo["id"]

    # 2) Publicarla como Historia de la Pagina de Facebook
    story = api_post(
        f"{base}/photo_stories",
        {
            "photo_id": photo_id,
            "access_token": page_token,
        },
    )
    if not story.get("success", True) and not story.get("post_id"):
        raise RuntimeError(f"Facebook photo_stories respondio error: {story}")
    return str(story.get("post_id") or photo_id)


def save_schedule(rows: list, fields: list):
    tmp_path = SCHED_CSV + ".tmp"
    with open(tmp_path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    os.replace(tmp_path, SCHED_CSV)


def main():
    ap = argparse.ArgumentParser(description="Publicador automatico de Stories en Instagram y Facebook OMMNL")
    ap.add_argument("--dry-run", action="store_true", help="Simula sin publicar en redes")
    ap.add_argument("--check-auth", action="store_true", help="Verifica token Meta (IG + FB) y URL publica")
    ap.add_argument("--ventana", type=int, default=90, help="Minutos de tolerancia hacia adelante tras la hora programada (default: 90)")
    ap.add_argument("--ahora", default="", help="Override ISO Monterrey para pruebas (ej. 2026-12-17T15:00)")
    ap.add_argument("--publicar-pagina", type=int, default=0, help="Fuerza publicar una sola pagina por numero (1..152)")
    ap.add_argument(
        "--solo-fb-pendientes",
        action="store_true",
        help="Publica en Facebook Stories las filas que ya salieron en Instagram (estado=PUBLICADO) pero siguen pendientes en Facebook (fb_estado=PENDIENTE)",
    )
    args = ap.parse_args()

    with open(SCHED_CSV, encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
        fields = list(rows[0].keys())

    for col in ("publicado_en_cst", "fb_estado", "fb_story_id"):
        if col not in fields:
            fields.append(col)
            for r in rows:
                if col == "fb_estado":
                    r.setdefault(col, "MANUAL" if int(r["dia"]) == 0 else "PENDIENTE")
                else:
                    r.setdefault(col, "")

    ig_user_id = os.getenv("IG_USER_ID", "").strip()
    token = os.getenv("IG_ACCESS_TOKEN", "").strip()
    fb_page_id_env = os.getenv("FB_PAGE_ID", "").strip()

    if args.check_auth:
        check_auth(ig_user_id, token, fb_page_id_env, rows)
        return

    now = (
        dt.datetime.fromisoformat(args.ahora).replace(tzinfo=CST_OFFSET)
        if args.ahora
        else dt.datetime.now(CST_OFFSET)
    )
    print(
        f"Hora Monterrey (CST): {now.strftime('%Y-%m-%d %H:%M')} | API: {API_HOST}/{GRAPH_VER} "
        f"| FB={ENABLE_FB} | Ventana: {args.ventana} min"
    )

    # Seleccionar filas candidatas: (row, need_ig, need_fb)
    candidates = []
    if args.solo_fb_pendientes:
        for row in rows:
            if row["estado"].strip().upper() == "PUBLICADO" and row["fb_estado"].strip().upper() == "PENDIENTE":
                candidates.append((row, False, True))
    elif args.publicar_pagina > 0:
        for row in rows:
            if int(row["pagina"]) == args.publicar_pagina:
                need_ig = row["estado"].strip().upper() != "PUBLICADO"
                need_fb = ENABLE_FB and row["fb_estado"].strip().upper() != "PUBLICADO"
                candidates.append((row, need_ig, need_fb))
                break
        if not candidates:
            raise SystemExit(f"ERROR: No existe la pagina {args.publicar_pagina} en schedule_30_dias.csv")
    else:
        for row in rows:
            need_ig = row["estado"].strip().upper() == "PENDIENTE"
            need_fb = ENABLE_FB and row["fb_estado"].strip().upper() == "PENDIENTE"
            if not (need_ig or need_fb):
                continue
            target = dt.datetime.fromisoformat(f"{row['fecha_cst']}T{row['hora_cst']}").replace(tzinfo=CST_OFFSET)
            diff_min = (now - target).total_seconds() / 60.0
            if -2.0 <= diff_min <= float(args.ventana):
                candidates.append((row, need_ig, need_fb))

    if not candidates:
        print("Sin historias pendientes en esta ventana.")
        return

    # Resolver credenciales de Pagina de Facebook una sola vez si se requiere publicar en FB
    fb_ctx = None
    if not args.dry_run and any(need_fb for _, _, need_fb in candidates):
        if not token:
            raise SystemExit("ERROR: Falta IG_ACCESS_TOKEN en variables de entorno.")
        try:
            perms = get_granted_permissions(token)
            if "pages_manage_posts" not in perms:
                msg = (
                    "Falta el permiso 'pages_manage_posts' en IG_ACCESS_TOKEN para publicar en Facebook Stories. "
                    "Instagram seguira publicando normalmente."
                )
                if args.solo_fb_pendientes:
                    raise SystemExit(f"ERROR: {msg}")
                print(f"[AVISO FB] {msg}")
            else:
                fb_ctx = resolve_fb_page(token, ig_user_id, fb_page_id_env)
                if fb_ctx:
                    print(f"[OK] Facebook Page detectada: {fb_ctx[1]} (id={fb_ctx[0]})")
                elif args.solo_fb_pendientes:
                    raise SystemExit("ERROR: No se pudo resolver Page Access Token para Facebook Stories.")
        except SystemExit:
            raise
        except Exception as e:
            if args.solo_fb_pendientes:
                raise SystemExit(f"ERROR FB: {e}") from e
            print(f"[AVISO FB] No se pudo inicializar Facebook Stories (IG continuara normal): {e}")

    published_ig = 0
    published_fb = 0
    for idx, (row, need_ig, need_fb) in enumerate(candidates):
        dests = []
        if need_ig:
            dests.append("IG")
        if need_fb:
            dests.append("FB")
        print(f"-> Pag {row['pagina']} ({row['slot']}) [{'+'.join(dests)}] | {row['image_url']}")

        if args.dry_run:
            print("   [DRY-RUN] Simulacion OK.")
            continue

        if need_ig:
            if not ig_user_id or not token:
                raise SystemExit("ERROR: Faltan IG_USER_ID o IG_ACCESS_TOKEN en variables de entorno.")
            media_id = publish_ig_story(ig_user_id, token, row["image_url"])
            row["estado"] = "PUBLICADO"
            row["ig_media_id"] = media_id
            row["publicado_en_cst"] = dt.datetime.now(CST_OFFSET).strftime("%Y-%m-%d %H:%M")
            save_schedule(rows, fields)
            published_ig += 1
            print(f"   [IG PUBLICADO] ig_media_id={media_id}")

        if need_fb and fb_ctx:
            page_id, page_name, page_token = fb_ctx
            try:
                fb_id = publish_fb_story(page_id, page_token, row["image_url"])
                row["fb_estado"] = "PUBLICADO"
                row["fb_story_id"] = fb_id
                save_schedule(rows, fields)
                published_fb += 1
                print(f"   [FB PUBLICADO] {page_name} story_id={fb_id}")
            except Exception as e:
                print(f"   [ERROR FB] No se pudo publicar pag {row['pagina']} en Facebook (IG quedo a salvo): {e}")
                if args.solo_fb_pendientes:
                    raise

        if idx < len(candidates) - 1:
            time.sleep(8)

    if not args.dry_run:
        print(f"[OK] Resumen: {published_ig} publicada(s) en Instagram | {published_fb} publicada(s) en Facebook.")


if __name__ == "__main__":
    main()
