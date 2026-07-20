---
name: diseno-de-indicadores
description: Úsala cuando haya que elegir y definir bien los indicadores o KPIs de un negocio, área o iniciativa, para producir "fichas de indicador" sin ambigüedad que todo el equipo entienda igual.
---

# Diseño de indicadores

Un indicador no es "un número que sacamos del sistema". Es un acuerdo sobre qué vamos a medir, por qué, y qué decisión va a cambiar según el valor que tome. La mayoría de los problemas con KPIs no son técnicos: son de definición. Dos personas miran "clientes activos" y entienden cosas distintas; alguien declara que "las ventas subieron" sin que nadie sepa si incluye devoluciones. Esta skill existe para cerrar esa puerta.

El producto estrella es la **ficha de indicador**: una definición tan precisa que cualquiera del equipo, leyéndola, calcularía el mismo número. Si la ficha está bien hecha, el dashboard es casi un trámite. Si está mal hecha, ningún gráfico bonito te salva.

La **regla de oro**: un indicador debe contestar UNA pregunta concreta. Las métricas "por si acaso" son ruido. Y un indicador solo tiene sentido dentro del ciclo **Pregunta → Indicador → Acción → Resultado**: el indicador es el segundo eslabón; nace de una pregunta (eslabón 1) y solo vale si desemboca en una acción (eslabón 3) que produce un resultado (eslabón 4). Estas reglas vienen del curso "Gestión desde el dato" (ver `FUNDAMENTOS-CURSO.md` en la raíz del plugin).

## Cuándo usarla

Úsala cuando:

- El cliente ya tiene claras sus **preguntas de decisión** (idealmente venís de `objetivos-y-preguntas-clave`) y toca traducirlas a indicadores concretos.
- Hay una lista de KPIs heredada que nadie sabe definir bien, o que cada departamento calcula a su manera.
- Vais a montar un cuadro de mando y necesitáis fijar antes qué se mide exactamente (paso previo a `cuadro-de-mando-metabase`).
- Alguien propone "medir esto" y sospechas que es una **métrica de vanidad** (impresionante de enseñar, inútil para decidir).
- Hay discusiones recurrentes del tipo "¿pero esto incluye los descuentos?" o "¿activo en qué periodo?".

No la uses para construir el árbol de relaciones entre métricas (eso es `arbol-de-metricas`) ni para maquetar el dashboard. Aquí decidimos **qué** medir y **cómo se define**, no cómo se dibuja.

## Proceso

1. **Partir de la pregunta de decisión, no del dato disponible.** El error más común es empezar por "¿qué datos tenemos?" y medir lo que es fácil. Empieza al revés: ¿qué decisión va a tomar alguien con este indicador? "¿Subimos el precio?", "¿reforzamos el equipo de soporte?", "¿matamos esta línea de producto?". Un indicador que no cambia ninguna decisión sobra, por muy interesante que parezca. Si vienes de `objetivos-y-preguntas-clave`, reutiliza esas preguntas tal cual.

2. **Generar candidatos y descartar métricas de vanidad.** Para cada pregunta, propón 3–5 indicadores posibles. Luego pasa el filtro de vanidad: ¿este número puede subir mientras el negocio empeora? "Número total de usuarios registrados" casi siempre es vanidad: solo sube, nunca baja, y no te dice si la gente usa el producto. "Usuarios activos semanales" o "usuarios que repiten al mes" sí son accionables. Prefiere ratios y porcentajes sobre totales acumulados, y medias por unidad sobre grandes números absolutos.

3. **Redactar la definición sin ambigüedad de cada finalista.** Aquí se gana o se pierde. Para cada indicador escribe qué **incluye** y qué **excluye**, con nombres y apellidos: "Ingresos = facturado menos devoluciones y notas de crédito, sin IVA, excluyendo pedidos de prueba internos y reembolsos". Define el numerador, el denominador, la ventana temporal y la unidad. Si una palabra admite dos lecturas ("activo", "cliente", "venta", "churn"), no está definida todavía.

4. **Verificación SMART y test de acción.** Antes de quedarte con un indicador, pásalo por los cinco criterios SMART (detalle en `references/criterios-buen-indicador.md`): **Específico** (¿mide una sola cosa, sin ambigüedad?), **Medible** (¿hay un dato que lo calcula?), **Alcanzable** (¿la meta es realista?), **Relevante** (¿responde a una decisión real?) y **Temporal** (¿tiene horizonte y frecuencia?). Si falla un criterio, se reformula; si no hay forma de arreglarlo, se descarta. A continuación, aplica el **test de acción** (el hilo conductor del curso: "si un indicador no genera acción, no es un indicador útil: es decoración"): responde con nombres y apellidos a *¿qué acción dispara si se pone en rojo?* y *¿quién actúa?*. Si no sabes contestar a esas dos preguntas, el indicador todavía no sirve.

5. **Equilibrar la batería: leading, lagging y contramétricas.** Un buen panel mezcla indicadores **de resultado** (lagging: ingresos, beneficio, churn ya consumado; te dicen dónde estás pero llegan tarde) con indicadores **adelantados** (leading: nuevas oportunidades en el embudo, uso del producto, NPS; predicen el resultado y permiten reaccionar). Añade **contramétricas** (guardrails) para cada objetivo importante: si optimizas "tiempo de resolución de tickets", vigila la "tasa de reapertura", o el equipo cerrará tickets a lo bestia para bajar el tiempo. Define también, si procede, una **North Star Metric**: el único indicador que mejor captura el valor que entregas al cliente, al que el resto se subordina.

