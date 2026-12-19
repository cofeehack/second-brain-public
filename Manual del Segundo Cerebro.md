---
tags:
  - manual
  - segundo-cerebro
fecha: 2026-12-18
---

# Manual del Segundo Cerebro — Empieza Aquí

> [!info] Fecha de este manual
> 18 de diciembre de 2026. Si algo cambia, pide actualizar esta nota.

## 1. Qué es esto en palabras simples

Tu bóveda de Obsidian es tu **cuaderno central**. Ahí guardas notas, ideas, tareas y proyectos. Un **agente** (un programa de inteligencia artificial que corre en la terminal) te ayuda a ordenar y revisar esas notas.

La idea del curso **Second Brain Alex** es:

1. Capturas rápido lo que piensas en una **nota diaria**.
2. Una vez por semana, una **revisión** mueve cada idea a su lugar correcto.
3. Todo queda **respaldado** (GitHub y, más adelante, Google Cloud).

No necesitas saber inglés para usarlo. El agente entiende español. Las notas del curso están en inglés o traducidas; este manual te dice qué es cada una sin tener que leerlas todas.

## 2. El orden de tus notas (según tu carpeta "Second Brain Alex")

Estas son las notas y carpetas que ves en `01 MAC_M5/Second Brain  Alex`. Están en el orden lógico del curso:

| Orden | Nota o carpeta | Qué es, en simple |
|---|---|---|
| 0 | `Configuración de la bóveda.md` | Resumen de cómo Alex configuró su bóveda: áreas, proyectos, tableros y notas diarias. |
| 0 | `Atajos.md` | Atajos de teclado de Obsidian que usa Alex. |
| 1 | `00 MY VAULT.md` | El mapa de tu bóveda y una propuesta de organización por carpetas. |
| 2 | `1 Curso obsidian.md` | La idea general del curso: segundo cerebro + agentes. |
| 3 | `2 Vault Setup.md` | Cómo se organiza la bóveda: **Áreas** (temas permanentes) y **Proyectos** (trabajo con fin). |
| 4 | `2.2 Agents Setup.md` | Cómo se crea el archivo `AGENTS.md` y la carpeta `Agents/` (agentes, habilidades, plantillas, scripts). |
| 5 | `3 Automations.md` | Revisión de notas diarias y notas de voz. La parte de voz **no aplica a tu caso** (ver sección 6). |
| 6 | `4 remote integration.md` | Captura desde el celular y herramientas remotas (Claude remoto, Codex, OpenClaw, Hermes). Es **opcional**; puedes saltarla. |
| 7 | `5 pi Vault Agent.md` | El agente local `./vault-agent`: cómo se usa y cómo se arregló para tu Mac. |
| 8 | `6 resen.md` | Una revisión anterior de lo que faltaba o fallaba. Ya se resolvió lo más importante (ver sección 3). |
| — | `Git y sync/` | Notas de respaldo: Git, copia de seguridad en Google Cloud (GCS), sincronización. |
| — | `Plugins/` y `Plugins obsidian/` | Apariencia de Obsidian (tema, íconos, complementos, estilos). Es cosmético, no urgente. |
| — | `Agents/` | Notas sobre cómo funciona la carpeta de agentes. |

**Consejo:** no leas todo de una vez. Empieza por `5 pi Vault Agent.md` y este manual.

## 3. Qué está listo hoy (18-dic-2026)

- **Estructura de la bóveda:** `Agents/` tiene `skills/`, `references/`, `pi-vault-agent/`, `scripts/`, `Templates/` y `daily-review.md`, en el mismo orden que la librería del curso.
- **Archivo raíz `AGENTS.md`:** es el archivo completo del curso (antes era un resumen corto que no coincidía). Los agentes lo leen automáticamente desde la raíz.
- **Plantilla diaria:** `Agents/Templates/Daily Note.md` ya está limpia y crea cada nota diaria con `review_status: unprocessed`.
- **Habilidad de revisión diaria:** `Agents/skills/daily-note-review/SKILL.md` está enlazada en `.claude/skills/` y `.agents/skills/`.
- **Revisión diaria del curso:** `Agents/daily-review.md` es la versión oficial del curso (se reemplazó la traducción vieja con errores).
- **Scripts limpios:** borré respaldos viejos (`.bak`), corregí la carpeta `__pycache__` y quité una copia duplicada de `sync_vault_gcs.sh`.
- **Respaldo en GitHub:** la bóveda está en un repositorio **privado**: `https://github.com/cofeehack/my-vault` (rama `main`). Es tu red de seguridad principal.
- **Sin repositorio escondido:** quité un `.git` accidental dentro de `Agents/` que estorbaba.

