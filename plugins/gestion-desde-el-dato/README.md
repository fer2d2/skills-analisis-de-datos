# Plugin: gestión desde el dato

Plugin de Claude con **11 skills de analítica de negocio** para consultores **no técnicos** que trabajan con **Metabase** (vía MCP). Implementa el curso *"Gestión desde el dato"* de Radmas.

Una vez instalado, las skills se activan automáticamente al describir la tarea (no hace falta invocarlas). Para invocación manual usan el prefijo del plugin: `/gestion-desde-el-dato:<skill>`.

## Skills incluidas

| Fase | Skills |
|------|--------|
| Entender | `metodo-socratico`, `comprension-del-negocio`, `objetivos-y-preguntas-clave` |
| Medir | `diseno-de-indicadores`, `arbol-de-metricas` |
| Analizar | `analisis-guiado-metabase`, `investigacion-de-causas` |
| Comunicar | `cuadro-de-mando-metabase`, `storytelling-de-datos`, `informe-ejecutivo` |
| Sostener | `rutina-de-gestion` |

## Instalación

Ver **[../../INSTALACION-CLAUDE-DESKTOP.md](../../INSTALACION-CLAUDE-DESKTOP.md)**. En resumen: añade el marketplace `radmas` (desde el repo de GitHub) en Claude Desktop → Customize → Plugins, e instala este plugin.

## Marco conceptual

Ver [`FUNDAMENTOS-CURSO.md`](FUNDAMENTOS-CURSO.md): el mapa entre los módulos del curso y las skills, y las reglas comunes (ciclo Pregunta → Indicador → Acción → Resultado, SMART, GQM, Dashboard Cementerio, etc.).
