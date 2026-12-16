"""Genera los CSVs para Canva en formato Instagram Stories (9:16) usando 'HINT' (sin 'Tip para papas')
y prepara el mapa maestro de 152 diapositivas en orden cronologico exacto (Dia 0 -> Dia 30).
"""
import csv
import json
import os

with open("banco_problemas/banco_30_dias.json", "r", encoding="utf-8") as f:
    DIAS = json.load(f)

OUT_DIR = "canva_lote"
os.makedirs(OUT_DIR, exist_ok=True)

assets_path = os.path.join(OUT_DIR, "mapa_canva_assets.json")
ASSETS = json.load(open(assets_path, encoding="utf-8")) if os.path.exists(assets_path) else {}


def write_csv(filename, fieldnames, rows):
    path = os.path.join(OUT_DIR, filename)
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)
    print(f"[OK] {path} ({len(rows)} filas)")


manana_texto = []
manana_figura = []
tarde_texto = []
tarde_figura = []
calendario_stories = []
maestro = []

MOTIVACION_PACK = [
    {
        "id": "DIN-01",
        "tipo": "DINÁMICA (DÍA 0 · DESTACADA)",
        "tema_visual": "Noche Azul (#162D59)",
        "etiqueta": "NUEVA DINÁMICA EN FAMILIA",
        "titulo": "30 días de Retos OMMNL",
        "cuerpo": (
            "Cada día subiremos 2 retos cortitos para pensar en familia:\n\n"
            "MAÑANA · 9:30 AM (Stories crema)\n"
            "• Calentamiento (nivel inicial)\n"
            "• Reto del día (un paso más)\n\n"
            "TARDE-NOCHE · 7:30 PM (Stories azules)\n"
            "• Soluciones breves paso a paso + la Idea Clave."
        ),
        "cta_auto": "Responde esta historia: ¿Te sumas? A) En familia · B) Por mi cuenta",
        "cuando_publicar": "Día 0 (y guardar en Destacada 'Reto Diario')",
    },
    {
        "id": "DIN-02",
        "tipo": "DINÁMICA (DÍA 0 · DESTACADA)",
        "tema_visual": "Día Crema (#FAF4EA)",
        "etiqueta": "CÓMO FUNCIONA · 2/2",
        "titulo": "¿Cómo jugarlo en casa?",
        "cuerpo": (
            "1. Cero fórmulas avanzadas: solo papel, lápiz y curiosidad.\n\n"
            "2. Deja que prueben y dibujen antes de ver el HINT de las 3:00 PM.\n\n"
            "3. Responde la historia con tu resultado: es privado, ¡cero spoilers!"
        ),
        "cta_auto": "Responde A, B o C: A) Primaria · B) Secundaria · C) Prepa / Solo yo",
        "cuando_publicar": "Día 0 (justo después de DIN-01)",
    },
    {
        "id": "MOT-01",
        "dia_asociado": 3,
        "tipo": "MOTIVACIÓN + HINT · 3:00 PM",
        "tema_visual": "Día Crema (#FAF4EA)",
        "etiqueta": "MENTALIDAD OLÍMPICA",
        "titulo": "Pensar es tu superpoder",
        "cuerpo": "En la olimpiada no gana el más rápido, sino quien se atora, respira hondo y prueba otra idea.",
        "cta_auto": "Responde esta historia con 🔥 si ya lo intentaron",
        "cuando_publicar": "Día 3 · 3:00 PM",
    },
    {
        "id": "MOT-02",
        "dia_asociado": 7,
        "tipo": "MOTIVACIÓN + HINT · 3:00 PM",
        "tema_visual": "Día Crema (#FAF4EA)",
        "etiqueta": "CIERRE SEMANA 1",
        "titulo": "La mejor pregunta no es la respuesta",
        "cuerpo": "Si se traban hoy, prueben con números más chiquitos primero para descubrir el patrón.",
        "cta_auto": "Responde esta historia: A) Ya salió · B) Pensándolo · C) Quiero pista",
        "cuando_publicar": "Día 7 · 3:00 PM",
    },
    {
        "id": "MOT-03",
        "dia_asociado": 10,
        "tipo": "MOTIVACIÓN + HINT · 3:00 PM",
        "tema_visual": "Día Crema (#FAF4EA)",
        "etiqueta": "ENCUESTA DE COMUNIDAD",
        "titulo": "¿Cuál es tu área favorita?",
        "cuerpo": "Ya llevamos 10 días mezclando Aritmética, Geometría, Números, Lógica y Álgebra.",
        "cta_auto": "Responde: A) Geometría · B) Lógica · C) Números · D) Álgebra",
        "cuando_publicar": "Día 10 · 3:00 PM",
    },
    {
        "id": "MOT-04",
        "dia_asociado": 14,
        "tipo": "MOTIVACIÓN + HINT · 3:00 PM",
        "tema_visual": "Día Crema (#FAF4EA)",
        "etiqueta": "TRUCO OLÍMPICO",
        "titulo": "Rayar la hoja es hacer trampa... de la buena",
        "cuerpo": "Un dibujo rápido suele resolver un problema de olimpiada más fácil que diez cuentas.",
        "cta_auto": "Cuéntanos respondiendo esta historia en qué problema dibujaron hoy 👇",
        "cuando_publicar": "Día 14 · 3:00 PM",
    },
    {
        "id": "MOT-05",
        "dia_asociado": 15,
        "tipo": "MOTIVACIÓN + HINT · 3:00 PM",
        "tema_visual": "Día Crema (#FAF4EA)",
        "etiqueta": "MITAD DEL RETO · DÍA 15",
        "titulo": "¡Ya vamos a la mitad!",
        "cuerpo": "Diez minutos pensando al día valen más que horas memorizando fórmulas.",
        "cta_auto": "Responde: A) Casi todos los días 🔥 · B) Varios ⭐ · C) Hoy empiezo 👋",
        "cuando_publicar": "Día 15 · 3:00 PM",
    },
    {
        "id": "MOT-06",
        "dia_asociado": 21,
        "tipo": "MOTIVACIÓN + HINT · 3:00 PM",
        "tema_visual": "Día Crema (#FAF4EA)",
        "etiqueta": "SECRETO DE OLIMPIADA",
        "titulo": "Casi nunca hay un solo camino",
        "cuerpo": "A las 7:30 PM mostramos una solución breve, pero si llegaron igual por otro truco, ¡celébrenlo!",
        "cta_auto": "Responde esta historia y cuéntanos tu método diferente 👇",
        "cuando_publicar": "Día 21 · 3:00 PM",
    },
    {
        "id": "MOT-07",
        "dia_asociado": 26,
        "tipo": "MOTIVACIÓN + HINT · 3:00 PM",
        "tema_visual": "Día Crema (#FAF4EA)",
        "etiqueta": "RECTA FINAL",
        "titulo": "Últimos 5 días del Reto",
        "cuerpo": "Esta semana trae problemas reales de Eliminatorio Estatal OMM: cero fórmulas raras, puro ingenio.",
        "cta_auto": "Responde con 🚀 si van por los últimos 5 retos",
        "cuando_publicar": "Día 26 · 3:00 PM",
    },
    {
        "id": "MOT-08",
        "dia_asociado": 30,
        "tipo": "CIERRE MES 1 · 3:00 PM",
        "tema_visual": "Día Crema (#FAF4EA)",
        "etiqueta": "DÍA 30 / 30 · ¡MISIÓN CUMPLIDA!",
        "titulo": "30 días pensando juntos",
        "cuerpo": "¡Gracias por resolver 60 retos de olimpiada con @omm_nl! Síguenos para próximos entrenamientos estatales.",
        "cta_auto": "Responde: A) ¡Temporada 2 ya! 🔥 · B) Sí, con nivel prepa 🚀",
        "cuando_publicar": "Día 30 · 3:00 PM",
    },
]

