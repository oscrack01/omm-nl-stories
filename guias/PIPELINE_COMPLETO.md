# Pipeline Completo de Historias Diarias — @omm_nl (30 Días · 9:16)

Sistema integral de diseño de marca y operación automatizable para `@omm_nl` en formato **Instagram Stories (`1080 × 1920 px`)**:
- **9:30 AM (☀️ Modo Día Crema `#FAF4EA`):** 2 historias — Nivel 1 Calentamiento + Nivel 2 Reto.
- **3:00 PM (💡 Engagement intermedio):** Historia de pista para papás (sin spoilers) o cápsula de motivación olímpica con encuesta/slider.
- **7:30 PM (🌙 Modo Noche Azul `#162D59`):** 2 historias — Soluciones paso a paso con diagramas nocturnos + caja dorada **Idea Clave** + encuesta de cierre.

---

## 1. Arquitectura completa del sistema

```mermaid
flowchart LR
    A["1. Fuentes OMM\n(fuentes_omm/*.pdf)"] --> B["2. Banco Maestro\n(banco_30_dias.json)"]
    B --> C["3. 44 Figuras OMMNL\n(22 Día + 22 Noche)"]
    B --> D["4. 8 CSVs Stories 9:16\n(canva_lote/*.csv)"]
    C --> E["5. 7 Plantillas en Canva\n(Brand Kit OMMNL)"]
    D --> E
    E --> F["6. Organizador Python\n(organizar_lote_canva.py)"]
    F --> G["7. Publicación Stories\n(Meta Business Suite + Stickers IG)"]
```

---

## 2. Por qué Historias de Instagram + Modo Día/Noche funciona tan bien

1. **Cero spoilers entre familias:** Al usar el **Sticker de Preguntas** en la Story 2 de la mañana (*"Escribe tu respuesta aquí · nadie la ve"*), cada familia responde en privado sin arruinar el problema a los demás — y esa respuesta privada dispara el alcance de tus historias en el algoritmo.
2. **Contraste visual Día / Noche alineado a tu identidad real:** Basado en la auditoría de tus proyectos en Canva (`GUIA_MARCA_OMMNL.md`), la mañana usa tu crema editorial `#FAF4EA` y la tarde-noche tu azul marino oficial `#162D59` con trazos crema/dorado/menta.
3. **Retención con el ciclo de 3 toques:**
   - **Día 0 (Destacada "Reto Diario"):** Publicas las 2 historias de bienvenida/guía para papás (`DAHdwvro5Yw` y `DAHdw0Ur2Oo`).
   - **Mañana (9:30 AM):** Reto 1 (encuesta de 1 tap) + Reto 2 (caja de respuestas).
   - **Tarde (3:00 PM):** Pista sin spoilers o frase motivacional (*"Pensar es tu superpoder"*) que reactiva a quienes lo vieron en la mañana.
   - **Noche (7:30 PM):** Soluciones breves + encuesta final (*2 de 2 / 1 de 2 / Aprendimos truco nuevo*).

---

## 3. Flujo semanal sin cuello de botella (~20 min al mes)

1. **Producción en lote (1 vez al mes, 15 min):** Corre **Canva Crear varios** sobre las 4 plantillas ya creadas en tu carpeta **`OMMNL · Reto Diario Stories (30 días)`** usando los CSVs `01` a `05` en `canva_lote/`.
2. **Organización automática (5 seg):** Descarga los ZIP en `descargas_canva/` y ejecuta `python scripts/organizar_lote_canva.py`.
3. **Publicación ágil:**
   - **Para las historias sin sticker (ej. Solución 1 de las 7:30 PM):** Programa todo el mes en **Meta Business Suite** (gratis, oficial de Meta).
   - **Para las historias con Encuesta / Pregunta interactiva:** Ten tu carpeta `publicaciones_listas/dia_XX/` sincronizada en Google Drive / iCloud en el celular del community manager — subir 2 historias y pegar el sticker del `stickers_y_horarios.txt` toma literalmente **45 segundos al día** (y una alarma recurrente a las 9:30 AM y 7:30 PM elimina el olvido).
   - *(Nota técnica: Meta / Instagram API aún no permite insertar stickers nativos interactivos de Encuesta o Caja de Preguntas vía programación externa; por eso la combinación óptima para máximo engagement es **diseño 100% automatizado en lote en Canva + publicación en 45 seg desde el celular** para los 2–3 frames que llevan encuesta).*

---

## 4. Documentación de referencia del proyecto

- **Auditoría y Sistema de Marca OMMNL 2026:** [GUIA_MARCA_OMMNL.md](GUIA_MARCA_OMMNL.md)
- **Guía Rápida de Canva (enlaces a plantillas + Bulk Create):** [GUIA_RAPIDA_CANVA.md](GUIA_RAPIDA_CANVA.md)
- **Catálogo completo de los 30 días (60 enunciados, pistas y soluciones):** [BANCO_30_DIAS_SOLUCIONES.md](BANCO_30_DIAS_SOLUCIONES.md)
