# Guía Rápida de Canva — Historias de Instagram OMMNL (9:16)

Tus **7 plantillas maestras editables en 9:16** ya están creadas dentro de tu cuenta de Canva en la carpeta **`OMMNL · Reto Diario Stories (30 días)`** ([abrir carpeta](https://www.canva.com/folder/FAHdwnWqCtk)), y las **44 figuras OMMNL** (22 Modo Día + 22 Modo Noche) ya fueron subidas a tu biblioteca de Canva.

---

## 1. Tus 7 diseños listos en Canva (`1080 × 1920 px`)

| Diseño en Canva | Tema | Para qué se usa | CSV para *Crear varios* |
|---|---|---|---|
| **Plantilla Story 1 · Mañana Solo Texto** (`DAHdwqwXkok`) | ☀️ Crema `#FAF4EA` | Problemas sin diagrama (9:30 AM) | `01_stories_manana_solo_texto.csv` (38) |
| **Plantilla Story 2 · Mañana Con Figura** (`DAHdw3TMA5I`) | ☀️ Crema `#FAF4EA` | Problemas con diagrama Modo Día (9:30 AM) | `02_stories_manana_con_figura.csv` (22) |
| **Plantilla Story 3 · Tarde Solución Texto** (`DAHdwmK8oGw`) | 🌙 Azul `#162D59` | Soluciones sin diagrama (7:30 PM) | `03_stories_tarde_soluciones_solo_texto.csv` (38) |
| **Plantilla Story 4 · Tarde Solución Figura** (`DAHdw1KQI5I`) | 🌙 Azul `#162D59` | Soluciones con diagrama Modo Noche (7:30 PM) | `04_stories_tarde_soluciones_con_figura.csv` (22) |
| **Bienvenida Reto Diario 1/2** (`DAHdwvro5Yw`) | 🌙 Azul `#162D59` | Explicación de la dinámica (Día 0 + Destacada) | Listo para publicar (agregar Sticker Encuesta) |
| **Guía Rápida para Papás 2/2** (`DAHdw0Ur2Oo`) | ☀️ Crema `#FAF4EA` | Cómo jugarlo en casa (Día 0 + Destacada) | Listo para publicar (agregar Sticker Encuesta) |
| **Historia 3:00 PM · Motivación y Pista** (`DAHdwkZrdXQ`) | ☀️ Crema `#FAF4EA` | Engagement intermedio + Tip para papás | `05_stories_pistas_3pm_30dias.csv` (30) y `06_stories_dinamica_motivacion.csv` (10) |

---

## 2. Cómo generar el mes completo en ~15 minutos (*Crear varios*)

1. Abre una plantilla (por ejemplo, **Plantilla Story 1 · Mañana Solo Texto**).
2. Ve al menú izquierdo: **Apps → Crear varios (Bulk Create) → Subir datos**.
3. Sube su CSV correspondiente desde `canva_lote/` (están en UTF-8 con acentos listos).
4. Haz clic derecho en cada texto de la plantilla → **Conectar datos**:
   - **Plantillas Mañana (1 y 2):** `dia_tag`, `nivel`, `area`, `titulo`, `enunciado`, `fuente`, `pie_story`. *(En la Plantilla 2, agrega columna de imagen o arrastra las 22 figuras Modo Día `*_prob.png` desde Subidos / `canva_lote/figuras/`).*
   - **Plantillas Tarde (3 y 4):** `dia_tag`, `nivel`, `area`, `titulo`, `respuesta`, `solucion`, `idea_clave`, `pie_story`. *(En la Plantilla 4, usa las 22 figuras Modo Noche `*_sol.png` que tienen trazos crema/dorado/menta).*
   - **Plantilla 3:00 PM (opcional):** sube `05_stories_pistas_3pm_30dias.csv` o `06_stories_dinamica_motivacion.csv`.
5. Haz clic en **Generar diseños** → **Compartir → Descargar → PNG (todas las páginas)** y guarda los ZIP dentro de `descargas_canva/`.
6. Corre el organizador automático:
   ```powershell
   python scripts/organizar_lote_canva.py
   ```
   Te arma `publicaciones_listas/dia_01/` hasta `dia_30/` con las carpetas `01_manana_930/`, `02_pista_1500/`, `03_noche_1930/` y un `stickers_y_horarios.txt` por día.

---

## 3. Nota importante sobre Stickers Interactivos de Instagram

Las **Encuestas**, **Cajas de Preguntas** y **Sliders** de Instagram **solo son interactivos si se agregan nativamente dentro de la app de Instagram** (o al publicar la historia). Por eso:
- En cada plantilla dejamos una **zona inferior despejada** (`y = 1390–1630 px`) con una pequeña leyenda guía (ej. *"VOTA AQUÍ ↓ (Coloca aquí el sticker de Encuesta de Instagram)"*).
- **Antes de generar el lote en Canva**, puedes cambiar ese texto guía por una frase limpia corta como `"VOTA AQUÍ ↓"` o `"RESPONDE EN LA CAJITA 👇"` (o borrar el paréntesis explicativo), y al subir la Story en Instagram colocas encima el sticker real en 5 segundos.
- Consulta el texto exacto de cada encuesta/pregunta día por día en `canva_lote/07_calendario_stories_30dias.csv`.
