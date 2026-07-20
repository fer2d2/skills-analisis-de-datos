# Principios de diseño de un cuadro de mando

Guía de criterio para diseñar paneles que la gente mire y use. No son reglas de estética: son reglas para que una decisión salga rápido y bien de una pantalla.

## La idea central: un cuadro = una pregunta y una audiencia

Antes de pensar en gráficos, fija dos cosas: **qué pregunta responde** el panel y **a quién**. Si no caben en una frase del tipo *"Responde [pregunta] para [audiencia] que necesita [decisión]"*, el alcance es demasiado ancho. La tentación de "que también sirva para el equipo de ventas, y de paso para operaciones" es la que mata los dashboards: acaban sirviendo a nadie. Dos audiencias = dos cuadros, no uno con el doble de filtros.

## Diseñar para la acción (Few, 2006)

Stephen Few lo dejó claro en *Information Dashboard Design* (2006): un dashboard sirve para **ver de un vistazo lo que requiere atención**, no es un repositorio de gráficos. De ahí salen tres reglas que el curso "Gestión desde el dato" recoge como columna vertebral del diseño:

- **Regla de los 5–7 indicadores por vista.** "Menos es más." Por debajo de cinco la vista se queda corta; más allá de siete, la atención se dispersa y la vista deja de usarse. Si necesitas más, parte el panel.
- **Cada widget debe provocar una decisión.** Antes de incluir un gráfico, pregúntate qué hace el usuario cuando ese dato cambia. Si no cambia ninguna acción, sobra. Un indicador que no provoca acción es **ruido**.
- **Evita el "data vomit" (o "data dump").** Volcar todos los datos disponibles "por si acaso" no informa: satura. Cura sin piedad; el valor está en lo que se quita, no en lo que se amontona.

## Jerarquía visual: lo importante manda

El ojo de quien abre el panel aterriza **arriba a la izquierda** y baja en zigzag. Coloca ahí lo que más importa. La jerarquía de un buen cuadro de mando tiene tres niveles:

1. **Número(s) estrella.** Uno, como mucho dos. Es lo primero que la audiencia quiere saber: *"¿vamos bien o mal?"*. Va arriba, grande, con su comparativa (vs. mes anterior, vs. objetivo) y, si procede, su semáforo.
2. **Métricas de apoyo.** Tres a cinco. Contextualizan o explican la estrella: si la estrella son los ingresos, el apoyo puede ser número de pedidos, ticket medio y tasa de conversión. Tamaño medio, debajo o al lado de la estrella.
3. **Desgloses de detalle.** Los cortes: por segmento, producto, región, canal. Responden al *"¿y de dónde viene?"*. Van más abajo, porque solo se miran cuando la estrella o el apoyo encienden una alarma.

## Jerarquía visual: semáforos, sparklines y excepciones

La jerarquía no es solo dónde va cada tarjeta, también es **cómo se codifica el estado** para que el ojo vaya directo a lo que importa:

- **Semáforos (verde / ámbar / rojo)** para el estado: comunican "¿estamos bien?" sin que haya que leer cifras. Úsalos con criterio y con umbrales definidos; el color debe significar siempre lo mismo en todo el panel.
- **Sparklines** (mini-gráficos de línea sin ejes) para la tendencia: muestran en un centímetro si algo sube, baja o se estabiliza, junto al número actual.
- **Resalta las excepciones, no todo por igual.** Lo que se sale de lo normal (lo que está en rojo, lo que rompe la tendencia) debe saltar a la vista; lo que va según lo previsto puede quedar discreto. Si todo grita, nada se oye. La función del dashboard es señalar lo que requiere atención, no pintar cada dato con la misma intensidad.

## El patrón de lectura: estrella → tendencias → desgloses → detalle

Ordena las tarjetas de arriba abajo siguiendo cómo razona una persona ante una pregunta:

1. **Estrella** — *"¿cómo vamos?"* → el número clave, ahora.
2. **Tendencias** — *"¿mejorando o empeorando?"* → la evolución en el tiempo (líneas).
3. **Desgloses** — *"¿dónde está el problema o la oportunidad?"* → comparativas por categoría (barras).
4. **Detalle** — *"déjame ver los casos concretos"* → tablas para inspeccionar registros.

Este orden imita el proceso mental de quien decide: primero el titular, luego la dirección, luego el porqué, y solo al final la letra pequeña. Un panel que respeta este patrón se entiende sin manual de instrucciones.

## Qué visual para cada tipo de pregunta

El visual no se elige por gusto, sino por la pregunta que responde:

| La pregunta es... | El visual es... | Por qué |
|---|---|---|
| "¿Cómo evoluciona en el tiempo?" | **Línea** | El ojo lee la pendiente como tendencia de forma natural. |
| "¿Cómo se comparan estas categorías?" | **Barras** (horizontales si los nombres son largos) | La longitud es el atributo más fácil de comparar con precisión. |
| "¿Cuánto es este único número clave?" | **Número grande** con comparativa | Cero ruido; el titular se lee de un vistazo. |
| "¿Voy bien respecto a un objetivo?" | **Número grande con meta** o **medidor/gauge** sobrio | Muestra valor y referencia juntos. |
| "¿Qué parte representa cada trozo del total?" | **Barras apiladas** o, con cuidado, **tarta** | Solo si hay pocas categorías (2–4) y la suma es 100% real. |
| "¿Qué registros concretos hay detrás?" | **Tabla** | Para inspeccionar el detalle accionable, no para comparar de un vistazo. |
| "¿Cómo se relacionan dos variables?" | **Dispersión (scatter)** | Revela correlación y casos atípicos. |
| "¿Dónde, geográficamente?" | **Mapa** | Solo si la geografía es la pregunta, no de adorno. |

