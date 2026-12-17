# Reto Diario OMM Nuevo León — 30 Días de Matemáticas en Instagram Stories

Pipeline abierto y 100% automatizado para publicar **30 días consecutivos de retos matemáticos introductorios** en las historias de [@omm_nl](https://www.instagram.com/omm_nl/) en Instagram y de la **Página de Facebook OMMNL** (**Olimpiada Mexicana de Matemáticas en Nuevo León**).

El proyecto está pensado para acercar las matemáticas olímpicas a familias, estudiantes de primaria/secundaria y curiosos de cualquier edad — **sin fórmulas intimidantes y sin cuello de botella operativo** para el equipo organizador.

---

## ¿Cómo funciona la dinámica diaria?

Cada día se publican automáticamente **5 Instagram Stories (`1080×1920`, formato 9:16)** en hora de Monterrey (`UTC-6` permanente):

| Horario (Monterrey) | Tema visual | Qué se publica |
| :--- | :--- | :--- |
| **9:30 AM** | **Modo Día** (crema `#FAF4EA`) | **Story 1:** Nivel 1 · Calentamiento + **Story 2:** Nivel 2 · Reto |
| **3:00 PM** | **Modo Día** (crema `#FAF4EA`) | **Story 3:** `HINT` del día (pistas sin spoilers) o mensaje de mentalidad olímpica |
| **7:30 PM** | **Modo Noche** (azul marino `#162D59`) | **Story 4:** Solución Nivel 1 + `IDEA CLAVE` · **Story 5:** Solución Nivel 2 + `IDEA CLAVE` |

- **Día 0 (lanzamiento):** 2 Stories de bienvenida y guía (`¿Cómo jugarlo en casa?`).
- **60 problemas oficiales verificados:** 30 de Calentamiento y 30 de Reto tomados de exámenes introductorios oficiales de la [Olimpiada Mexicana de Matemáticas (OMM)](https://www.ommenlinea.org/material-de-entrenamiento/introductorio/) (Canguro Matemático Escolar/Benjamín y Eliminatorios Estatales OMM), balanceados en las 5 áreas (**Aritmética, Geometría, Números, Combinatoria y Álgebra**) con progresión suave a lo largo de 4 semanas.
- **44 diagramas duales:** 22 figuras limpias diseñadas específicamente para fondo crema y 22 versiones nocturnas para fondo azul marino.

---

## Arquitectura de la automatización (costo $0)

```mermaid
flowchart LR
    A["Canva (Proyecto único<br/>152 Stories 9:16)"] --> B["automatizacion/slides_jpg/<br/>152 JPGs sRGB 1080x1920"]
    B --> C["GitHub Pages<br/>(Hosting HTTPS público)"]
    D["cron-job.org<br/>(09:30, 15:00, 19:30 Monterrey)"] --> E["GitHub Actions<br/>publicar_stories_ig.py"]
    C --> E
    E --> F["Instagram @omm_nl<br/>+ Facebook OMMNL"]
    E --> G["schedule_30_dias.csv<br/>Marca PUBLICADO + commit"]
```

1. **GitHub Pages** sirve públicamente los 152 archivos `.jpg` en perfil sRGB (`< 400 KB` cada uno, formato requerido por Meta).
2. **[cron-job.org](https://cron-job.org)** dispara puntualmente al minuto (`09:30`, `15:00` y `19:30` hora Monterrey) el workflow [`publicar_stories_omm.yml`](.github/workflows/publicar_stories_omm.yml) vía `workflow_dispatch` (evitando los retrasos del `cron` gratuito de GitHub).
3. [`publicar_stories_ig.py`](automatizacion/publicar_stories_ig.py) publica cada diapositiva en **Instagram Stories** y en **Historias de la Página de Facebook** vía **Meta Graph API oficial (`graph.facebook.com/v22.0`)**, registrando de inmediato `PUBLICADO` y sus IDs en [`schedule_30_dias.csv`](automatizacion/schedule_30_dias.csv) con `git push` automático para garantizar **cero duplicados**.

---

## Estructura del repositorio

```text
.
├── .github/workflows/
│   └── publicar_stories_omm.yml      # Automatización programada (cron + botón manual)
├── automatizacion/
│   ├── slides_jpg/                   # Las 152 Stories finales en JPEG sRGB (001..152)
│   ├── publicar_stories_ig.py        # Publicador oficial Meta Graph API (Python stdlib)
│   ├── preparar_lote_stories.py      # Regenera fechas, URLs y conversión PNG -> JPG sRGB
│   ├── schedule_30_dias.csv          # Calendario maestro y registro de estado por Story
│   ├── auto_respuestas_dm.json       # Banco de hints por fecha (opcional para bot DM)
│   └── README_AUTOMATIZACION.md      # Guía técnica detallada de Meta y GitHub Secrets
├── banco_problemas/
│   └── banco_30_dias.json            # Base de datos verificada de los 60 problemas + soluciones
├── canva_lote/
│   ├── 01..08_*.csv                  # Tablas por plantilla para Canva / Bulk Create
│   ├── 09_orden_proyecto_unico_152_slides.csv  # Orden cronológico exacto (1..152)
│   └── mapa_canva_assets.json        # Mapeo de los 44 diagramas en Canva
├── guias/
│   ├── GUIA_MARCA_OMMNL.md           # Sistema visual OMMNL 2026 (paleta, tipografía, logo)
│   ├── BANCO_30_DIAS_SOLUCIONES.md   # Catálogo legible de los 60 retos con soluciones
│   ├── GUIA_RAPIDA_CANVA.md          # Guía rápida de edición en Canva
│   └── PIPELINE_COMPLETO.md          # Documentación del diseño del pipeline
└── scripts/                          # Scripts reproducibles (descarga OMM, banco, figuras, CSVs)
```

---

## Guía rápida de operación (para el equipo OMMNL)

### ¿Tengo que hacer algo durante los 30 días?
**No.** Una vez que `check-auth` pasó en verde y los secrets `IG_USER_ID` e `IG_ACCESS_TOKEN` están configurados en GitHub, el calendario completo (`Día 1` → `Día 30`) se publica solo.

### Tareas opcionales que puedes hacer cuando quieras
- **Subir una Story manual con sticker de Encuesta o Música:**
  1. Abre [`automatizacion/schedule_30_dias.csv`](automatizacion/schedule_30_dias.csv) directo en GitHub (ícono del lápiz ✏️).
  2. En la fila de esa historia cambia `PENDIENTE` por `MANUAL` y guarda el commit antes de su hora.
  3. El bot se saltará solo esa diapositiva y tú la subes desde el celular.
- **Probar conexión o simular una hora sin publicar nada:**
  - Ve a **Actions → Publicar Stories Diarias OMMNL → Run workflow** y elige `modo: check-auth` o `modo: dry-run`.
- **Pausar el bot al terminar el Día 30:**
  - Al llegar al final no publicará nada más (todas las filas estarán en `PUBLICADO`), pero puedes desactivar el cron en **Actions → Publicar Stories Diarias OMMNL → `···` → Disable workflow** hasta la Temporada 2.
- **Si editas archivos desde tu computadora:**
  - Como el bot actualiza `schedule_30_dias.csv` todos los días, ejecuta siempre `git pull --rebase` antes de hacer `git push`.

---

## Cómo reutilizar este proyecto para otra cuenta o Temporada 2

Consulta la guía técnica completa en [`automatizacion/README_AUTOMATIZACION.md`](automatizacion/README_AUTOMATIZACION.md). En resumen:
1. Haz un fork o crea un repositorio público con tus imágenes en `automatizacion/slides_jpg/` (JPEG sRGB `1080×1920`).
2. Activa **Settings → Pages** desde la rama `main` (`/ root`).
3. Genera tu calendario con tu fecha de inicio y URL de Pages:
   ```powershell
   python automatizacion\preparar_lote_stories.py `
     --inicio YYYY-MM-DD `
     --base-url https://TU-USUARIO.github.io/TU-REPO/automatizacion/slides_jpg
   ```
4. Configura los secrets `IG_USER_ID` e `IG_ACCESS_TOKEN` en **Settings → Secrets and variables → Actions** (requiere cuenta Profesional de Instagram y permisos `instagram_basic`, `instagram_content_publish`, `pages_show_list`, `pages_read_engagement`).
5. Ejecuta **Actions → Run workflow → `check-auth`** para verificar la conexión antes del Día 1.

---

## Créditos y fuentes
- Problemas introductorios basados en el material público de entrenamiento de la **Olimpiada Mexicana de Matemáticas (OMM)** — [ommenlinea.org](https://www.ommenlinea.org/material-de-entrenamiento/introductorio/).
- Identidad visual y curaduría para **OMM Nuevo León** — [@omm_nl](https://www.instagram.com/omm_nl/).
