# De objetivo a pregunta: guía de referencia

Guía de apoyo para la skill `objetivos-y-preguntas-clave`. Aquí está el "porqué" y los ejemplos; la skill tiene el "cómo".

---

## 1. Las tres cosas que la gente confunde (y por qué importa)

| Concepto | Qué es | Ejemplo | Si lo confundes... |
|---|---|---|---|
| **Objetivo** | Lo que el negocio quiere conseguir. Cualitativo, con dirección. | "Reducir la fuga de clientes" | ...mides sin rumbo. |
| **Pregunta de decisión** | La duda concreta cuya respuesta cambia lo que harás. | "¿Qué clientes están en riesgo de baja el mes que viene?" | ...respondes preguntas que a nadie le importan. |
| **Métrica** | El número que responde la pregunta. | "Tasa de baja mensual por cohorte" | ...montas dashboards llenos de números sin pregunta detrás. |

**La trampa más común:** saltar del objetivo a la métrica directamente. "Quiero reducir la fuga → pongo la tasa de baja en un gráfico". Falta el eslabón del medio: ¿qué *decisión* vas a tomar mirando esa tasa? Sin esa decisión, el gráfico es decoración.

---

## 2. Cómo formular objetivos medibles (OKR ligero)

No hace falta implantar OKR de manual. Basta con la estructura mínima:

**Objetivo** (cualitativo, inspirador, memorable) **+ 1-3 Resultados clave** (cuantitativos, con fecha y referencia).

Reglas para que un objetivo sea medible:
- **Tiene horizonte temporal.** "Este trimestre", "antes de diciembre". Sin fecha no es un objetivo, es un anhelo.
- **Tiene punto de partida.** "Pasar de X a Y". Si no sabes la X, decláralo como supuesto, no lo inventes.
- **Tiene dirección clara.** Aumentar, reducir, mantener por encima de.
- **Es del negocio, no de la herramienta.** "Aumentar ventas repetidas", no "montar un dashboard de ventas".

**Ejemplo de transformación:**

> Cliente dice: *"Queremos mejorar la experiencia del cliente."*
>
> Reformulado:
> - **Objetivo:** que los clientes tengan una experiencia que les haga volver y recomendarnos.
> - **RC1:** subir el NPS de 30 a 45 antes de fin de año.
> - **RC2:** bajar el tiempo medio de resolución de incidencias de 48h a 24h en Q3.
> - **RC3:** reducir las bajas por insatisfacción del 8% al 5% mensual.

Fíjate: un objetivo blando se vuelve accionable en cuanto le pones números con fecha.

---

## 3. Indicadores adelantados (leading) vs. de resultado (lagging)

Un objetivo necesita **ambos**. Esta es probablemente la distinción más útil de toda la skill.

| | **De resultado (lagging)** | **Adelantado (leading)** |
|---|---|---|
| Qué mide | Si lograste el objetivo | Si vas a lograrlo |
| Cuándo llega | Tarde, cuando ya no puedes actuar | A tiempo, puedes corregir |
| Quién manda | El resultado, no tú | Tú puedes influir directamente |
| Riesgo | Es un retrovisor | Puede no correlacionar con el resultado |

**Ejemplos emparejados:**

| Objetivo | Métrica de resultado (lagging) | Métrica adelantada (leading) |
|---|---|---|
| Crecer en ingresos | Ingresos del trimestre | Nº de oportunidades en pipeline, demos agendadas |
| Reducir bajas | Tasa de baja mensual | % de clientes que no usan el producto en 14 días, tickets sin resolver |
| Adelgazar (analogía) | Peso en la báscula | Calorías ingeridas, días de ejercicio |
| Más ventas en tienda | Facturación semanal | Tráfico de personas, tasa de conversión en caja |

**Regla práctica:** si solo tienes lagging, puedes contar la historia pero no cambiarla. Si solo tienes leading, actúas mucho pero no sabes si funciona. Necesitas el par.

---

## 4. Una buena pregunta de negocio vs. una mala

**Una buena pregunta de negocio:**
- Empieza por **¿cuánto / qué / quién / por qué / dónde**.
- **Obliga a una decisión.** Puedes terminar la frase "...para decidir si...".
- Tiene una **respuesta accionable**: alguien puede hacer algo distinto según el resultado.
- Está **acotada**: un segmento, un periodo, un umbral.