## 4. Lo que falta o está pendiente

1. **Copia en Google Cloud (GCS):** el script `Agents/scripts/sync_vault_gcs.sh` ya apunta a tu proyecto real (`obsidiansync-488500`) y al bucket `gs://obsidiansync-488500-vault`. Pero Google rechazó crear el bucket porque **la facturación está apagada** en ese proyecto. Para activarlo:
   - Entra a https://console.cloud.google.com con tu cuenta.
   - Activa la facturación en el proyecto `obsidiansync-488500` (Google da una capa gratuita; solo pide tarjeta para verificar).
   - Luego pide en terminal crear el bucket o pídelo a un agente:
     `gcloud storage buckets create gs://obsidiansync-488500-vault --project=obsidiansync-488500 --location=US --uniform-bucket-level-access`
   - Después: `bash Agents/scripts/sync_vault_gcs.sh push --dry-run` (simulación) y `bash Agents/scripts/sync_vault_gcs.sh push` (copia real).
   - Mientras tanto, **tu respaldo ya funciona por GitHub**.
2. **`pi` / `./vault-agent`:** ya funciona sin cuota: por defecto usa el modelo local de LM Studio (gratis, sin límite de solicitudes). Solo necesita que LM Studio esté abierto. Ver sección 7.
3. **Notas diarias pendientes (revisadas el 18-dic-2026):** las 12 notas con `review_status: unprocessed` estaban vacías o solo tenían texto de prueba ("DD", "hola", "Bueno saludos..."). No había ideas que mover. Se marcaron como `processed` con `reviewed_on: 2026-12-18`. La única nota antigua con una tarea real (`2026-11-05.md`) ya se cumplió: la carpeta `Areas/Family/Sara Hija/Piano/` y el archivo `Programa de estudio de piano.md` ya existen.
4. **Notas raras en `Daily/`:** `Sin título.md` (imagen pegada y la palabra "Dolor") y `2026-11-05.md` (comentarios `#` en la cabecera) se eliminaron. Quedan vacías `2026-10-28.md` y `2026-11-11.md`; puedes borrarlas también si quieres.
5. **Carpeta `Agents/references/`:** está vacía. Es opcional; solo falta el ejemplo de tablero Kanban del curso.
6. **`CLAUDE.md`:** está vacío. Solo importa si algún día usas la herramienta "Claude Code"; para el agente `pi` no es necesario.

## 5. Cómo trabajar cada día (flujo simple)

### ¿Para qué sirve la nota diaria?

- Es tu **buzón de entrada** del día. Ahí escribes rápido lo que se te ocurre: tareas, ideas, enlaces, recordatorios. No tienes que decidir en qué carpeta va cada cosa.
- **Obsidian la crea automáticamente cuando pulsas `⌘⇧D`** (o eliges "Abrir la nota diaria de hoy"): le pone la fecha (`Daily/2026-12-18.md`) y la plantilla con `review_status: unprocessed`. No aparece sola cada día ni se escribe sola: tú la abres y escribes.
- **Una vez por semana (los domingos sirve), la revisas con el agente.** El agente lee cada nota con `review_status: unprocessed` y copia cada idea a su lugar: `Projects/...` si es de un proyecto, `Areas/...` si es de un tema de vida, o la deja en la nota diaria si es una reflexión o si no está claro. Al terminar marca la nota como `review_status: processed` y `reviewed_on: fecha` para no volver a leerla.
- Las notas diarias **no se borran** en la revisión: se conservan como registro de lo que pensaste ese día. Lo que se copia es la idea a la carpeta correcta.
- **Ejemplo:** escribes `- [ ] comprar termo`. El agente busca una nota existente en `Areas/Shop/` y copia la tarea ahí. Si no hay nota adecuada, la deja en la nota diaria y te avisa.

### a) Escribir tus ideas (captura diaria)

1. Abre Obsidian.
2. Pulsa `⌘⇧D` (o `⌥D`) para abrir o crear la **nota diaria de hoy**. Se guarda en `Daily/` con fecha tipo `2026-12-18.md`.
3. Escribe libremente: ideas, tareas, apuntes, enlaces. Usa `- [ ] tarea` para tareas.
4. No toques las propiedades de arriba (`review_status`, `reviewed_on`). No agregues comentarios con `#` en esa parte. Si algo se daña, la revisión no encontrará la nota.

