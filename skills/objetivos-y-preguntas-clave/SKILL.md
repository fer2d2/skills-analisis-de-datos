---
name: objetivos-y-preguntas-clave
description: Úsala cuando el cliente expresa objetivos estratégicos vagos ("crecer", "mejorar la experiencia", "vender más") y hay que traducirlos en preguntas de negocio concretas y métricas candidatas antes de tocar ningún dashboard.
---

# Objetivos y preguntas clave

Esta skill convierte deseos en decisiones. El cliente llega con objetivos borrosos; tú los conviertes en una cadena limpia y defendible:

**Objetivo → Pregunta de decisión → Métrica candidata → ¿Existe el dato en Metabase?**

Esa cadena Objetivo → Pregunta → Métrica tiene nombre y respaldo académico: es el método **GQM (Goal → Question → Metric, Basili 1984)**, el framework más directo para construir indicadores. La idea que lo sostiene: del objetivo (Goal) bajas a las preguntas que tendrías que responder para saber si lo cumples (Question), y de cada pregunta a la métrica que la contesta (Metric). **Si no puedes formular la pregunta intermedia, probablemente la métrica que estás midiendo no te sirve.** Por eso nunca se salta de objetivo a métrica directamente.

Si te saltas esta cadena y vas directo a "te monto un dashboard", acabarás con una pantalla bonita que nadie usa para decidir nada. El trabajo de verdad pasa aquí, antes de pintar el primer gráfico.

> Esta skill se apoya en los frameworks del curso "Gestión desde el dato" (ver `FUNDAMENTOS-CURSO.md` en la raíz): **GQM** para diseñar cada indicador, y como marcos complementarios **Balanced Scorecard** (Kaplan & Norton, 1992) para definir qué áreas estratégicas medir y **OKR** (Doerr, 1999) para fijar objetivos trimestrales por equipo. No son excluyentes: Balanced Scorecard marca la visión de dirección, OKR aterriza los objetivos del trimestre y GQM diseña el indicador concreto. Detalle y ejemplos en `references/de-objetivo-a-pregunta.md`.

## Cuándo usarla

Úsala al principio de cualquier encargo de analítica, en cuanto aparezca alguna de estas señales:

- El cliente describe lo que quiere con verbos de deseo y sin número: "queremos crecer", "mejorar la retención", "que el equipo comercial sea más eficiente", "entender mejor a nuestros clientes".
- Te piden "un dashboard" o "unos KPIs" pero nadie ha dicho qué decisión se va a tomar con ellos.
- Hay varios objetivos sobre la mesa y no está claro cuál es prioritario ni cómo se relacionan.
- Existe la sospecha (o el miedo) de que los datos para medir lo que se quiere no existan todavía.

**No la uses** cuando los objetivos ya están traducidos a preguntas y métricas claras y validadas: en ese caso salta directamente a `diseno-de-indicadores`. Tampoco es el sitio para diseñar la fórmula exacta de cada métrica (eso es la siguiente skill); aquí solo identificamos la métrica *candidata*.

## Proceso

1. **Recoger los objetivos en bruto, con las palabras del cliente.** Antes de mejorar nada, escucha y transcribe literal. Si el cliente dice "queremos fidelizar más", anótalo tal cual, entre comillas. No lo corrijas todavía: la formulación original contiene pistas sobre lo que de verdad le quita el sueño. Reúne todos los objetivos que haya, numéralos y confirma que la lista está completa con una pregunta de cierre: "¿Hay algún otro objetivo importante que no hayamos puesto?". Si el cliente suelta diez cosas, ayúdale a agruparlas; rara vez hay más de tres o cuatro objetivos reales.

2. **Reformular cada objetivo a forma medible (OKR ligero).** Un objetivo útil tiene horizonte temporal, una referencia y una dirección de mejora. Convierte "crecer" en algo como *Objetivo: aumentar los ingresos recurrentes. Resultado clave: pasar de 100k€ a 130k€ de MRR antes de diciembre*. La plantilla es **Objetivo (cualitativo, inspirador) + 1-3 Resultados clave (cuantitativos, con fecha)**. Si no conoces los números de partida, déjalos como supuesto explícito (`[supuesto: punto de partida ~100k€, pendiente de confirmar]`) en vez de inventarlos. Marca cada objetivo reformulado como propuesta a validar, no como verdad.

3. **Generar 2-4 preguntas de decisión por objetivo (la "Q" del GQM).** Este es el eslabón intermedio del GQM y el que la gente se salta. Una buena pregunta de negocio empieza por "¿cuánto / qué / quién / por qué / dónde", obliga a una decisión y tiene respuesta accionable. Mal: "¿Cómo va la retención?" (curiosidad, no lleva a nada). Bien: "¿Qué segmento de clientes se da de baja más rápido en sus primeros 90 días, para decidir dónde reforzamos el onboarding?". Cada pregunta debe poder terminar la frase "...para decidir si...". Si una pregunta no obliga a hacer o dejar de hacer algo, descártala o reformúlala. Genera variedad: alguna de diagnóstico ("¿por qué...?"), alguna de seguimiento ("¿cuánto...?"). Recuerda la regla del GQM: si para una métrica no consigues formular la pregunta intermedia que responde, esa métrica no sirve.

