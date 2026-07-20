---
name: comprension-del-negocio
description: Úsala cuando empiezas con un cliente o un encargo y todavía no entiendes cómo gana dinero, qué decisiones toma ni qué datos tiene en Metabase. Construye un mapa del negocio antes de medir o analizar nada.
---

> "Antes de medir el negocio de alguien, tienes que ser capaz de explicárselo a él mismo." La mayoría de los análisis fracasan no por un error de cálculo, sino porque nadie se paró a entender cómo funciona realmente el negocio del cliente. Esta skill te obliga a dibujar ese mapa primero: cómo crea y captura valor el cliente, por qué etapas pasa un pedido, qué decisiones se repiten cada semana y, sobre todo, qué datos existen ya en Metabase para sostener todo eso. Sin ese mapa, cualquier dashboard es decoración.

Esta skill se apoya en `metodo-socratico`: no rellenes el mapa adivinando, rellénalo preguntando.

## Cuándo usarla

- Cuando arrancas con un cliente nuevo o entras en un área del negocio que no conoces.
- Cuando te piden "un dashboard", "un informe" o "unos KPIs" y todavía no sabes qué decisiones deben alimentar.
- Cuando sospechas que cada persona del cliente llama a las cosas de forma distinta (qué es un "cliente activo", qué cuenta como una "venta").
- Cuando no sabes qué hay ya en Metabase y corres el riesgo de reconstruir algo que ya existe.
- Antes de prometer cualquier métrica: primero comprueba si los datos para calcularla existen.

Si ya tienes el mapa del negocio hecho y validado, no repitas esta skill: pasa a definir métricas o a analizar.

## Proceso

1. **Empieza por cómo gana dinero, no por los datos.** La primera pregunta nunca es "¿qué tablas tenéis?", sino "¿cómo gana dinero el cliente?". Reconstruye el modelo de negocio en una página, al estilo de un lienzo simplificado: quiénes son sus clientes, qué propuesta de valor les ofrece, de dónde vienen los ingresos (¿venta única, suscripción, comisión, publicidad?) y cuáles son los costes que de verdad mueven la aguja. Apóyate en `references/lienzo-de-negocio.md` para saber qué preguntar en cada bloque. Si un bloque te queda en blanco, eso ya es un hallazgo: anótalo como pregunta pendiente.

2. **Dibuja la cadena de valor: el viaje del cliente o del pedido.** Casi todo negocio tiene un proceso central por el que pasa una unidad de trabajo (un pedido, un cliente, un caso, un envío) de principio a fin. Enumera esas etapas en orden, en lenguaje del cliente: por ejemplo "captación → presupuesto → primera compra → recompra → baja" o "lead → demo → alta → activación → renovación". Esta cadena es el esqueleto sobre el que luego colgarás métricas y datos. Marca dónde están los puntos de fuga (dónde se cae la gente).

3. **Levanta el mapa de decisiones.** Una métrica sin decisión detrás es ruido. Pregunta qué decisiones recurrentes toma el cliente: qué deciden, quién lo decide, cada cuánto (diaria, semanal, mensual) y con qué información se apoyan hoy (un Excel, una intuición, un informe que tarda tres días). Recoge esto en una tabla. Las decisiones que hoy se toman "a ojo" o con datos que llegan tarde son tus oportunidades más claras.

4. **Inventaria qué datos existen ya en Metabase.** Antes de pedir datos nuevos, mira lo que hay. Usa la herramienta `search` para listar las colecciones, tablas, preguntas y dashboards que ya viven en Metabase, y `read_resource` para abrir los que parezcan relevantes y entender qué contienen de verdad. Tu trabajo aquí es de traducción: por cada recurso técnico, escribe en una línea qué representa en lenguaje de negocio ("la tabla `orders` es cada pedido con su importe y su fecha"; "el dashboard 'Ventas D2C' mira la facturación online por semana"). No te quedes con el nombre técnico: ábrelo y comprueba.

5. **Cruza negocio contra datos y marca los huecos.** Coge cada decisión clave del paso 3 y pregúntate: ¿hay datos en Metabase que la sostengan, sí o no? Crea una columna de estado: "cubierto" (existe y es fiable), "parcial" (existe pero incompleto o dudoso) o "hueco" (no hay nada). Los huecos son el resultado más valioso de esta skill: dicen qué falta antes de poder prometer un análisis. No los disimules, ponlos en primer plano.