### b) Revisión semanal (los domingos sirve)

1. Abre **LM Studio** (el servidor local del agente).
2. Abre la terminal (Terminal o iTerm).
3. Entra a la bóveda: `cd ~/Documents/"My Vault"`.
4. Ejecuta el agente: `./vault-agent`.
5. Pídele en español, por ejemplo:
   `Lee Agents/skills/daily-note-review/SKILL.md y revisa mis notas diarias pendientes.`
6. El agente lee cada nota con `review_status: unprocessed`, copia las ideas a su carpeta correcta y marca la nota como `review_status: processed` y `reviewed_on: fecha`.
7. Si quieres usar Gemini u otro modelo, mira la sección 7.

### c) Guardar los cambios en GitHub

Obsidian guarda cada nota en tu computadora al instante, pero eso **no** es un respaldo. Para subir los cambios a GitHub mira el recordatorio de la **sección 8**.

## 6. Cosas que NO aplican a tu caso (no usas iPhone)

No te preocupes por estas partes; puedes ignorarlas sin miedo:

- **Notas de voz de Apple / Voice Memos:** el curso usa el iPhone para grabar notas de voz, que se sincronizan con la Mac y un script las transcribe. Tú no usas iPhone, así que **no uses nada de esto**:
  - No ejecutes `Agents/scripts/voice-memo-ingest/`.
  - No necesitas la carpeta `Voice/`.
  - No necesitas el token de HuggingFace (`.env`) ni el permiso "Acceso total al disco".
  - Los archivos existen porque vienen del curso, pero no estorban. Puedes dejar la carpeta `Agents/scripts/.venv` (1.5 GB) sin miedo; está excluida de los respaldos.
- **Atajos de Apple / automatizaciones del iPhone:** no aplican.
- **`4 remote integration.md` (captura remota desde el celular):** puedes saltarla por ahora. No es necesaria para empezar.
- **Obsidian Sync (de pago):** no es obligatorio; tu respaldo es GitHub (y luego Google Cloud).
- **Plugins y apariencia:** no son urgentes. Puedes personalizar Obsidian cuando quieras.

## 7. El agente `pi` (Vault Steward) — cómo se usa y qué hacer si falla

- **Qué es:** un agente que vive en la terminal y trabaja directamente en tu bóveda. Sigue las reglas de `AGENTS.md` y `Agents/pi-vault-agent/APPEND_SYSTEM.md`.
- **Cómo se lanza:** desde la raíz de la bóveda:
  - `./vault-agent` → chat interactivo.
  - `./vault-agent "agrega a mi nota diaria de hoy: comprar café"` → una orden directa y termina.
  - `./vault-agent -c` → continúa la conversación anterior.
  - `./vault-agent -r` → muestra una lista de sesiones para elegir.
- **Con qué modelo trabaja:** `launch.sh` usa por defecto el modelo local `qwen/qwen3.8-27b` que corre en tu computadora con **LM Studio** (gratis, sin límite de solicitudes). Para que funcione, LM Studio tiene que estar abierto y con su servidor local encendido. No se tocó tu configuración global de pi.
- **Si quieres usar Gemini u otro modelo:** se cambia solo para ese lanzamiento, sin editar nada:
  ```bash
  VAULT_AGENT_PROVIDER=google VAULT_AGENT_MODEL=gemini-3-flash-preview ./vault-agent
  ```
- **El error "quota exceeded / 429" con Google:** no es una falla tuya. Google da **20 solicitudes gratis al día** en `gemini-3-flash` y el día se agotó. Se arregla solo al día siguiente. Para quitar ese tope hay que activar la facturación en Google Cloud (se paga por uso, muy poco). Con el modelo local ese error no existe.
- **El modelo local es más lento** que Gemini (segundos por respuesta en vez de casi instantáneo), pero no gasta datos ni tiene cuota. Si una tarea no sale bien con el local, prueba esa misma tarea con Gemini cuando tengas cupo.

## 8. Respaldos (Git y Google Cloud)

