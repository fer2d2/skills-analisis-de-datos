# Skills de Analítica de Negocio para Consultores

**11 skills que convierten a Claude en un compañero de análisis para consultores de negocio — sin necesidad de saber SQL ni programar.**

Diseñadas para equipos **no técnicos** que trabajan con **Metabase conectado por MCP**. Implementan el marco del curso **"Gestión desde el dato"** de Radmas — ver [`FUNDAMENTOS-CURSO.md`](plugins/gestion-desde-el-dato/FUNDAMENTOS-CURSO.md) para la trazabilidad entre formación y herramienta.

> **Hilo conductor:** *un indicador que no provoca una acción es ruido.* Todo el conjunto gira alrededor del ciclo **Pregunta → Indicador → Acción → Resultado**.

> 📦 **Empaquetado como un único plugin para Claude Desktop.** Se distribuye con un *marketplace*: el equipo lo añade una vez e instala el plugin `gestion-desde-el-dato` → obtiene las 11 skills con activación automática. Ver **[INSTALACION-CLAUDE-DESKTOP.md](INSTALACION-CLAUDE-DESKTOP.md)**.

Cada skill combina dos cosas:

1. **Método socrático** — Claude no adivina ni dispara conclusiones: te hace las preguntas correctas para entender el negocio, el problema y la decisión que hay detrás. Y te enseña qué preguntas hacerle tú a tu cliente.
2. **Ejecución real en Metabase** — donde tiene sentido, la skill no se queda en la teoría: busca los datos, construye las consultas, crea las preguntas y monta los cuadros de mando directamente en Metabase a través del MCP.

---

## El viaje del consultor

Las skills están organizadas según las cuatro fases por las que pasa cualquier encargo de analítica. No hace falta usarlas en orden, pero esta es la lógica:

| Fase | Pregunta que responde | Skills |
|------|-----------------------|--------|
| **01 · Entender** | ¿Qué problema de negocio hay que resolver y para quién? | `metodo-socratico`, `comprension-del-negocio`, `objetivos-y-preguntas-clave` |
| **02 · Medir** | ¿Qué indicadores reflejan de verdad lo que importa? | `diseno-de-indicadores`, `arbol-de-metricas` |
| **03 · Analizar** | ¿Qué dicen los datos y por qué? | `analisis-guiado-metabase`, `investigacion-de-causas` |
| **04 · Comunicar** | ¿Cómo lo convierto en una decisión? | `cuadro-de-mando-metabase`, `storytelling-de-datos`, `informe-ejecutivo` |
| **05 · Sostener** | ¿Cómo consigo que se use cada semana? | `rutina-de-gestion` |

---

## Catálogo de skills

### 01 · Entender el negocio

| Skill | Para qué sirve |
|-------|----------------|
| **[metodo-socratico](plugins/gestion-desde-el-dato/skills/metodo-socratico/)** | El motor de preguntas. Antes de producir nada, ayuda a aclarar el problema real con preguntas guiadas. Las demás skills se apoyan en ella. |
| **[comprension-del-negocio](plugins/gestion-desde-el-dato/skills/comprension-del-negocio/)** | Construye un mapa del negocio del cliente: cómo gana dinero, quién decide, qué datos existen en Metabase. |
| **[objetivos-y-preguntas-clave](plugins/gestion-desde-el-dato/skills/objetivos-y-preguntas-clave/)** | Traduce objetivos estratégicos en preguntas de negocio que se pueden responder con datos. |

### 02 · Diseñar indicadores

| Skill | Para qué sirve |
|-------|----------------|
| **[diseno-de-indicadores](plugins/gestion-desde-el-dato/skills/diseno-de-indicadores/)** | Elige y define los KPIs correctos: definición, fórmula en lenguaje de negocio, meta, umbral y responsable. Evita métricas de vanidad. |
| **[arbol-de-metricas](plugins/gestion-desde-el-dato/skills/arbol-de-metricas/)** | Conecta el indicador principal con las palancas operativas que sí se pueden mover. |

### 03 · Analizar datos

| Skill | Para qué sirve |
|-------|----------------|
| **[analisis-guiado-metabase](plugins/gestion-desde-el-dato/skills/analisis-guiado-metabase/)** | De la pregunta de negocio al dato. Busca tablas, construye y ejecuta consultas en Metabase, e interpreta el resultado — todo sin que escribas SQL. |
| **[investigacion-de-causas](plugins/gestion-desde-el-dato/skills/investigacion-de-causas/)** | Cuando un indicador sube o baja de forma inesperada, diagnostica el porqué de forma estructurada. |

