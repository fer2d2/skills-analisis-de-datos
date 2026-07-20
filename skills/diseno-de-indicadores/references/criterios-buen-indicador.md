# Criterios de un buen indicador

Guía de apoyo para `diseno-de-indicadores`. Sirve para juzgar candidatos y para argumentar con el cliente por qué un indicador entra o se descarta.

## Las seis cualidades de un buen indicador

Un indicador merece estar en el panel solo si cumple, idealmente, las seis:

1. **Relevante para una decisión.** Existe una decisión real que cambia según su valor. Si nadie hace nada distinto cuando sube o baja, es decoración. Pregunta de control: "¿qué pasa si este número empeora un 20%?". Si la respuesta es "nada", fuera.

2. **Accionable.** El equipo puede influir en él con su trabajo. "Tipo de cambio del euro" puede ser relevante, pero si no podemos moverlo, no es un KPI operativo sino un dato de contexto. Distingue palancas (las mueves) de marcadores (los sufres).

3. **Sin ambigüedad.** Una sola definición posible. Numerador, denominador, qué se incluye, qué se excluye, ventana temporal y unidad. Si dos personas pueden calcularlo distinto, todavía no está definido.

4. **Oportuno.** Llega a tiempo para actuar. Un indicador de churn que solo sabes a fin de trimestre te informa cuando ya no puedes hacer nada. Prefiere señales que lleguen mientras aún puedes reaccionar.

5. **Comparable.** Tiene sentido frente a algo: el periodo anterior, una meta, un segmento, un benchmark. Un número suelto ("345") no dice nada; "345, un 12% más que el mes pasado y por debajo de la meta de 400" sí.

6. **Resistente a la manipulación.** No se puede "mejorar" haciendo trampa sin que se note. Todo indicador con incentivo asociado se intenta jugar; los buenos indicadores lo ponen difícil o van acompañados de una contramétrica que lo destapa.

## Criterios SMART aplicados a indicadores

Del curso "Gestión desde el dato" (Módulo 3, Anatomía de un buen indicador). Es la lista de verificación rápida: pasa cada candidato por los cinco criterios y, si falla uno, reformúlalo; si no hay arreglo, descártalo.

| Criterio | Pregunta de verificación | Lo cumple | Falla |
|---|---|---|---|
| **Específico** | ¿Mide una sola cosa, sin ambigüedad? | "Tasa de abandono mensual de clientes con suscripción de pago" | "Salud de los clientes" (¿qué es eso?) |
| **Medible** | ¿Hay un dato que lo calcula? | "Tickets resueltos en menos de 24 h / tickets totales" (sale del helpdesk) | "Grado de motivación del equipo" (sin dato que lo capture) |
| **Alcanzable** | ¿La meta es realista? | "Bajar el churn del 3,5% al 3% en seis meses" | "Churn del 0% el mes que viene" |
| **Relevante** | ¿Responde a una decisión real? | "Margen por pedido" → decide si seguimos vendiendo esa línea | "Número de colores del logo usados en la web" |
| **Temporal** | ¿Tiene horizonte y frecuencia? | "MRR revisado cada mes en el comité" | "Ingresos" sin periodo ni cada cuánto se mira |

Regla de uso: un indicador que falla un criterio SMART **se reformula o se descarta**. No se "deja para más adelante".

## El test de acción y la regla de oro

**La regla de oro:** un indicador debe contestar **UNA** pregunta concreta. Las métricas "por si acaso" son ruido: ni se miran, ni se actúa sobre ellas, y ensucian el panel.

**El test de acción** es el hilo conductor del curso: *"si un indicador no genera acción, no es un indicador útil: es decoración"*. Para cada indicador tienes que poder responder a dos preguntas:

1. **¿Qué acción dispara si se pone en rojo?** (subir precio, reforzar soporte, parar una campaña...).
2. **¿Quién actúa?** (una persona con nombre, no "el equipo").

Si no sabes contestar a ambas, el indicador todavía no sirve. Esto encaja con el ciclo **Pregunta → Indicador → Acción → Resultado**: el indicador es solo el segundo eslabón y no vale por sí mismo.

## Umbrales, tendencias y contexto: cuándo un número es bueno o malo

Un número aislado **no es bueno ni malo**. "345" no dice nada. Para poder interpretarlo necesita tres cosas:

- **Umbral** (semáforo verde / ámbar / rojo): a partir de qué valor está bien, regular o mal. Sin umbral no hay forma de saber si hay que actuar.
- **Tendencia** (frente al periodo anterior): ¿sube o baja respecto al mes/semana pasado? Un valor "en rojo" pero mejorando rápido se gestiona distinto que uno que empeora.
- **Contexto** (frente a objetivo o referencia): comparado con la meta, con un benchmark del sector o con otro segmento.

Ejemplo: "345" no informa; "345 ventas, un 12% más que el mes pasado (tendencia) pero por debajo de la meta de 400 (contexto), en zona ámbar (umbral)" sí permite decidir. La gobernanza ligera del curso lo refuerza: cada indicador necesita una **definición común** y una **única fuente de verdad** (la pregunta o tabla concreta en Metabase) para que todos midan e interpreten lo mismo.

## Métricas de vanidad vs. métricas accionables

Una **métrica de vanidad** se ve estupenda en una presentación y no ayuda a decidir nada. Suele ser un total acumulado que solo crece, sin denominador y sin contexto.

