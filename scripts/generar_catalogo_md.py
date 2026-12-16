"""Genera guias/BANCO_30_DIAS_SOLUCIONES.md a partir de banco_problemas/banco_30_dias.json."""
import json
import os

os.makedirs("guias", exist_ok=True)

with open("banco_problemas/banco_30_dias.json", "r", encoding="utf-8") as f:
    DIAS = json.load(f)

lines = []
lines.append("# Banco Completo de 30 Días (60 Problemas OMM Introductorios + Soluciones)\n")
lines.append("Fuente oficial: [ommenlinea.org/material-de-entrenamiento/introductorio/](https://www.ommenlinea.org/material-de-entrenamiento/introductorio/)\n")
lines.append("- **Total:** 30 días × 2 problemas diarios = **60 problemas reales verificados** (30 Calentamiento + 30 Reto).")
lines.append("- **Balance exacto:** 12 Aritmética, 12 Geometría, 12 Números, 12 Combinatoria y 12 Álgebra (6 Calentamiento + 6 Reto de cada área; nunca se repite área el mismo día).")
lines.append("- **Figuras editoriales:** 22 problemas visuales (44 PNGs transparentes: 22 enunciados + 22 soluciones visuales en `canva_lote/figuras/`).\n")

lines.append("## Mapa rápido de los 30 días\n")
lines.append("| Día | Sem | Calentamiento (Slide 1 · Mañana) | Resp. 1 | Reto (Slide 2 · Mañana) | Resp. 2 | Figuras |")
lines.append("|---:|:---:|---|---|---|---|---|")
for d in DIAS:
    f, r = d["facil"], d["reto"]
    figs = []
    if f["requiere_figura"]:
        figs.append("S1")
    if r["requiere_figura"]:
        figs.append("S2")
    fig_s = ", ".join(figs) if figs else "Texto"
    lines.append(
        f"| {d['dia']:02d} | S{d['semana']} | **{f['area']}** — {f['titulo']} | `{f['respuesta']}` | "
        f"**{r['area']}** — {r['titulo']} | `{r['respuesta']}` | {fig_s} |"
    )

lines.append("\n---\n")

cur_sem = 0
for d in DIAS:
    if d["semana"] != cur_sem:
        cur_sem = d["semana"]
        lines.append(f"## Semana {cur_sem}: {d['tema_semana']}\n")
    lines.append(f"### Día {d['dia']:02d}\n")
    for label, key in [("Nivel 1 · Calentamiento", "facil"), ("Nivel 2 · Reto", "reto")]:
        p = d[key]
        fig_info = f" | Figura: `{p['figura_problema']}` / `{p['figura_solucion']}`" if p["requiere_figura"] else " | Solo texto"
        lines.append(f"#### {label} · {p['area']} — {p['titulo']} (`{p['id']}`)")
        lines.append(f"*Fuente: {p['fuente']}{fig_info}*\n")
        lines.append("**Enunciado (9:30 AM):**")
        for ln in p["enunciado"].split("\n"):
            lines.append(f"> {ln}" if ln.strip() else ">")
        lines.append("")
        lines.append(f"**Hint:** {p['pista_papas']}\n")
        lines.append(f"**Respuesta (7:30 PM):** **{p['respuesta']}**\n")
        lines.append("**Solución paso a paso:**")
        lines.append(p["solucion"] + "\n")
        lines.append(f"**Idea clave:** {p['idea_clave']}\n")
    lines.append("---\n")

out = os.path.join("guias", "BANCO_30_DIAS_SOLUCIONES.md")
with open(out, "w", encoding="utf-8") as fp:
    fp.write("\n".join(lines))
print(f"OK: {out} generado ({len(lines)} lineas)")
