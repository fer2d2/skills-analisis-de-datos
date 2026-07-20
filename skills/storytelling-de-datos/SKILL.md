---
name: storytelling-de-datos
description: Actívala cuando tienes un conjunto de hallazgos con datos y necesitas convertirlos en una presentación o un relato que mueva a la audiencia a tomar una decisión. La skill transforma un "volcado de datos" en una historia con un mensaje central, tensión y desenlace, con una llamada a la acción concreta al final.
---

# Storytelling de datos

Un análisis correcto no convence por sí solo. Las personas no actúan por una tabla; actúan por una historia que entienden, recuerdan y sienten suya. Esta skill toma hallazgos ya analizados —los números ya están calculados y validados— y los **ordena en una narrativa** que lleva a la audiencia desde donde está hasta la decisión que tiene que tomar.

La regla que gobierna todo: **una presentación = un mensaje central.** Si tienes dos cosas igual de importantes que decir, tienes dos presentaciones. El error más común del consultor no es tener pocos datos, es tener demasiados y no haber decidido cuál es la única cosa que la audiencia debe saber y hacer. El trabajo de esta skill es esa decisión, y todo lo demás se subordina a ella.

Esta skill **no construye dashboards ni hace análisis nuevo.** Usa material ya producido. Si necesitas recuperar una cifra o un gráfico que sostiene la historia, los traes de Metabase con `search` y `read_resource`, pero no abres el editor ni calculas nada nuevo aquí.

## Cuándo usarla

- Ya tienes los hallazgos —de `analisis-guiado-metabase` o de `investigacion-de-causas`— y ahora hay que **presentarlos a alguien** para que decida o actúe.
- La audiencia es humana y la situación es persuasiva: un comité de dirección, un cliente, un equipo que tiene que cambiar de rumbo. No basta con "enviar los números".
- Notas que tienes "muchos datos buenos" pero no sabes por dónde empezar ni qué dejar fuera: eso es exactamente falta de mensaje central.
- Quieres que la audiencia **recuerde** una cosa y **haga** una cosa al salir de la sala.
- Vas a preparar una reunión donde se va a tomar (o bloquear) una decisión y necesitas que tu argumento llegue en los primeros segundos.

Si el destinatario es la dirección y lo que necesitas es un documento corto que se lee solo, sin tú delante, usa el formato hermano `informe-ejecutivo`. Si los hallazgos todavía no están claros o validados, vuelve antes a `analisis-guiado-metabase` o `investigacion-de-causas`: esta skill **no arregla un análisis flojo**, solo lo comunica.

## Proceso

Se avanza en orden. No se escribe ni una diapositiva hasta tener fijado el mensaje central y conocer a la audiencia. La narrativa se diseña antes de tocar los datos; los datos entran después, al servicio del relato.

1. **Define el mensaje central único y la acción deseada.** Antes de nada, escribe en **una sola frase** lo que la audiencia debe saber y hacer al terminar: *"Estamos perdiendo a los mejores clientes por el tiempo de entrega, y hay que aprobar el segundo almacén este trimestre."* Esa frase tiene que contener una conclusión (no un tema) y una acción. Prueba de fuego: si tu frase es *"voy a hablar de la rotación de clientes"*, no tienes mensaje, tienes un tema; reescríbela hasta que afirme algo y pida algo. Si te salen dos frases igual de importantes, **son dos presentaciones**: elige una para esta y aparca la otra.

2. **Identifica a la audiencia y qué le importa.** Una misma verdad se cuenta distinta a un director financiero (coste y riesgo), a un comercial (clientes y competencia) o a un comité (decisión y plazo). Averigua quién estará en la sala, qué decisión está en su mano, qué le quita el sueño y cuánto detalle tolera. La dirección **no lee más de cinco diapositivas** y quiere la conclusión primero; un equipo operativo quiere el cómo. Si te falta este contexto, apóyate en `metodo-socratico` y lanza las preguntas de abajo antes de seguir.

3. **Elige el marco narrativo.** Según el contexto, escoge la estructura que mejor lleva a tu audiencia hasta la acción: **Situación–Complicación–Resolución (SCR)** cuando hay un problema que resolver y quieres generar urgencia; **Antes–Después–Puente (BAB)** cuando vendes una oportunidad o un cambio deseable y el "puente" es tu propuesta; **pirámide de Minto** cuando la audiencia es ejecutiva, tiene poco tiempo y quieres la conclusión en la primera frase y la evidencia agrupada debajo. Elige uno y comprométete; mezclarlos diluye el mensaje. Tienes la guía completa con ejemplos en `references/marcos-narrativos.md`.

4. **Asigna el arco emocional a cada parte.** Una buena historia respira: empieza en **calma** (la situación, terreno conocido y compartido), sube a la **tensión** (la complicación, el dato incómodo que no se puede ignorar) y aterriza en **confianza** (la resolución, el camino claro). El tono de tu lenguaje y el énfasis que pones en cada dato deben acompañar esa curva: la cifra de la complicación se presenta con peso y se deja respirar; la de la resolución, con seguridad y orientada a la acción. Marca para cada sección qué emoción busca provocar.

