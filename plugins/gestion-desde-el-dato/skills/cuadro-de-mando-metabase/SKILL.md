---
name: cuadro-de-mando-metabase
description: Úsala cuando haya que diseñar Y construir de verdad un cuadro de mando en Metabase para una audiencia concreta, partiendo de un propósito claro y unos indicadores ya definidos, hasta dejar el panel montado con sus tarjetas, filtros y orden.
---

# Cuadro de mando en Metabase

Un cuadro de mando no es una colección de gráficos bonitos: es una herramienta para que una persona concreta tome una decisión concreta de un vistazo. La mayoría de los paneles fracasan no por la tecnología, sino por la falta de foco: intentan servir a todo el mundo, amontonan veinte métricas, esconden lo importante bajo lo vistoso y acaban sin que nadie los mire. Esta skill existe para evitar eso y, además, para **construir el panel de verdad en Metabase** vía MCP, no solo para diseñarlo en un documento.

El producto es doble: una **especificación** del cuadro de mando (qué responde, para quién, con qué métricas y qué layout) y el **dashboard real** ya creado en Metabase, con sus tarjetas nombradas con criterio, ordenadas y filtrables. La especificación guía la construcción; la construcción demuestra que la especificación se sostiene con los datos que realmente existen.

## Cuándo usarla

Úsala cuando:

- Ya tienes claras las **preguntas de decisión** y, idealmente, **fichas de indicador** de `diseno-de-indicadores`, y toca presentarlas en un panel.
- El cliente pide "un cuadro de mando", "un dashboard" o "una pantalla para ver cómo vamos", y hay una audiencia identificable detrás.
- Existe un Metabase conectado por MCP con datos reales que se pueden consultar y sobre los que construir.
- Hay un panel viejo que es un caos (treinta gráficos, nadie sabe qué mirar) y hay que rehacerlo con foco.

El objetivo de fondo es evitar el **"Dashboard Cementerio"**: ese cuadro de mando que costó esfuerzo construir y que luego nadie abre salvo para enseñárselo a dirección una vez al año. Diseñamos **para la acción**, no para almacenar gráficos: si un widget no provoca ninguna decisión, sobra (ver `references/principios-diseno-dashboard.md`).

No la uses para **definir qué se mide** (eso es `diseno-de-indicadores`: aquí ya se presupone resuelto), ni para aclarar un encargo vago sin propósito (eso es `metodo-socratico`, que esta skill invoca cuando hace falta). Si lo que quieres es **contar** los resultados del panel en una reunión, eso es `storytelling-de-datos`.

## Proceso

1. **Definir el propósito en una frase y perfilar la audiencia.** Escribe la frase: *"Este cuadro de mando responde [pregunta] para [audiencia] que necesita [decisión]."* Por ejemplo: *"Responde 'cómo va el negocio este mes' para el comité de dirección, que necesita decidir dónde poner el foco trimestral."* Si no cabe en una frase, el alcance es demasiado ancho: estréchalo o parte el panel en dos. Perfila la audiencia por nivel (dirección / mando intermedio / operativo), frecuencia de uso (mensual / semanal / diaria) y comodidad con los datos. **Audiencias distintas piden cuadros distintos, no más filtros.** Si falta propósito o audiencia, no avances: apóyate en `metodo-socratico` y haz las preguntas de abajo.

2. **Curar la jerarquía de métricas.** Ordena los indicadores en tres niveles: el **número estrella** (uno, máximo dos: lo primero que la audiencia quiere saber), las **métricas de apoyo** (3–5 que contextualizan o explican la estrella) y los **desgloses de detalle** (cortes por segmento, producto, región...). Parte de las fichas de `diseno-de-indicadores` si existen: ya traen definición, fuente y meta. El límite duro: **5–7 indicadores por vista** (regla de Few, 2006: "menos es más"; más allá de 7 la vista deja de usarse), y nunca más de 10–12 métricas en total contando los desgloses. Si te sobran, no caben todas; lo que no responda a la pregunta del propósito se queda fuera o va a otro panel.

