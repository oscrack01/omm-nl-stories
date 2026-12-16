# Automatización 100% Programada de Stories — `@omm_nl`

Publicación gratuita y 100% automática de las **152 Instagram Stories** (Día 0 → Día 30) usando **GitHub Actions + GitHub Pages + Meta Instagram Graph API oficial** (`graph.facebook.com/v22.0`).

---

## Qué ya está listo en esta carpeta
- `automatizacion/slides_jpg/` — Las **152 imágenes en JPEG sRGB (`1080×1920`, < 400 KB)** exactas que exige la API de Meta (incluyendo tus cambios en las slides 1 y 2).
- `automatizacion/slides/` — Respaldo en PNG sin pérdida (`1080×1920`).
- `automatizacion/publicar_stories_ig.py` — Publicador blindado: guarda estado tras cada Story (cero duplicados), reintenta errores 5xx, incluye diagnóstico `--check-auth` y respeta filas marcadas como `MANUAL`.
- `automatizacion/schedule_30_dias.csv` — Calendario exacto en hora de Monterrey (UTC-6).
- `.github/workflows/publicar_stories_omm.yml` — Workflow ya colocado en la ruta exacta de GitHub Actions con crons principales + crons de respaldo (absorbe retrasos de hasta 90 min).

---

## Guía de activación paso a paso (~15 minutos, 1 sola vez)

### Paso 1 — Subir el proyecto a GitHub y activar GitHub Pages (5 min)
1. Crea un repositorio **público** en GitHub (por ejemplo `omm-nl-stories`).
   *(Debe ser público para que GitHub Pages sea gratis y Meta pueda descargar los `.jpg` vía HTTPS.)*
2. Sube este proyecto (al menos las carpetas `.github/`, `automatizacion/`, `canva_lote/` y `banco_problemas/` + el archivo `.nojekyll` en la raíz):
   ```powershell
   git init
   git add .nojekyll .github automatizacion/slides_jpg automatizacion/publicar_stories_ig.py automatizacion/preparar_lote_stories.py automatizacion/schedule_30_dias.csv automatizacion/auto_respuestas_dm.json automatizacion/README_AUTOMATIZACION.md
   git commit -m "feat: 152 stories OMMNL y pipeline automatico"
   git branch -M main
   git remote add origin https://github.com/TU-USUARIO/omm-nl-stories.git
   git push -u origin main
   ```
3. En GitHub entra a **Settings → Pages**:
   - **Source:** `Deploy from a branch`
   - **Branch:** `main` · carpeta `/ (root)` → **Save**.
4. Espera 1–2 minutos y comprueba en tu navegador que abre esta imagen:
   `https://TU-USUARIO.github.io/omm-nl-stories/automatizacion/slides_jpg/001_D00_Bienvenida_1.jpg`

---

### Paso 2 — Fijar tu fecha de inicio real y URL pública (1 min)
Ejecuta este comando cambiando `--inicio` (fecha del Día 1) y `--base-url` (tu URL real de GitHub Pages):
```powershell
python automatizacion\preparar_lote_stories.py `
  --inicio 2026-12-20 `
  --base-url https://TU-USUARIO.github.io/omm-nl-stories/automatizacion/slides_jpg
```
*(Si quieres que Bienvenida + Guía del Día 0 salgan un día antes de `--inicio`, agrega `--dia0-antes`.)*

Sube el calendario actualizado:
```powershell
git add automatizacion/schedule_30_dias.csv automatizacion/auto_respuestas_dm.json
git commit -m "chore: fijar fecha de inicio y URL publica"
git push
```

---

### Paso 3 — Obtener `IG_USER_ID` e `IG_ACCESS_TOKEN` en Meta (8 min)
Como `@omm_nl` ya es **Cuenta Profesional vinculada a la Página de Facebook de OMMNL**, tienes la vía oficial más sólida (y **no necesitas pasar por App Review** mientras la app esté en modo Desarrollo y tú seas administrador):

