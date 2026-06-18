# Instalación en Claude Desktop

Estas 11 skills van empaquetadas como **un único plugin** (`gestion-desde-el-dato`) que se distribuye a través de un **marketplace**. Tu equipo añade el marketplace una vez e instala el plugin: con eso obtienen las 11 skills, que se activan automáticamente según lo que pidan.

> **Requisitos:** plan **Pro, Max, Team o Enterprise**. La conexión a Metabase se hace aparte, por MCP (ver el último apartado).

---

## Paso 1 · Publicar el repositorio en GitHub (una sola vez, lo hace el administrador)

El marketplace tiene que vivir en un repositorio git accesible para el equipo (GitHub, GitLab, etc.).

```bash
cd data-analytics-skills
git init
git add .
git commit -m "Plugin gestion-desde-el-dato v1.0.0"
git branch -M main
git remote add origin https://github.com/<tu-org>/gestion-desde-el-dato.git
git push -u origin main
```

> Si el repo es **privado**, el equipo necesita acceso de lectura. Para un marketplace interno, un repo privado de la organización es lo habitual.

La estructura que GitHub debe contener (ya está montada en este repo):

```
.claude-plugin/
  marketplace.json                      ← define el marketplace "radmas"
plugins/
  gestion-desde-el-dato/
    .claude-plugin/plugin.json          ← define el plugin
    skills/                             ← las 11 skills
      metodo-socratico/SKILL.md
      ...
    FUNDAMENTOS-CURSO.md
```

---

## Paso 2 · Añadir el marketplace en Claude Desktop (cada consultor, una vez)

1. Abre **Claude Desktop**.
2. En la barra lateral, abre el menú **Customize** (Personalizar).
3. Ve a la pestaña **Plugins**.
4. En **Personal plugins**, pulsa el botón **“+”** y elige **Add marketplace**.
5. Selecciona **Add from a repository** e introduce la URL del repo de GitHub del Paso 1.

Claude sincronizará el marketplace `radmas` y verá el plugin disponible.

---

## Paso 3 · Instalar el plugin

1. En la misma pestaña **Plugins**, busca **gestion-desde-el-dato** dentro del marketplace `radmas`.
2. Pulsa **Install**.

Listo. Las 11 skills quedan disponibles. Aparecen al escribir **“/”** o en el menú **“+”**, y —lo más importante— **Claude las activa solo** cuando la conversación lo pide. Por ejemplo:

```
"Tengo una reunión con un cliente que quiere mejorar la retención
 pero no saben qué medir."
   → Claude activa metodo-socratico + comprension-del-negocio

"Móntame un cuadro de mando de ventas para el comité de dirección."
   → Claude activa cuadro-de-mando-metabase
```

> Las skills de un plugin van con su prefijo: para invocarlas a mano se escriben como `/gestion-desde-el-dato:metodo-socratico`. Para el uso normal no hace falta: basta describir la tarea.

---

## Paso 4 · Actualizaciones

Cuando publiques una versión nueva (subes el `version` en `plugin.json` y `marketplace.json` y haces `git push`), cada consultor la recibe actualizando el marketplace desde la misma pestaña **Plugins** (o con `/plugin marketplace update` en Claude Code).

---

## Conexión con Metabase (MCP)

El plugin aporta el **conocimiento** (cómo pensar, qué preguntar, cómo diseñar). Para que las skills **actúen** sobre Metabase (buscar datos, crear preguntas, montar dashboards) hace falta el **conector MCP de Metabase** activo en la misma cuenta de Claude. Las skills ya están escritas para usar esas tools (`search`, `read_resource`, `construct_query`, `execute_query`, `create_question`, `create_dashboard`, etc.) cuando están disponibles. Si el MCP no está conectado, las skills siguen funcionando en modo asesor (especificaciones, fichas, narrativas) y avisan de lo que no pueden ejecutar.

---

## Alternativa rápida: probar sin marketplace (Claude Code)

Para validar el plugin antes de publicarlo, desde Claude Code:

```bash
claude --plugin-dir ./plugins/gestion-desde-el-dato
```

Y dentro, `/reload-plugins` para recargar cambios. Útil para iterar antes de hacer el `git push`.

---

## Cambiar los nombres (opcional)

- **Plugin:** edita `name` en `plugins/gestion-desde-el-dato/.claude-plugin/plugin.json` (cambia también el prefijo de invocación) y renombra la carpeta para que coincidan.
- **Marketplace:** edita `name` en `.claude-plugin/marketplace.json`.
- Tras cualquier cambio, ejecuta `python validar_skills.py` para comprobar que sigue todo correcto.