3. **Diseñar el layout y elegir el visual de cada métrica.** Haz un boceto en texto del orden de las tarjetas siguiendo el patrón **estrella → tendencias → desgloses → detalle**, con lo más importante **arriba a la izquierda** (es donde el ojo aterriza primero). Para cada métrica elige el visual según la pregunta que responde: evolución en el tiempo → **línea**; comparación entre categorías → **barras**; una sola cifra clave → **número grande** (con su comparativa vs. periodo anterior); parte sobre el todo → con cuidado, y solo con pocas categorías; muchos registros que inspeccionar → **tabla**. Apóyate en `references/principios-diseno-dashboard.md`. Aplica a cada tarjeta el **test por tarjeta**: *"¿qué decisión provoca este widget? ¿qué hace el usuario si se pone en rojo?"*. Si no hay respuesta concreta, la tarjeta es ruido ("data vomit") y se quita.

4. **Localizar y preparar los datos en Metabase.** Antes de crear nada, reutiliza lo que ya exista: con `search` busca preguntas (questions), modelos o tablas que ya calculen lo que necesitas; con `read_resource` inspecciona una pregunta candidata para ver si encaja. Para cada métrica nueva, prepara la consulta con `construct_query` (editor visual, sin SQL cuando se pueda) o `execute_sql` si hace falta, y **valida el resultado** con `execute_query`: ¿el orden de magnitud tiene sentido?, ¿cuadra con lo que la audiencia espera? Si un dato no existe o no se puede aislar como querías, dilo y propón la mejor aproximación (degradación elegante), marcándola como supuesto.

5. **Crear la colección y cada tarjeta.** Con `create_collection` crea la colección donde vivirá el cuadro de mando (por ejemplo *"Dirección — Cuadro de mando mensual"*), para que no quede suelto en la raíz. Con `create_question` crea cada tarjeta a partir de la consulta validada, fijando ya el tipo de visual del paso 3. **Nombra cada pregunta con claridad de negocio**, no técnica: *"Ingresos del mes vs. mes anterior"*, no *"query_revenue_v2"*. El nombre es lo que la audiencia leerá; que se entienda solo.

6. **Crear el dashboard y colocar las tarjetas.** Con `create_dashboard` crea el panel dentro de la colección. Con `update_dashboard` coloca y ordena las tarjetas según el layout del paso 3 (estrella arriba a la izquierda, tendencias debajo, desgloses y detalle al final) y dales tamaño proporcional a su importancia. Añade los **filtros globales** que de verdad se justifiquen —típicamente **fecha** y un **segmento** clave (región, línea de producto)— conectándolos a las tarjetas. **Cada filtro debe ganarse su sitio:** si nadie lo va a tocar, sobra y solo añade ruido.

7. **Revisar con la audiencia, iterar y fijar el criterio de éxito.** Enséñalo a alguien del perfil destinatario y haz la prueba decisiva: *"¿Responde tu pregunta principal en menos de diez segundos, sin que yo te explique nada?"*. Si dudan, sobra algo o falta jerarquía: ajusta orden, tamaños y visuales con `update_dashboard`. Cierra dejando explícito el **criterio de éxito** (que la audiencia lo adopte y consulte sola, que bajen las peticiones ad-hoc del tipo "pásame el dato de...") y los supuestos asumidos. Si toca presentarlo en una reunión, pasa el testigo a `storytelling-de-datos`.

## En Metabase

Qué tools del MCP usa la skill y en qué orden al construir el panel:

1. `search` — localizar tablas, modelos y preguntas existentes que se puedan reutilizar (paso 4).
2. `read_resource` — inspeccionar una pregunta o recurso candidato antes de reutilizarlo (paso 4).
3. `construct_query` / `execute_sql` — preparar la consulta de cada métrica o visual (paso 4).
4. `execute_query` — ejecutar y validar que el resultado tiene sentido antes de crear la tarjeta (paso 4).
5. `create_collection` — crear la colección que albergará el cuadro de mando (paso 5).
6. `create_question` — crear cada tarjeta (pregunta) con su visual y un nombre claro de negocio (paso 5).
7. `create_dashboard` — crear el panel dentro de la colección (paso 6).
8. `update_dashboard` — colocar y ordenar las tarjetas y añadir los filtros globales (pasos 6 y 7).

Regla práctica: **mide y valida antes de crear** (`execute_query` antes de `create_question`), y **crea antes de colocar** (`create_question` antes de `update_dashboard`). No montes el panel con tarjetas cuyos números no hayas mirado con ojo crítico.

## Qué necesita la skill (entradas)