MOT_BY_DAY = {m["dia_asociado"]: m for m in MOTIVACION_PACK if "dia_asociado" in m}

# Secuencia ordenada de las 152 diapositivas para el proyecto unico de Canva
orden_152 = []
page_idx = 1

orden_152.append({
    "pagina": page_idx, "dia": 0, "hora": "09:00", "slot": "D00_Bienvenida_1",
    "plantilla_origen": "DAHdwvro5Yw", "titulo": "30 días de Retos OMMNL",
    "archivo_png": f"{page_idx:03d}_D00_Bienvenida_1.png",
    "cta": MOTIVACION_PACK[0]["cta_auto"],
})
page_idx += 1
orden_152.append({
    "pagina": page_idx, "dia": 0, "hora": "09:01", "slot": "D00_Guia_2",
    "plantilla_origen": "DAHdw0Ur2Oo", "titulo": "¿Cómo jugarlo en casa?",
    "archivo_png": f"{page_idx:03d}_D00_Guia_2.png",
    "cta": MOTIVACION_PACK[1]["cta_auto"],
})
page_idx += 1

pistas_3pm = []

for d in DIAS:
    dia_num = d["dia"]
    dia_str = f"DÍA {dia_num:02d}"
    sem_str = f"Semana {d['semana']} · {d['tema_semana']}"
    f, r = d["facil"], d["reto"]

    # Normalizar redaccion de hints para que sea neutra (sirve para alumnos o familias, sin "Tip para papas")
    hint_f = f["pista_papas"]
    hint_r = r["pista_papas"]

    for key in ("facil", "reto"):
        p = d[key]
        nivel_badge = "NIVEL 1 · CALENTAMIENTO" if key == "facil" else "NIVEL 2 · RETO"
        if key == "facil":
            cta_m = "Responde esta historia con tu resultado 👇"
            pie_m = "Siguiente historia: Reto Nivel 2 →"
            pie_t = "Siguiente historia: Solución del Reto →"
            cta_t = ""
        else:
            cta_m = "Responde esta historia con tu resultado · ¡nadie más lo ve!"
            pie_m = "Soluciones hoy 7:30 PM · @omm_nl"
            pie_t = "Mañana 9:30 AM nuevo reto · @omm_nl"
            cta_t = "Responde esta historia: A) 2 de 2 · B) 1 de 2 · C) Truco nuevo"

        row_m = {
            "id": p["id"],
            "dia_num": f"{dia_num:02d}",
            "dia_tag": f"{dia_str} / 30",
            "semana": sem_str,
            "nivel": nivel_badge,
            "area": p["area"].upper(),
            "titulo": p["titulo"],
            "enunciado": p["enunciado"],
            "fuente": p["fuente"],
            "pie_story": pie_m,
            "cta_interaccion": cta_m,
            "archivo_figura": p["figura_problema"],
            "canva_media_id": ASSETS.get(p["figura_problema"], ""),
        }
        row_t = {
            "id": p["id"],
            "dia_num": f"{dia_num:02d}",
            "dia_tag": f"SOLUCIÓN · {dia_str}",
            "nivel": nivel_badge,
            "area": p["area"].upper(),
            "titulo": p["titulo"],
            "respuesta": f"Respuesta: {p['respuesta']}",
            "solucion": p["solucion"],
            "idea_clave": p["idea_clave"],
            "pie_story": pie_t,
            "cta_interaccion": cta_t,
            "archivo_figura": p["figura_solucion"],
            "canva_media_id": ASSETS.get(p["figura_solucion"], ""),
        }

        if p["requiere_figura"]:
            manana_figura.append(row_m)
            tarde_figura.append(row_t)
        else:
            manana_texto.append(row_m)
            tarde_texto.append(row_t)

        maestro.append({
            "dia": dia_num,
            "semana": d["semana"],
            "id": p["id"],
            "nivel": p["nivel"],
            "area": p["area"],
            "titulo": p["titulo"],
            "plantilla_story": "Con figura (9:16)" if p["requiere_figura"] else "Solo texto (9:16)",
            "figura_dia": p["figura_problema"],
            "media_id_dia": ASSETS.get(p["figura_problema"], ""),
            "figura_noche": p["figura_solucion"],
            "media_id_noche": ASSETS.get(p["figura_solucion"], ""),
            "enunciado": p["enunciado"],
            "hint": p["pista_papas"],
            "respuesta": p["respuesta"],
            "solucion": p["solucion"],
            "idea_clave": p["idea_clave"],
            "fuente": p["fuente"],
        })

    # Story intermedia 3:00 PM (HINT + motivacion en dias clave)
    mot = MOT_BY_DAY.get(dia_num)
    if mot:
        etq_3pm = mot["etiqueta"]
        tit_3pm = mot["titulo"]
        sub_3pm = mot["cuerpo"]
        cta_3pm = mot["cta_auto"]
    else:
        etq_3pm = f"HINT · DÍA {dia_num:02d}"
        tit_3pm = "¿Necesitas un empujón?"
        sub_3pm = "Antes de ver la solución a las 7:30 PM, prueba con esta idea:"
        cta_3pm = "Responde esta historia: A) ¡Ya salió! · B) Espero las 7:30 PM"

    pistas_3pm.append({
        "id": f"HINT-{dia_num:02d}",
        "dia_num": f"{dia_num:02d}",
        "dia_tag": f"3:00 PM · HINT DÍA {dia_num:02d}",
        "etiqueta": etq_3pm,
        "titulo": tit_3pm,
        "subtexto": sub_3pm,
        "hint_titulo": f"HINT · DÍA {dia_num:02d}",
        "hint_calentamiento": f"Nivel 1: {hint_f}",
        "hint_reto": f"Nivel 2: {hint_r}",
        "cta_interaccion": cta_3pm,
        "pie_story": "Soluciones completas hoy a las 7:30 PM · @omm_nl",
    })

    # Agregar las 5 paginas del dia en orden exacto al mapa de 152 paginas
    for (hora, slot, tmpl, tit, cta) in [
        ("09:30", f"D{dia_num:02d}_0930_S1_Calentamiento", "DAHdw3TMA5I" if f["requiere_figura"] else "DAHdwqwXkok", f["titulo"], "Responde esta historia con tu resultado 👇"),
        ("09:31", f"D{dia_num:02d}_0930_S2_Reto", "DAHdw3TMA5I" if r["requiere_figura"] else "DAHdwqwXkok", r["titulo"], "Responde esta historia con tu resultado · ¡nadie más lo ve!"),
        ("15:00", f"D{dia_num:02d}_1500_Hint", "DAHdwkZrdXQ", tit_3pm, cta_3pm),
        ("19:30", f"D{dia_num:02d}_1930_S1_SolCalentamiento", "DAHdw1KQI5I" if f["requiere_figura"] else "DAHdwmK8oGw", f["titulo"], ""),
        ("19:31", f"D{dia_num:02d}_1930_S2_SolReto", "DAHdw1KQI5I" if r["requiere_figura"] else "DAHdwmK8oGw", r["titulo"], "Responde esta historia: A) 2 de 2 · B) 1 de 2 · C) Truco nuevo"),
    ]:
        orden_152.append({
            "pagina": page_idx, "dia": dia_num, "hora": hora, "slot": slot,
            "plantilla_origen": tmpl, "titulo": tit,
            "archivo_png": f"{page_idx:03d}_{slot}.png",
            "cta": cta,
        })
        page_idx += 1

    calendario_stories.append({
        "dia": dia_num,
        "semana": d["semana"],
        "story_930_1": f"Dia{dia_num:02d}_930_S1_Calentamiento_{f['id']}.png",
        "story_930_2": f"Dia{dia_num:02d}_930_S2_Reto_{r['id']}.png",
        "story_1500_hint": f"Dia{dia_num:02d}_1500_Hint.png",
        "hint_nivel_1": hint_f,
        "hint_nivel_2": hint_r,
        "story_1930_1": f"Dia{dia_num:02d}_1930_S1_SolCalentamiento_{f['id']}.png",
        "story_1930_2": f"Dia{dia_num:02d}_1930_S2_SolReto_{r['id']}.png",
        "cta_1500": cta_3pm,
    })