6. **Construye el glosario del cliente.** Cada cliente tiene su propio idioma. Apunta cómo llama él a cada cosa y qué significa exactamente: ¿qué es un "cliente activo"?, ¿una "venta" incluye o no el IVA y las devoluciones?, ¿un "lead" es cualquier contacto o solo los cualificados? Este glosario evita que entregues una cifra correcta que el cliente entiende al revés. Cuando una definición sea ambigua, anota las dos lecturas posibles.

7. **Marca tus supuestos en voz alta.** Donde no hayas podido confirmar algo, no lo dejes en silencio: escríbelo como supuesto explícito ("Supongo que un pedido cancelado no cuenta como venta — pendiente de confirmar"). La degradación elegante es seguir avanzando con supuestos marcados, no pararse ni inventar certezas.

8. **Sintetiza en un mapa de una página y valídalo con el cliente.** Vuelca todo en la plantilla `assets/mapa-de-negocio.md`: modelo de negocio, cadena de valor, mapa de decisiones, inventario de datos, huecos, glosario, supuestos y preguntas pendientes. Devuélveselo al cliente con una frase: "Esto es lo que he entendido de vuestro negocio, ¿dónde me equivoco?". El mapa solo está terminado cuando el cliente lo reconoce como suyo.

## En Metabase

Para esta skill solo necesitas mirar, no crear nada. `search` te da el inventario de lo que existe (colecciones, tablas, preguntas, dashboards) y `read_resource` te deja abrir un recurso concreto para ver qué hay dentro y traducirlo a negocio. En lenguaje llano: estás haciendo un recuento de la despensa antes de cocinar, para saber con qué ingredientes cuentas y cuáles te faltan. No ejecutes consultas pesadas ni montes dashboards en esta fase; eso viene después, cuando ya sabes qué decisión quieres alimentar.

## Preguntas socráticas clave

Elige tres a cinco según el caso; no las dispares todas como un interrogatorio.

- "¿Cómo gana dinero el negocio, en una frase? ¿Y de dónde viene la mayor parte de ese dinero?"
- "Si tuvieras que dibujar el viaje de un cliente desde que os conoce hasta que se va, ¿qué etapas tiene?"
- "¿Qué decisión repites cada semana y que aún hoy tomas más a ojo de lo que te gustaría?"
- "¿Qué es lo que te quita el sueño del negocio? ¿Qué te gustaría ver y hoy no ves?"
- "Cuando dices 'cliente' (o 'venta', o 'activo'), ¿qué cuenta exactamente y qué no?"
- "Si pudieras saber un solo número con certeza mañana por la mañana, ¿cuál sería?"
- "¿Qué informe miras el lunes a primera hora, y qué te falta en él?"

## Qué necesita la skill (entradas)

- Acceso de lectura a Metabase (para `search` y `read_resource`). Si no lo tienes, dilo y trabaja con lo que el cliente cuente, marcando que el inventario de datos queda pendiente.
- Al menos una conversación con alguien del cliente que conozca el negocio (idealmente quien toma decisiones, no solo quien gestiona los datos).
- Sector y tamaño aproximado del cliente, para elegir los ejemplos del lienzo correctos.
- Si existe, cualquier documentación previa: organigramas, informes actuales, definiciones de KPIs. No es obligatorio; si no hay, se suple con preguntas.

Si falta el acceso a Metabase o la conversación con negocio, no te bloquees: completa lo que puedas, marca el resto como supuesto o pregunta pendiente y entrega igualmente el mapa parcial.

## Resultado

Un **mapa del negocio de una página** (artefacto reutilizable, siguiendo `assets/mapa-de-negocio.md`) que contiene:

- El modelo de negocio resumido (cómo crea y captura valor).
- La cadena de valor o viaje central del cliente/pedido.
- El mapa de decisiones: qué se decide, quién, cada cuánto y con qué información hoy.
- El inventario de datos de Metabase traducido a lenguaje de negocio.
- El cruce negocio↔datos con los huecos marcados (cubierto / parcial / hueco).
- El glosario del cliente con sus términos definidos.
- Los supuestos explícitos y las preguntas pendientes de validar.

Este mapa es la base sobre la que se apoyan las demás skills: define métricas, diseña dashboards o analiza solo después de tenerlo validado por el cliente.