6. **Prueba de cordura en Metabase.** Antes de prometer nada, comprueba que el indicador se puede calcular **de verdad**. Con `search` localiza las tablas o preguntas que contienen el dato (clientes, pedidos, eventos). Con `execute_query` calcula un valor de muestra para un periodo conocido y míralo con ojo crítico: ¿el orden de magnitud tiene sentido?, ¿cuadra con lo que el cliente espera?, ¿hay nulos o duplicados que rompan la fórmula? Si el dato no existe o no se puede aislar lo que querías incluir/excluir, dilo claramente y propón la mejor aproximación (degradación elegante), marcándola como supuesto.

7. **Fijar meta, umbrales y responsable.** Un indicador sin meta es un termómetro sin fiebre de referencia. Define el objetivo (basado en histórico, en benchmark o en ambición acordada) y los umbrales de semáforo: verde / ámbar / rojo, con valores concretos. Asigna un **owner**: una persona, no un departamento, responsable de mirarlo y de actuar. Sin owner, el indicador no lo vigila nadie.

8. **Rellenar la ficha de indicador y validar con el cliente.** Vuelca todo en la plantilla `assets/ficha-de-indicador.md`. Repasa con el cliente campo a campo, especialmente las exclusiones y la meta. La validación no es un trámite: es donde aparece el "ah, pero nosotros eso no lo contamos así". Una ficha aprobada es el artefacto reutilizable que alimentará el `arbol-de-metricas` y el `cuadro-de-mando-metabase`.

## Qué necesita la skill (entradas)

- **Las preguntas de decisión** del cliente (de `objetivos-y-preguntas-clave`). Si no las tienes, no avances a ciegas: haz primero las preguntas socráticas de abajo.
- **Acceso al Metabase** del cliente para la prueba de cordura (qué datos existen realmente).
- **El vocabulario del negocio**: cómo llaman ellos a sus clientes, ventas, periodos, productos. Los indicadores deben hablar su idioma.
- **Contexto de metas**: ¿hay objetivos de empresa, presupuesto, benchmark del sector? Sin esto, los umbrales serán supuestos.

Si falta lo esencial, dilo y trabaja con supuestos explícitos en lugar de inventar definiciones que el cliente no comparte.

## Preguntas socráticas clave

Cuando falte contexto, antes de proponer indicadores pregunta (elige 3–5):

1. "¿Qué decisión concreta vais a tomar mirando este indicador, y cada cuánto?"
2. "Si este número se mueve, ¿quién hace algo y qué hace?"
3. "Cuando decís 'cliente' (o 'venta', o 'activo'), ¿qué entra y qué queda fuera exactamente?"
4. "¿Qué resultado final os importa, y qué señal temprana lo anticipa antes de que sea tarde?"
5. "¿Qué número no queréis romper mientras mejoráis este? (su contramétrica)"
6. "¿Cómo sabríais que el indicador está 'bien'? ¿Cuál es la meta y a partir de qué valor encendéis alarmas?"

## Principios

- **Entender antes de producir.** Mejor cinco buenas preguntas que veinte KPIs mal definidos.
- **Cero jerga técnica.** La fórmula va en lenguaje natural. Nada de SQL en la ficha; eso vive en Metabase.
- **Supuestos explícitos.** Todo lo que asumas (definiciones, exclusiones, metas estimadas) va marcado como supuesto a confirmar.
- **Degradación elegante.** Si el dato ideal no existe, propón la mejor aproximación disponible y márcala, no abandones.
- **El resultado es un artefacto reutilizable.** La ficha de indicador es el entregable, no una conversación que se olvida.

## Resultado

Una o varias **fichas de indicador** completas (formato `assets/ficha-de-indicador.md`), cada una con: nombre, pregunta de decisión que responde, definición en lenguaje de negocio, fórmula en lenguaje natural con inclusiones/exclusiones, fuente en Metabase, segmentaciones, frecuencia, meta y umbrales de semáforo, responsable y riesgos de manipulación. Validadas con el cliente y con la prueba de cordura pasada en Metabase. Listas para alimentar el `arbol-de-metricas` y el `cuadro-de-mando-metabase`.

## Referencias

- `references/criterios-buen-indicador.md`: qué hace bueno a un indicador, criterios SMART, test de acción, umbrales/tendencias/contexto, vanidad vs. accionable, leading/lagging, North Star, contramétricas y errores frecuentes.
- `references/catalogo-kpis-por-area.md`: KPIs habituales por área de negocio, como punto de partida (siempre a adaptar al cliente).
- `assets/ficha-de-indicador.md`: la plantilla de la ficha.

## Skills relacionadas

- **Antes:** `objetivos-y-preguntas-clave` (de aquí salen las preguntas de decisión).
- **Después:** `arbol-de-metricas` (cómo se relacionan los indicadores entre sí) y `cuadro-de-mando-metabase` (cómo se presentan).