- **El propósito y la audiencia.** Sin propósito en una frase y sin saber para quién es, el panel será ruido. Si faltan, primero `metodo-socratico`.
- **Las fichas de indicador** (de `diseno-de-indicadores`) o, como mínimo, la lista de métricas con su definición. Aquí presentamos lo que ya está definido, no lo definimos.
- **Acceso al Metabase del cliente por MCP**, con permisos para consultar datos y crear colecciones, preguntas y dashboards.
- **El vocabulario del negocio**: cómo llaman ellos a sus clientes, ventas, periodos y segmentos, para nombrar las tarjetas en su idioma.

Si falta lo esencial, dilo y trabaja con supuestos explícitos en lugar de montar un panel sobre cimientos flojos.

## Preguntas socráticas clave

Cuando falte contexto, antes de diseñar nada pregunta (elige 3–5):

1. "¿Cuál es la **única pregunta** que esta persona quiere responder al abrir el panel?"
2. "¿Quién exactamente lo va a mirar, cada cuánto, y qué decisión toma con él?"
3. "Si solo pudieras enseñar **un número**, ¿cuál sería? (esa es la estrella)"
4. "¿Qué harías si ese número se pone en rojo? Si no harías nada, ¿para qué está en el panel?"
5. "¿Qué filtros vais a tocar de verdad, y cuáles estáis pidiendo 'por si acaso'?"
6. "Dentro de un mes, ¿cómo sabremos que este cuadro de mando sirve? ¿Lo mirará alguien solo?"

## Principios

- **Un dashboard = una pregunta y una audiencia.** Si necesitas servir a dos audiencias, haz dos cuadros, no uno con el doble de filtros.
- **Jerarquía visual.** Número estrella arriba → tendencias → desgloses → detalle. Lo más importante, arriba a la izquierda.
- **Menos es más.** 5–7 indicadores por vista, menos de 10–12 métricas en total. Cada gráfico de más resta atención al que importa.
- **Cada widget provoca una decisión.** Un indicador que no cambia ninguna acción es ruido. Aplica el test por tarjeta y evita el "data vomit".
- **Cada filtro se justifica.** Un filtro que nadie toca es ruido con apariencia de utilidad.
- **Cero jerga técnica.** Los nombres de las tarjetas hablan de negocio, no de tablas ni de SQL.
- **Construir de verdad, no maquetar en una diapositiva.** El entregable incluye el panel real en Metabase, validado con datos reales.
- **Supuestos explícitos y degradación elegante.** Si un dato no existe como lo querías, propón la mejor aproximación y márcala.

Estos principios vienen del curso **"Gestión desde el dato"** (Módulo 5, *Diseñar para la acción*, y Módulo 1) y de Stephen Few, *Information Dashboard Design* (2006): un dashboard sirve para ver de un vistazo lo que requiere atención, no es un repositorio de gráficos. Fundamentos comunes en `FUNDAMENTOS-CURSO.md` (en la raíz del plugin).

## Resultado

- Una **especificación del cuadro de mando** (formato `assets/especificacion-cuadro-de-mando.md`): propósito en una frase, audiencia, jerarquía de métricas, boceto del layout, lista de tarjetas (métrica → visual → fuente), filtros, criterio de éxito y supuestos.
- El **cuadro de mando construido en Metabase**: una colección con las preguntas creadas y nombradas con claridad, y un dashboard con las tarjetas colocadas según la jerarquía y con sus filtros globales.
- Validado con alguien de la audiencia (responde su pregunta de un vistazo) y con el criterio de éxito acordado. Listo para presentarse con `storytelling-de-datos`.

## Referencias

- `references/principios-diseno-dashboard.md`: jerarquía visual, patrón estrella→tendencias→desgloses→detalle, qué visual para cada tipo de pregunta, densidad de información y errores frecuentes.
- `references/plantillas-por-audiencia.md`: tres plantillas de cuadro de mando (dirección, mando intermedio, operativo) con métricas, layout y frecuencia.
- `assets/especificacion-cuadro-de-mando.md`: la plantilla de la especificación a rellenar.

## Skills relacionadas

- **Antes:** `metodo-socratico` (aclarar propósito y audiencia si el encargo es vago) y `diseno-de-indicadores` (de aquí salen las métricas ya definidas).
- **Después:** `storytelling-de-datos` (cómo narrar el panel en una reunión y convertir las cifras en una decisión).