assert len(orden_152) == 152

cols_m = ["id", "dia_num", "dia_tag", "semana", "nivel", "area", "titulo", "enunciado", "fuente", "pie_story", "cta_interaccion", "archivo_figura", "canva_media_id"]
cols_t = ["id", "dia_num", "dia_tag", "nivel", "area", "titulo", "respuesta", "solucion", "idea_clave", "pie_story", "cta_interaccion", "archivo_figura", "canva_media_id"]

write_csv("01_stories_manana_solo_texto.csv", cols_m, manana_texto)
write_csv("02_stories_manana_con_figura.csv", cols_m, manana_figura)
write_csv("03_stories_tarde_soluciones_solo_texto.csv", cols_t, tarde_texto)
write_csv("04_stories_tarde_soluciones_con_figura.csv", cols_t, tarde_figura)
write_csv("05_stories_hints_3pm_30dias.csv", list(pistas_3pm[0].keys()), pistas_3pm)
write_csv("06_stories_dinamica_motivacion.csv", ["id", "tipo", "tema_visual", "etiqueta", "titulo", "cuerpo", "cta_auto", "cuando_publicar"], [{k: m.get(k, "") for k in ["id", "tipo", "tema_visual", "etiqueta", "titulo", "cuerpo", "cta_auto", "cuando_publicar"]} for m in MOTIVACION_PACK])
write_csv("07_calendario_stories_30dias.csv", list(calendario_stories[0].keys()), calendario_stories)
write_csv("08_maestro_60_problemas.csv", list(maestro[0].keys()), maestro)
write_csv("09_orden_proyecto_unico_152_slides.csv", list(orden_152[0].keys()), orden_152)