| Vanidad (evítala) | Accionable (prefiérela) | Por qué |
|---|---|---|
| Usuarios registrados totales | Usuarios activos semanales | El primero solo sube; el segundo dice si te usan |
| Visitas a la web | Tasa de conversión visita → lead | El tráfico sin conversión no paga facturas |
| Seguidores en redes | Tasa de interacción / leads desde redes | Seguidores comprados no compran |
| Leads generados | Leads cualificados que avanzan | 1.000 leads malos valen menos que 50 buenos |
| Ingresos acumulados del año | Ingresos recurrentes mensuales (MRR) y su crecimiento | El acumulado esconde si vas frenando |
| Horas trabajadas | Entregas a tiempo / productividad por persona | Trabajar mucho no es entregar |

Regla práctica: si un número **solo puede subir** y nunca baja aunque el negocio empeore, sospecha vanidad. Conviértelo en ratio, ponle denominador o ventana temporal, o compáralo con una meta.

Opinión fundada: las métricas de vanidad no son inocentes. Crean una falsa sensación de progreso, desvían la atención de lo que importa y son munición para justificar lo que ya se quería hacer. Un consultor que las tolera está cobrando por tranquilizar, no por ayudar a decidir.

## Indicadores adelantados (leading) vs. de resultado (lagging)

- **Lagging (de resultado):** miden lo que ya pasó. Ingresos, beneficio, churn consumado, NPS del trimestre cerrado. Son la verdad, pero llegan tarde: cuando los ves, ya no los puedes cambiar.
- **Leading (adelantados):** predicen el resultado y aún se pueden mover. Oportunidades nuevas en el embudo, uso del producto en la primera semana, demos agendadas, tickets entrantes. Te dan margen de reacción.

Un buen panel necesita ambos. Solo lagging = conduces mirando el retrovisor. Solo leading = mucha actividad sin saber si genera valor. La pareja típica: "ingresos del mes" (lagging) emparejado con "valor del pipeline cualificado" (leading que lo anticipa).

## North Star Metric: un indicador principal

La **North Star Metric** es el único indicador que mejor captura el valor que entregas a tus clientes y que, si crece de forma sana, arrastra al resto del negocio. Ejemplos clásicos: "noches reservadas" (alojamiento), "mensajes enviados entre usuarios" (mensajería), "pedidos entregados a tiempo" (logística).

Por qué tener UNA sola:

- **Alinea.** Si todo el mundo rema hacia el mismo número, las prioridades se ordenan solas.
- **Evita el "todo es importante".** Diez KPIs igual de prioritarios significan cero prioridades.
- **Conecta con el valor real,** no con métricas internas de proceso.

Cuidado: la North Star debe reflejar valor para el cliente, no para la empresa. "Ingresos" tienta como North Star pero es lagging y puede crecer a corto exprimiendo al cliente. Mejor un indicador de valor entregado, con los ingresos como resultado esperado y una contramétrica de satisfacción.

## Contramétricas (guardrails)

Toda optimización de un número tiene un coste oculto en otro. La **contramétrica** es el número que vigilas para no romper el sistema mientras mejoras tu objetivo.

Ejemplos:

- Objetivo: bajar el "tiempo medio de resolución de tickets". Contramétrica: "tasa de reapertura" (si no, se cierran tickets sin resolver de verdad).
- Objetivo: subir "ventas". Contramétrica: "margen" y "tasa de devoluciones" (si no, se vende regalando o con descuentos suicidas).
- Objetivo: subir "velocidad de entrega". Contramétrica: "defectos / incidencias post-entrega".
- Objetivo: captar más "leads". Contramétrica: "coste por lead cualificado" (si no, se compran leads basura).

Regla: por cada objetivo con incentivo fuerte, define al menos una contramétrica. Es la forma más barata de evitar que un buen KPI provoque malas conductas.

## Errores frecuentes al definir KPIs

1. **Medir lo fácil en vez de lo importante.** Empezar por el dato disponible y no por la decisión.
2. **No definir las exclusiones.** No decir si "ventas" incluye IVA, devoluciones, pedidos internos o reembolsos. Aquí nace el 80% de las discusiones.
3. **Confundir actividad con resultado.** "Llamadas hechas" no es "ventas cerradas".
4. **Demasiados KPIs.** Un panel con 30 indicadores no se mira; se ignora. Pocos y buenos.
5. **KPIs sin owner.** Si lo vigila "todo el equipo", no lo vigila nadie.
6. **Metas inventadas o ausentes.** Un umbral sin fundamento es peor que ninguno: da falsa autoridad.
7. **Ignorar la manipulabilidad.** Poner un incentivo sobre un número sin pensar cómo se va a jugar.
8. **Mezclar definiciones entre áreas.** Que ventas, finanzas y marketing calculen "cliente activo" distinto y nadie cuadre.
9. **Cambiar la definición sin avisar.** Comparar series que no son comparables porque cambió la fórmula a mitad de año.
10. **Vanidad disfrazada.** Totales acumulados grandes que impresionan y no informan.
11. **Sobremedición.** Medir de todo "por si acaso" y no actuar sobre nada. Más indicadores no es más control: es más ruido. Si un indicador no pasa el test de acción, no entra.
12. **Parálisis por análisis.** Tanto dato y tanto matiz que la decisión nunca se toma. El objetivo del indicador es desencadenar una acción, no alimentar un debate infinito. Mejor decidir con el indicador imperfecto que tienes que esperar al perfecto que nunca llega.