### 04 · Comunicar y decidir

| Skill | Para qué sirve |
|-------|----------------|
| **[cuadro-de-mando-metabase](plugins/gestion-desde-el-dato/skills/cuadro-de-mando-metabase/)** | Diseña y **construye** el dashboard en Metabase: jerarquía de métricas, layout y creación real de preguntas y panel. |
| **[storytelling-de-datos](plugins/gestion-desde-el-dato/skills/storytelling-de-datos/)** | Convierte los hallazgos en una narrativa que mueve a la acción. |
| **[informe-ejecutivo](plugins/gestion-desde-el-dato/skills/informe-ejecutivo/)** | Genera un resumen ejecutivo claro y accionable para dirección. |

### 05 · Sostener la cultura del dato

| Skill | Para qué sirve |
|-------|----------------|
| **[rutina-de-gestion](plugins/gestion-desde-el-dato/skills/rutina-de-gestion/)** | Convierte los indicadores y dashboards en una rutina viva: la reunión semanal, los roles (quién define / mide / actúa) y la gobernanza ligera. Evita el "dashboard cementerio". |

---

## Cómo se usan

No hace falta invocarlas con comandos. Describe tu tarea a Claude con tus palabras y él activará la skill adecuada:

```
Tú:     "Tengo una reunión con un cliente de retail que quiere mejorar
         la retención pero no tienen claro qué medir. ¿Por dónde empiezo?"
Claude: [activa metodo-socratico + comprension-del-negocio, te hace
         preguntas guiadas y construye el mapa del negocio]
```

```
Tú:     "Necesito un cuadro de mando de ventas para el comité de dirección"
Claude: [activa cuadro-de-mando-metabase, aclara el propósito con preguntas,
         busca los datos en Metabase y monta el dashboard real]
```

---

## Principios de diseño (comunes a todas)

1. **Primero entender, luego producir.** Ninguna skill entrega un resultado sin haber aclarado el problema. Si falta contexto, se hacen preguntas — pero pocas y bien elegidas, no un interrogatorio.
2. **Cero jerga técnica obligatoria.** El consultor habla en lenguaje de negocio. Si la skill usa Metabase por debajo, explica en cada paso qué está haciendo y por qué, en castellano llano.
3. **Las suposiciones se dicen en voz alta.** Lo que no se sabe se marca como supuesto explícito, nunca se asume en silencio.
4. **Degradación elegante.** Si no puedes dar toda la información, la skill dice qué está suponiendo y sigue adelante.
5. **El resultado es un artefacto de negocio reutilizable** — una ficha de indicador, una narrativa, un dashboard montado — no una respuesta de usar y tirar.

---

## Personalizar para un cliente concreto

Cada skill admite una carpeta `references/` donde puedes dejar contexto persistente de un cliente sin tocar el `SKILL.md`:

```
nombre-skill/
├── SKILL.md
└── references/
    ├── glosario-cliente.md      ← cómo llama el cliente a cada cosa
    ├── definiciones-kpi.md      ← fórmulas y metas acordadas
    └── reglas-de-negocio.md     ← umbrales, segmentos, excepciones
```

Claude las usará automáticamente cuando ejecute la skill.

---

## Validar las skills

```bash
python validar_skills.py
```

Comprueba el `marketplace.json`, el `plugin.json` y que cada skill tiene `SKILL.md`, frontmatter válido (`name` apto para empaquetar y coincidente con la carpeta, `description`) y las cuatro secciones obligatorias.

---

## Estructura del repositorio

```
.claude-plugin/marketplace.json        ← marketplace "radmas" (se añade en Claude Desktop)
plugins/gestion-desde-el-dato/
├── .claude-plugin/plugin.json         ← manifiesto del plugin
├── skills/                            ← las 11 skills (SKILL.md + references/ + assets/)
└── FUNDAMENTOS-CURSO.md               ← trazabilidad con el curso
README.md · INSTALACION-CLAUDE-DESKTOP.md · validar_skills.py
```

Instalación paso a paso en **[INSTALACION-CLAUDE-DESKTOP.md](INSTALACION-CLAUDE-DESKTOP.md)**.

---

*Versión 1.0 · Plugin para Claude Desktop · Capa de negocio sobre Metabase + MCP · Para consultores no técnicos*