4. **Identificar la métrica candidata de cada pregunta: adelantada y de resultado.** Toda pregunta seria necesita las dos caras. La métrica **de resultado (lagging)** confirma si lograste el objetivo (ingresos, tasa de baja, NPS); llega tarde, cuando ya no puedes hacer nada. La métrica **adelantada (leading)** predice y te deja actuar a tiempo (nº de demos agendadas, uso del producto en la primera semana, tickets de soporte abiertos). Para cada pregunta, propón al menos una de resultado y, siempre que puedas, una adelantada. Un cuadro de mando solo con métricas de resultado es un retrovisor; sin adelantadas no hay palancas.

5. **Comprobar viabilidad con los datos reales.** Para cada métrica candidata, usa `search` y `read_resource` para ver si el dato ya existe en Metabase: ¿hay una tabla, una pregunta o un modelo que lo contenga? Clasifica cada métrica como **Disponible** (el dato existe y es fiable), **Parcial** (existe pero hay que transformarlo o cruzarlo) o **Hueco** (no hay dato; haría falta instrumentar o pedir un volcado). No fuerces una métrica solo porque el dato esté a mano: primero la pregunta correcta, luego la viabilidad. Los huecos son hallazgos valiosos, no fracasos: documéntalos.

6. **Priorizar las preguntas con la matriz impacto × viabilidad.** Coloca cada pregunta según **impacto en la decisión** (¿cuánto cambia lo que el cliente hará?) y **viabilidad con los datos disponibles** (del paso 5). Las de alto impacto y alta viabilidad son el "empezar por aquí". Las de alto impacto y baja viabilidad son la "lista de deseos de datos" (justifican instrumentar). Las de bajo impacto, fuera, por mucho que el dato esté listo. Sé explícito con el criterio para que el cliente pueda discutir la priorización, no solo aceptarla.

7. **Validar con el cliente y dejar el siguiente paso atado.** Presenta la matriz completa (objetivo → resultado clave → pregunta → métrica → viabilidad → prioridad) y los supuestos en lenguaje de negocio, sin jerga. Pregunta explícitamente: "¿Estas son las decisiones que de verdad necesitas tomar?" y "¿Te falta algo crítico?". Cierra acordando las 3-5 preguntas prioritarias y deriva a `diseno-de-indicadores` para convertir esas métricas candidatas en indicadores con definición, fórmula y umbrales.

## Preguntas socráticas clave

Aplica el `metodo-socratico`: si falta contexto, elige 3-5 de estas preguntas, no las dispares todas. Apunta a lo que desbloquea la cadena objetivo→pregunta→métrica.

- "Cuando dices '[objetivo del cliente]', ¿cómo sabrías dentro de seis meses que lo has conseguido? ¿Qué número habría cambiado?"
- "Si tuvieras este dato mañana, ¿qué decisión tomarías que hoy no puedes tomar?"
- "¿Quién va a mirar esto y con qué frecuencia? ¿Qué hace después de mirarlo?"
- "De todo lo que has dicho, si solo pudieras mover una aguja este trimestre, ¿cuál sería?"
- "¿Qué tendría que estar pasando ahora mismo para que ese resultado llegue? (buscamos la métrica adelantada)"
- "¿Hay algún número que ya miréis hoy que os engañe o que no os sirva para decidir?"

## Qué necesita la skill (entradas)

- **[OBLIGATORIO] Los objetivos del cliente**, aunque vengan vagos o desordenados. Sin esto no hay nada que traducir; provócalos con las preguntas socráticas.
- **[OBLIGATORIO] Quién decide y con qué frecuencia**: el destinatario real de las respuestas (dirección, comercial, operaciones) y su cadencia de decisión.
- **[OPCIONAL] Cifras de partida y metas** (punto de referencia, objetivos numéricos, horizonte). Si no las hay, se dejan como supuestos explícitos.
- **[OPCIONAL] Acceso al Metabase del cliente** para comprobar viabilidad con `search`/`read_resource`. Si no hay acceso todavía, marca todas las métricas como "viabilidad por confirmar" y sigue: la matriz es útil igual.
- **[OPCIONAL] Sector y modelo de negocio** del cliente, para calibrar las preguntas con ejemplos relevantes (ver `references/de-objetivo-a-pregunta.md`).

## Resultado

Un artefacto de negocio reutilizable: la **Matriz de objetivos y preguntas** (plantilla en `assets/matriz-objetivos-preguntas.md`), que contiene:

- Cada objetivo reformulado en estilo OKR ligero (objetivo + resultados clave con horizonte).
- Por objetivo, 2-4 preguntas de decisión accionables.
- Por pregunta, su métrica candidata adelantada y de resultado.
- El estado de viabilidad del dato en Metabase (Disponible / Parcial / Hueco).
- La prioridad de cada pregunta según impacto × viabilidad.
- Un bloque de supuestos explícitos y otro de preguntas pendientes de validar con el cliente.

El entregable se valida con el cliente y alimenta directamente a `diseno-de-indicadores`.

> **Regla de oro:** si una pregunta no termina la frase "...para decidir si...", no es una pregunta de negocio, es curiosidad. Y la curiosidad no se mete en un dashboard.