Regla práctica: si tienes que añadir una leyenda larga o explicar el gráfico, probablemente has elegido mal el visual.

## Densidad de información: ni vacío ni abarrotado

- **Tope de métricas: 10–12.** Por encima, la atención se reparte y nada destaca. Si te sobran, parte el panel o manda lo secundario a un segundo cuadro de mando enlazado.
- **Tamaño = importancia.** La estrella ocupa más que un desglose. Si todo es del mismo tamaño, has renunciado a la jerarquía.
- **Espacio en blanco a favor.** El hueco entre tarjetas no es desperdicio: es lo que deja respirar y guía la mirada.
- **Agrupa lo relacionado.** Las métricas que se leen juntas (las de un mismo embudo, por ejemplo) van juntas, no dispersas por el panel.
- **Consistencia.** Mismos colores para los mismos conceptos en todo el panel; mismos formatos de fecha y de número. El rojo siempre significa lo mismo.

## Filtros: cada uno se justifica

Los filtros globales (fecha, segmento) dan flexibilidad, pero cada uno añade una decisión que tomar a quien mira. Justifícalos:

- **Fecha**: casi siempre va. Es el corte más natural ("este mes", "este trimestre").
- **Segmento clave** (región, línea de producto, canal): solo si la audiencia de verdad va a comparar segmentos. Si dirección nunca filtra por región, ese filtro sobra.
- **Drill-down**: deja que se pueda hacer clic en una barra para bajar al detalle, pero no lo conviertas en obligatorio para entender el panel. El cuadro debe responder la pregunta principal **sin tocar nada**.

Prueba del filtro: *"¿quién va a usar este filtro y para qué decisión?"*. Si la respuesta es "por si acaso", fuera.

## El anti-patrón Dashboard Cementerio

El "Dashboard Cementerio" es el cuadro de mando que costó esfuerzo construir y que **nadie usa**. Es el fracaso más común y el que esta skill existe para evitar.

**Síntomas:**

- Nadie lo abre salvo para presentarlo a dirección (una vez al trimestre, o al año).
- Tiene más de 15 widgets en una sola pantalla.
- No contesta preguntas concretas: muestra datos "por si acaso".
- Cuando un gráfico cambia de color, nadie sabe qué hacer.
- Solo lo entiende quien lo diseñó.

**Causa raíz:** el proceso de creación fue **al revés**. Se empezó por *"¿qué datos tenemos?"* en lugar de *"¿qué decisión hay que tomar?"*. Cuando arrancas por los datos disponibles, acabas pintando todo lo que cabe; cuando arrancas por la decisión, el panel se diseña solo.

**Ejemplo comparado (curso "Gestión desde el dato"):** un Ayuntamiento con un dashboard cementerio —25 gráficos, mapas de calor, filtros por 12 dimensiones— que el concejal mira una vez al año, frente al dashboard **útil**: 5 indicadores diarios — incidencias abiertas pendientes de asignar (objetivo <10), tiempo medio de resolución esta semana vs. la anterior, top 3 tipos de incidencia, % resueltas en plazo y nº de reabiertas. El responsable lo revisa cada mañana y, si las pendientes superan 10, reasigna recursos antes de las 10:00. El primero almacena datos; el segundo provoca una acción concreta cada día.

## Errores frecuentes (y cómo evitarlos)

- **Demasiadas métricas.** El error número uno. Veinte gráficos = ninguno se mira. Cura sin piedad: si no responde a la pregunta del propósito, fuera.
- **Sin jerarquía.** Todo del mismo tamaño y sin orden: la audiencia no sabe por dónde empezar. Pon una estrella y respétala.
- **Tartas mal usadas.** Tartas con ocho porciones, o con porcentajes que no suman 100, o para comparar magnitudes parecidas (el ojo no distingue 22% de 25% en un círculo). Usa barras salvo que sean 2–4 trozos de un todo real.
- **Exceso de filtros.** Diez desplegables arriba que nadie toca. Cada filtro no usado es ruido. Quédate con los que se ganan el sitio.
- **Vanidad sobre utilidad.** Gráficos espectaculares (mapas de calor, radares, 3D) que impresionan en la demo y no se entienden en el día a día. Prioriza claridad sobre lucimiento.
- **Nombres técnicos.** Tarjetas llamadas *"query_v2_final"*. La audiencia lee el título: que hable de negocio.
- **Sin comparativa.** Un número solo ("ventas: 84.000") no dice si es bueno o malo. Acompáñalo siempre de una referencia: vs. periodo anterior, vs. objetivo.
- **Ejes manipulados.** Ejes que no empiezan en cero en gráficos de barras exageran diferencias. Honestidad visual siempre.