**Una mala pregunta:**
- Es de curiosidad ("¿Cómo van las ventas?").
- No lleva a ninguna acción ("¿Cuántos clientes tenemos?" — vale, ¿y luego qué?).
- Es tan amplia que no se puede responder ("¿Por qué el negocio no va mejor?").
- Pregunta por un dato que ya tienes y no usas.

| ❌ Mala | ✅ Buena |
|---|---|
| "¿Cómo va la retención?" | "¿Qué segmento se da de baja más rápido en sus primeros 90 días, para decidir dónde reforzar el onboarding?" |
| "¿Cuánto vendemos?" | "¿Qué productos caen en margen trimestre a trimestre, para decidir cuáles dejamos de promocionar?" |
| "¿Están contentos los clientes?" | "¿Qué clientes con NPS bajo concentran más facturación, para decidir a cuáles llama el responsable de cuenta?" |
| "¿Cómo está el equipo comercial?" | "¿Qué comerciales tienen tasa de cierre por debajo de la media y en qué fase pierden, para decidir dónde formar?" |

**El test de la pregunta:** léela en voz alta y añade "...y entonces haré X". Si no encaja ninguna X, no es una pregunta de decisión.

---

## 5. Ejemplos por sector

### Retail / comercio
- **Objetivo:** aumentar el ticket medio.
  - Pregunta: "¿Qué categorías se compran juntas pero no las cruzamos en tienda, para decidir colocación y promociones?"
  - Leading: % de cestas con 2+ categorías. Lagging: ticket medio.
- **Objetivo:** reducir roturas de stock.
  - Pregunta: "¿Qué referencias top se quedan sin stock en fin de semana, para decidir reposición?"
  - Leading: días de cobertura de inventario. Lagging: ventas perdidas estimadas.

### SaaS / producto digital
- **Objetivo:** reducir el churn.
  - Pregunta: "¿Qué señales de uso en los primeros 30 días predicen la baja, para decidir a quién acompaña Customer Success?"
  - Leading: usuarios activos en semana 1, funciones clave adoptadas. Lagging: tasa de baja mensual.
- **Objetivo:** crecer en ingresos recurrentes.
  - Pregunta: "¿Qué planes generan más expansión (upsell) frente a cuáles solo retienen, para decidir el foco comercial?"
  - Leading: nº de cuentas que tocan el límite de su plan. Lagging: MRR de expansión.

### Servicios profesionales / consultoría
- **Objetivo:** mejorar la rentabilidad de los proyectos.
  - Pregunta: "¿Qué tipos de proyecto se desvían más en horas frente a lo presupuestado, para decidir cómo cotizamos?"
  - Leading: % de horas consumidas frente a planificadas a mitad de proyecto. Lagging: margen por proyecto cerrado.
- **Objetivo:** asegurar la carga de trabajo del equipo.
  - Pregunta: "¿Qué semanas y perfiles van a quedar infrautilizados el próximo mes, para decidir esfuerzo comercial?"
  - Leading: pipeline ponderado por probabilidad. Lagging: tasa de utilización facturable.

---

## 6. Antipatrones (señales de que algo va mal)

- **El dashboard primero.** Empezar por "qué gráficos pongo" en vez de "qué decisión tomamos". Siempre produce pantallas que nadie usa.
- **La métrica de vanidad.** Números que suben y dan buena sensación pero no cambian ninguna decisión (visitas totales, seguidores, "usuarios registrados"). Pregúntate: ¿alguien actúa distinto si esto sube o baja?
- **Solo retrovisores.** Cuadro de mando lleno de resultados (lagging) sin una sola métrica adelantada. Cuentas la historia pero no puedes intervenir.
- **El objetivo sin número.** "Mejorar", "optimizar", "potenciar" sin horizonte ni referencia. Imposible saber si se logró.
- **La pregunta-sopa.** "¿Por qué el negocio no crece?" — demasiado amplia para responderse; hay que partirla en decisiones concretas.
- **Forzar la métrica al dato disponible.** Elegir qué medir solo porque el dato está a mano, en vez de partir de la pregunta correcta. La viabilidad se comprueba *después* de tener buenas preguntas.
- **Confundir actividad con resultado.** "Hicimos 200 llamadas" (actividad) no es lo mismo que "cerramos 15 ventas" (resultado). Las dos sirven, pero como par leading/lagging, no como sustituto una de la otra.

---

## 7. El método GQM en detalle

La cadena Objetivo → Pregunta → Métrica que vertebra toda esta skill es el método **GQM (Goal → Question → Metric)**, formulado por Victor Basili en 1984 para construir indicadores con sentido. Es el framework más directo para diseñar un indicador concreto, y la lógica es de arriba hacia abajo:

1. **Goal (Objetivo):** qué quieres conseguir, en lenguaje de negocio.
2. **Question (Pregunta):** qué tendrías que poder responder para saber si lo estás cumpliendo. Es el eslabón que la gente se salta.
3. **Metric (Métrica):** el número que contesta cada pregunta.

**La idea clave del curso:** *"Si no puedes formular la pregunta intermedia, probablemente la métrica que estás midiendo no te sirve."* Por eso el GQM nunca salta de objetivo a métrica directamente: la pregunta es el filtro que separa una métrica útil de una métrica de vanidad. Si te encuentras con una métrica en un dashboard y no logras escribir la pregunta de decisión que responde, esa métrica sobra.

**Ejemplo completo (objetivo de retención):**

> **Goal:** reducir la fuga de clientes en el primer trimestre de vida.
>
> **Questions → Metrics:**
> - Q1: *¿Qué porcentaje de clientes nuevos sigue activo a los 90 días?*
>   → M: tasa de retención a 90 días por cohorte de alta.
> - Q2: *¿Qué señales de uso en los primeros 14 días distinguen a quien se queda de quien se va?*
>   → M (adelantada): % de clientes que adoptan la función clave en los primeros 14 días.
> - Q3: *¿Qué segmento concentra más bajas tempranas?*
>   → M: tasa de baja a 90 días segmentada por canal de adquisición y plan.
> - Q4: *¿Cuántas bajas tempranas pasaron antes por soporte sin resolver su incidencia?*
>   → M (adelantada): % de bajas con un ticket abierto >48h en sus primeras semanas.

Fíjate en que cada métrica nace de una pregunta concreta, y cada pregunta cuelga del objetivo. Si borras la columna del medio, las métricas dejan de tener justificación: eso es exactamente lo que hay que evitar.

---

## 8. Frameworks de referencia

El GQM diseña el indicador concreto, pero conviene situarlo junto a otros dos marcos del curso "Gestión desde el dato". **No son excluyentes**; se complementan según el nivel en el que trabajes.

### Balanced Scorecard (Kaplan & Norton, 1992)

Mide la organización en **4 perspectivas equilibradas**, para no fijarse solo en el dinero. Sirve para asegurar que los objetivos cubren todas las áreas y no solo la financiera.

| Perspectiva | Pregunta que responde | Ejemplos de indicadores |
|---|---|---|
| **Financiera** | ¿Cómo nos ven los accionistas? | Ingresos, margen, MRR, flujo de caja |
| **Cliente** | ¿Cómo nos ven los clientes? | NPS, tasa de retención, cuota de mercado |
| **Procesos internos** | ¿En qué debemos ser excelentes? | Tiempo de ciclo, tasa de defectos, plazo de entrega |
| **Aprendizaje y crecimiento** | ¿Cómo seguimos mejorando? | Formación por empleado, rotación, adopción de nuevas herramientas |

**Idea clave:** *si solo mides dinero, llegas tarde.* Los indicadores de procesos y de aprendizaje son **predictivos** de los financieros (son, en el fondo, métricas adelantadas de los resultados de negocio).

### OKR (Doerr, 1999)

Conecta un **objetivo cualitativo** con **resultados clave medibles**. Fuerza a preguntarse *"¿cómo sabré que he tenido éxito?"* antes de empezar. Es la herramienta para fijar objetivos trimestrales por equipo (encaja con el "OKR ligero" del paso 2 de la skill).

> **Objetivo:** que los clientes nuevos vivan un arranque tan bueno que se queden.
>
> - **RC1:** subir la retención a 90 días del 70% al 82% en Q3.
> - **RC2:** lograr que el 60% de los clientes nuevos adopte la función clave en sus primeros 14 días.
> - **RC3:** bajar el tiempo medio de primera respuesta de soporte de 48h a 12h.

### ¿Cuál uso? (regla práctica del curso)

No compiten; cada uno opera en un nivel distinto:

- **Balanced Scorecard** → definir las **áreas estratégicas** a medir (visión de dirección, que no se quede solo en lo financiero).
- **OKR** → fijar los **objetivos trimestrales por equipo**.
- **GQM** → diseñar **cada indicador concreto** que mide si esos objetivos avanzan.

En la práctica: el Balanced Scorecard te dice *qué áreas mirar*, el OKR aterriza *qué quiere lograr este equipo este trimestre*, y el GQM convierte cada objetivo en *qué pregunta respondo y con qué número*.