- **GitHub (listo):** tu respaldo del texto. El repositorio es privado: `https://github.com/cofeehack/my-vault` (rama `main`).
- **Recordatorio: ¿cómo se guardan los cambios?**
  - Obsidian guarda cada nota en tu Mac automáticamente, pero eso **no** es respaldo ni historial. Para enviar los cambios a GitHub tienes dos formas.
  - **Forma fácil (pedírselo al agente):**
    1. Abre LM Studio y la terminal.
    2. Entra a la bóveda: `cd ~/Documents/"My Vault"`.
    3. Ejecuta `./vault-agent` y escribe: `Guarda y sube mis cambios a GitHub`.
    4. El agente ejecuta los tres pasos de abajo por ti.
  - **Forma manual (cuatro comandos):**
    ```bash
    cd ~/Documents/"My Vault"
    git status                              # ver qué cambió (opcional)
    git add -A                              # preparar todos los cambios
    git commit -m "Update 2026-12-18"      # guardar una versión (pon la fecha de hoy)
    git push                                # subir a GitHub
    ```
    - `git status`: muestra archivos nuevos, modificados o borrados. Míralo antes de guardar, sobre todo si hay borrados que no hiciste a propósito.
    - `git add -A`: marca todos los cambios para guardarlos.
    - `git commit -m "..."`: guarda una foto de la bóveda en tu Mac. No pide contraseña porque en esta bóveda se desactivó la firma SSH de Git.
    - `git push`: sube esa foto a GitHub. Si no hay conexión, el commit ya quedó guardado en tu Mac y puedes subirlo después.
  - **Si un archivo se dañó o se borró por error:** pídeselo al agente: `Recupera el archivo X con git`. Antes de hacer `git push`, también puedes usar `git restore -- <archivo>` si el borrado aún no se guardó con commit.
  - **En otra Mac:** `git clone https://github.com/cofeehack/my-vault.git`.
  - **Nota:** las imágenes, PDF y audio no van a GitHub por `.gitignore`; esos van a Google Cloud.
- **Google Cloud (pendiente por facturación):** ver sección 4.
  - Subir: `bash Agents/scripts/sync_vault_gcs.sh push`
  - Bajar: `bash Agents/scripts/sync_vault_gcs.sh pull`
  - Simular antes: agrega `--dry-run`.

## 9. Atajos útiles de Obsidian

| Atajo | Qué hace |
|---|---|
| `⌘⇧D` o `⌥D` | Abrir o crear la nota diaria de hoy. |
| `⌘⇧V` | Doblar o desplegar las propiedades (la cabecera con `---`) de la nota. |
| `⌘⇧B` | Mostrar u ocultar la barra lateral izquierda. |
| `⌘P` | Abrir la paleta de comandos (buscar cualquier acción). |
| `⌘O` | Abrir rápido una nota por nombre. |
| `⌘,` | Abrir la configuración de Obsidian. |
| `⌘Y` | Buscar texto (Omnisearch). |

## 10. Diccionario de inglés para no perderte

| Palabra en inglés | Significado sencillo |
|---|---|
| Vault | Bóveda (todo tu cuaderno en Obsidian). |
| Daily note | Nota diaria. |
| Review | Revisión (ordenar notas pendientes). |
| Frontmatter / Properties | Propiedades (la cabecera YAML con `---` al inicio). |
| Template | Plantilla. |
| Skill | Habilidad (instrucción para el agente). |
| Agent | Agente (IA que trabaja en la terminal). |
| Backup | Copia de seguridad. |
| Commit | Guardar una versión en Git. |
| Push / Pull | Subir / bajar cambios a GitHub. |
| Bucket | Canasta de archivos en Google Cloud. |
| Sync | Sincronizar. |
| Workflow | Flujo de trabajo. |
| Shortcut / Hotkey | Atajo de teclado. |
| Repo / Repository | Repositorio (lugar donde se guarda el historial del proyecto). |

## 11. Primeros pasos recomendados (para hoy)

1. Lee este manual completo (ya lo estás haciendo).
2. Abre `5 pi Vault Agent.md` si quieres entender el agente.
3. Escribe algo en tu nota diaria de hoy (`Daily/2026-12-18.md`) con `⌘⇧D`.
4. Pide la revisión de notas diarias con `./vault-agent` (con LM Studio abierto).
5. Guarda y sube tus cambios a GitHub (sección 8, "Recordatorio").
6. Activa la facturación de Google Cloud cuando tengas un momento y crea el bucket (sección 4). Así tendrás también las imágenes y adjuntos respaldados.
