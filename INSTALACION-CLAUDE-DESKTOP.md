# Instalación en Claude (subida por ZIP)

Estas 11 skills van empaquetadas como **un único plugin** (`gestion-desde-el-dato`). En **Claude Enterprise** la integración con *marketplaces* de GitHub no está disponible, así que el plugin se distribuye **subiéndolo como archivo ZIP**.

Para que Claude lo acepte, el `plugin.json` tiene que estar en la **raíz del ZIP**. Este repositorio ya está montado así: **el repo _es_ el plugin** (`.claude-plugin/plugin.json` en la raíz), de modo que basta comprimir el contenido del repo.

> **Requisitos:** plan que permita subir plugins/skills (Enterprise, Team, Max o Pro según tu organización). La conexión a Metabase se hace aparte, por MCP (ver el último apartado).

---

## Paso 1 · Generar el ZIP (lo hace el administrador, una vez por versión)

Desde la raíz del repositorio:

```bash
python empaquetar.py
```

Esto crea `gestion-desde-el-dato.zip` con la estructura correcta (`plugin.json` en la raíz del archivo).

> Si prefieres hacerlo a mano, comprime **el contenido** de la carpeta del repo (no la carpeta que lo contiene), asegurándote de que en la raíz del ZIP quedan `/.claude-plugin/plugin.json` y `/skills/…`. **No** metas dentro `.git/` ni el propio `.zip`.

Estructura esperada dentro del ZIP:

```
.claude-plugin/
  plugin.json            ← manifiesto del plugin (DEBE estar en la raíz del ZIP)
skills/                  ← las 11 skills
  metodo-socratico/SKILL.md
  ...
FUNDAMENTOS-CURSO.md
README.md
```

---

## Paso 2 · Subir el plugin en Claude

1. Abre **Claude** (Desktop o web) con tu cuenta de la organización.
2. Ve a **Customize / Personalizar → Plugins** (o **Capabilities**, según la versión).
3. En **Personal plugins**, pulsa **“+”** y elige la opción de **subir / instalar desde archivo** (upload).
4. Selecciona el `gestion-desde-el-dato.zip` del Paso 1.

Claude leerá el `plugin.json` de la raíz del ZIP e instalará el plugin con sus 11 skills.

> Si sale el error **“falta el fichero plugin.json”**, casi siempre es porque el ZIP se generó comprimiendo la *carpeta contenedora* en lugar de su contenido, y `plugin.json` quedó en un subnivel. Vuelve al Paso 1 y usa `python empaquetar.py`.

---

## Paso 3 · Usarlo

Las 11 skills quedan disponibles. Aparecen al escribir **“/”** o en el menú **“+”**, y —lo más importante— **Claude las activa solo** cuando la conversación lo pide. Por ejemplo:

```
"Tengo una reunión con un cliente que quiere mejorar la retención
 pero no saben qué medir."
   → Claude activa metodo-socratico + comprension-del-negocio

"Móntame un cuadro de mando de ventas para el comité de dirección."
   → Claude activa cuadro-de-mando-metabase
```

> Para invocarlas a mano se usan con el prefijo del plugin: `/gestion-desde-el-dato:metodo-socratico`. Para el uso normal no hace falta: basta describir la tarea.

---

## Paso 4 · Actualizaciones

No hay sincronización automática (no es un marketplace). Para publicar una versión nueva:

1. Sube el número de `version` en `.claude-plugin/plugin.json`.
2. Ejecuta `python validar_skills.py` para comprobar que todo sigue correcto.
3. Genera el ZIP con `python empaquetar.py`.
4. Distribuye el nuevo `gestion-desde-el-dato.zip` al equipo, que lo vuelve a subir (Paso 2), reemplazando la versión anterior.

---

## Conexión con Metabase (MCP)

El plugin aporta el **conocimiento** (cómo pensar, qué preguntar, cómo diseñar). Para que las skills **actúen** sobre Metabase (buscar datos, crear preguntas, montar dashboards) hace falta el **conector MCP de Metabase** activo en la misma cuenta de Claude. Las skills ya están escritas para usar esas tools (`search`, `read_resource`, `construct_query`, `execute_query`, `create_question`, `create_dashboard`, etc.) cuando están disponibles. Si el MCP no está conectado, las skills siguen funcionando en modo asesor (especificaciones, fichas, narrativas) y avisan de lo que no pueden ejecutar.

---

## Alternativa rápida: probar en local (Claude Code)

Para validar el plugin antes de distribuirlo, desde Claude Code en la raíz del repo:

```bash
claude --plugin-dir .
```

Y dentro, `/reload-plugins` para recargar cambios. Útil para iterar antes de empaquetar.

---

## Cambiar el nombre (opcional)

- Edita `name` en `.claude-plugin/plugin.json` (cambia también el prefijo de invocación).
- Tras cualquier cambio, ejecuta `python validar_skills.py` y vuelve a generar el ZIP con `python empaquetar.py`.