5. **Redacta cada sección con el dato tejido dentro.** Escribe cada parte liderando con la conclusión y poniendo la evidencia detrás, nunca al revés: *"Perdemos a los clientes premium —y aquí está la prueba"*, no *"miren estos quince números y deduzcan que..."*. Los datos **sirven a la narrativa, no la interrumpen**: usa solo las cifras que empujan el mensaje, redondea las grandes para que se recuerden (*"casi 2 millones"*, no *"1.943.602 €"*) y humaniza el impacto en términos que le importen a esa audiencia (*"se nos van tres clientes premium al mes"* dice más que *"churn del 4,2%"*). Si te falta una cifra o un gráfico que ya existía, recupéralo de Metabase con `search` y `read_resource`; no lo recalcules.

6. **Escribe el gancho de apertura y la llamada a la acción de cierre.** El **gancho** gana la atención en menos de diez segundos: un dato sorprendente (*"Uno de cada cuatro euros que facturamos se va por la puerta de atrás"*), una pregunta que la audiencia se hace, o un contraste fuerte. Si abres con *"buenas tardes, en esta presentación veremos..."* ya has perdido la sala. La **llamada a la acción** cierra con una decisión concreta y nombre y fecha: **quién** hace **qué** y **cuándo** (*"propongo que aprobemos hoy el presupuesto del segundo almacén para arrancar obra en septiembre"*). Una acción vaga (*"deberíamos mejorar la logística"*) no es una llamada a la acción.

7. **Revisa que cada gráfico refuerza el mensaje y rellena el guion.** Recorre la secuencia: **un gráfico por momento**, y cada uno debe hacer avanzar la historia, no repetir lo que ya dijiste con palabras. Si un visual no cambia lo que la audiencia piensa, sobra. Comprueba que el gráfico está anotado para que se lea solo (un título que afirma la conclusión, la cifra clave resaltada). Vuelca todo en `assets/guion-narrativo.md`: ese guion es el artefacto reutilizable que queda y la base para montar las diapositivas o ensayar la intervención.

> **Regla de oro:** si al terminar la audiencia recuerda muchos números pero no sabe qué tiene que hacer, has fallado. Que recuerden una cosa y hagan una cosa.

## Preguntas socráticas clave

Cuando falta contexto para construir la narrativa, agrupa 3–5 de estas y espera respuesta antes de redactar (más en `metodo-socratico`):

- **Audiencia:** *"¿Quién va a estar en la sala y quién decide de verdad? ¿Qué le quita el sueño a esa persona?"*
- **Decisión:** *"¿Qué decisión está sobre la mesa? ¿Qué pasa si no se decide nada?"*
- **Acción final:** *"Cuando la audiencia salga, ¿qué quieres exactamente que haga, quién y para cuándo?"*
- **Mensaje único:** *"Si solo pudieran recordar una frase dentro de un mes, ¿cuál sería?"*
- **Punto de partida:** *"¿Qué cree hoy la audiencia que tu historia tiene que cambiar? ¿Parten escépticos, ocupados, a favor?"*

Si el consultor no sabe responder a "qué acción quieres al final", no hay presentación que valga: esa es la primera pregunta que hay que cerrar.

## En Metabase

Esta skill usa Metabase de forma ligera, solo para **recuperar material ya existente**, nunca para crear ni analizar:

1. **`search`** — para localizar la pregunta o el gráfico ya guardado que sostiene un punto de la historia (busca por las palabras de negocio del hallazgo).
2. **`read_resource`** — para leer la cifra exacta o el detalle de esa pregunta y citarla con precisión en el guion.

No se usan aquí `construct_query`, `execute_sql` ni `create_dashboard`: si necesitas calcular algo nuevo, el sitio es `analisis-guiado-metabase`, no esta skill.

## Qué necesita la skill (entradas)

- **Imprescindible:** los hallazgos ya analizados y validados (de `analisis-guiado-metabase` o `investigacion-de-causas`).
- **Imprescindible:** saber quién es la audiencia y qué decisión está en su mano.
- **Imprescindible:** la acción concreta que se busca al final.
- **Muy útil:** el contexto de la audiencia (qué le importa, cuánto detalle tolera, su postura de partida).
- **Útil:** las cifras y gráficos clave ya disponibles (en Metabase o en un informe previo).
- **Útil:** el canal y el tiempo (¿cinco diapositivas para un comité?, ¿quince minutos hablando?, ¿un documento que se lee solo?).
- Si falta el mensaje central, la audiencia o la acción, no se redacta nada: se pregunta primero (ver preguntas socráticas).

## Resultado

- Un **guion narrativo** completo en `assets/guion-narrativo.md`: mensaje central, audiencia, acción deseada, marco elegido, gancho, desarrollo por secciones (situación / complicación / resolución, o el marco que toque), secuencia de visuales con un gráfico por momento, y llamada a la acción con quién/qué/cuándo.
- Una **narrativa lista para montar** en diapositivas o para ensayar, donde cada dato está al servicio del mensaje y cada gráfico hace avanzar la historia.
- Supuestos hechos explícitos (sobre la audiencia, sobre qué se da por sabido) para que cualquiera pueda revisar y ajustar.
- Una recomendación de **qué hacer a continuación**: pasar a `informe-ejecutivo` si además hace falta un documento escrito, o volver al análisis si al construir el relato aparece un hueco de evidencia.