#### Opción A (Recomendada — Token que NO caduca vía System User)
1. Entra a [business.facebook.com/settings](https://business.facebook.com/settings) (Configuración del negocio de OMMNL).
2. Ve a **Usuarios → Usuarios del sistema (System Users)** → **Agregar** (ej. `OMMNL Bot`, rol **Administrador**).
3. Clic en **Asignar activos**: asígnale la **Página de Facebook de OMMNL** (control total) y la **cuenta de Instagram `@omm_nl`**.
4. Crea una app gratuita de tipo **Empresa (Business)** en [developers.facebook.com/apps](https://developers.facebook.com/apps) y agrégale el producto **Instagram** (o **Facebook Login for Business**).
5. De vuelta en **Usuarios del sistema → OMMNL Bot → Generar nuevo token**:
   - Selecciona tu app.
   - Caducidad: **Nunca (Never)**.
   - Permisos: `instagram_basic`, `instagram_content_publish`, `pages_show_list`, `pages_read_engagement`.
   - Copia ese token → ese es tu **`IG_ACCESS_TOKEN`**.

#### Opción B (Más rápida — Token de 60 días en Graph API Explorer)
1. En [developers.facebook.com/tools/explorer](https://developers.facebook.com/tools/explorer) elige tu app, selecciona los permisos `instagram_basic`, `instagram_content_publish`, `pages_show_list`, `pages_read_engagement` y genera el User Access Token.
2. En **Access Token Debugger** (`developers.facebook.com/tools/debug/accesstoken`) haz clic en **Extend Access Token** → te da un token válido por **60 días** (suficiente para toda la temporada de 30 días).

#### Obtener tu `IG_USER_ID` (en 10 segundos)
En el mismo **Graph API Explorer** ejecuta `GET`:
```text
me/accounts?fields=name,instagram_business_account{id,username}
```
Copia el número dentro de `instagram_business_account.id` (empieza normalmente con `178414...`) → ese es tu **`IG_USER_ID`**.

---

### Paso 4 — Guardar los Secrets en GitHub y verificar con 1 clic (2 min)
1. En tu repositorio de GitHub ve a **Settings → Secrets and variables → Actions → New repository secret**:
   - `IG_USER_ID` → tu número `178414...`
   - `IG_ACCESS_TOKEN` → tu token de Meta
2. Ve a la pestaña **Actions → Publicar Stories Diarias OMMNL → Run workflow**:
   - Elige `modo: check-auth` → **Run workflow**.
3. Si el log muestra:
   - `[OK] Autenticacion Meta ... username=@omm_nl`
   - `[OK] Imagen de prueba accesible ... HTTP 200 | image/jpeg`
   ¡Todo está 100% conectado y listo! Los 30 días saldrán solos en sus horarios de Monterrey (`9:00 / 9:30 AM`, `3:00 PM`, `7:30 PM`).

---

## Cómo combinar automático + stickers/música manual en días clave
Si algún día (por ejemplo Día 1, 7, 15 o 30) quieres subir tú manualmente una Story desde tu celular para ponerle **Encuesta nativa + canción en tendencia**:
1. Abre `automatizacion/schedule_30_dias.csv`.
2. En esa fila cambia `PENDIENTE` por `MANUAL` (y haz `git push`).
3. El bot se saltará exactamente esa diapositiva sin tocar el resto del calendario.

## Horarios configurados (Hora Monterrey · UTC-6)
| Bloque | Hora Monterrey | Cron principal + respaldo | Qué publica |
| :--- | :--- | :--- | :--- |
| Día 0 | `09:00 AM` | `0 15 * * *` | Bienvenida + Guía (`001`, `002`) |
| Mañana | `09:30 AM` | `30 15 * * *` + `5 16 * * *` | Nivel 1 Calentamiento + Nivel 2 Reto (crema) |
| Tarde | `03:00 PM` | `0 21 * * *` + `35 21 * * *` | **HINT** / Motivación del día (crema) |
| Noche | `07:30 PM` | `30 1 * * *` + `5 2 * * *` | Soluciones paso a paso + Idea Clave (azul) |
