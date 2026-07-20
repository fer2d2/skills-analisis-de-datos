---
name: analisis-guiado-metabase
description: Actívala cuando el consultor tiene una pregunta de negocio ("¿cuántos clientes nuevos hubo en mayo?", "¿qué producto vende más?") y quiere la respuesta con datos de Metabase sin escribir SQL. La skill traduce la pregunta a una consulta, la ejecuta de verdad, valida el resultado y lo interpreta en lenguaje llano.
---

# Análisis guiado con Metabase

Esta es la skill que más se usa con Metabase. El consultor pregunta en lenguaje de negocio; la skill hace el trabajo técnico por debajo: encuentra la tabla correcta, construye la consulta, la ejecuta, **valida que el resultado tiene sentido** y lo devuelve interpretado. El consultor nunca escribe SQL ni toca el editor de Metabase: solo formula la pregunta y entiende la respuesta.

La regla que gobierna todo: **no te creas un número hasta haberlo validado.** Un dato mal calculado entregado con seguridad hace más daño que un "no lo sé". Por eso aquí ejecutar es la mitad del trabajo; la otra mitad es comprobar que lo que salió es real.

## Cuándo usarla

- El consultor tiene una pregunta concreta que se responde con datos: *"¿cuántos pedidos hicimos la semana pasada?"*, *"¿cuál es el ticket medio por región?"*, *"¿cuántos clientes no han vuelto a comprar desde enero?"*.
- Hay un Metabase conectado y la respuesta vive en alguna tabla, aunque el consultor no sepa en cuál.
- Se necesita un **número o una tabla de resultados** para tomar una decisión o sostener un argumento, no un dashboard entero.
- El consultor quiere "mirar el dato" pero no sabe SQL ni cómo está organizada la base de datos.
- Quieres dejar la consulta **guardada y reutilizable** para no repetir el trabajo el mes que viene.

Si la pregunta todavía es vaga o no está claro para qué se quiere el dato, primero pasa por `metodo-socratico`. Si al obtener el resultado aparece una **anomalía** (una caída rara, un pico inexplicable), salta a `investigacion-de-causas`. Para **comunicar** el hallazgo, encadena con `storytelling-de-datos` o `informe-ejecutivo`.

## Proceso

Se avanza en orden. No se ejecuta nada hasta tener clara la pregunta y dónde vive el dato, y no se interpreta nada hasta haberlo validado.

1. **Concreta la pregunta y su unidad de análisis.** Antes de tocar Metabase, deja claro qué representa **una fila** del resultado que buscas: *"cada fila es un cliente", "cada fila es un mes", "cada fila es un pedido"*. Fija también el **periodo** (*"de enero a mayo de 2026"*) y el **segmento** (*"solo España", "solo el canal online"*). Si la pregunta es ambigua —*"¿cómo van las ventas?"*— no adivines: lanza las preguntas socráticas de abajo. Una pregunta mal acotada produce un número técnicamente correcto que responde a otra cosa.

2. **Localiza los datos con `search` y entiéndelos con `read_resource`.** Usa `search` para encontrar tablas, colecciones o preguntas ya existentes que tengan que ver con el tema (*busca "pedidos", "clientes", "facturación"*). Cuando encuentres candidatas, usa `read_resource` para leer su esquema y confirmar qué significa **cada columna en términos de negocio**: qué es la clave, qué columna es la fecha relevante, qué unidad tiene el importe (¿euros?, ¿céntimos?), si hay una columna de estado que distingue lo válido de lo anulado. Si ya existe una pregunta que responde casi lo mismo, reutilízala antes de construir desde cero. Apóyate en `references/traducir-pregunta-a-datos.md`.

3. **Declara el plan de análisis en una frase y enséñaselo al consultor.** Antes de ejecutar nada, escribe el plan en lenguaje llano: *"Vamos a contar pedidos únicos, agrupados por mes, entre el 1 de enero y el 31 de mayo de 2026, solo del canal online, excluyendo los anulados."* Esa frase contiene la métrica, la dimensión, el periodo y los filtros. Si el consultor asiente, sabes que vas a responder a su pregunta y no a otra. Si corrige algo, mejor ahora que después de ejecutar.

4. **Construye y ejecuta la consulta.** Usa `construct_query` para armar la consulta estructurada (tabla, métrica, agrupación, filtros, orden) y `execute_query` para lanzarla. Si lo que pide el consultor no se puede expresar con la consulta estructurada —un cálculo a medida, una comparación entre periodos, una lógica especial— usa `execute_sql` con SQL escrito por ti. En cualquier caso, **el consultor no ve ni escribe SQL**: tú le explicas en una frase qué acabas de pedirle a la base de datos.

5. **VALIDA el resultado antes de interpretarlo.** Este paso no es opcional. Pregúntate: ¿el **orden de magnitud** tiene sentido? (si esperabas miles y salen siete, algo falla). ¿El número de filas es el que debería? ¿Hay **nulos o duplicados** que inflen o vacíen el resultado? ¿El **periodo** y los **filtros** que pediste están realmente aplicados? ¿El **denominador** de la tasa es el correcto? Si algo chirría, **vuelve atrás** —normalmente al paso 2 o 4— y corrígelo; no maquilles un número raro. Sigue el checklist completo de `references/validar-resultado.md`.

6. **Interpreta en lenguaje de negocio.** Una vez validado, traduce el resultado a una respuesta clara: **qué responde** exactamente la pregunta, **qué NO responde** (*"esto cuenta pedidos, no ingresos"*), y qué **matices o limitaciones** tiene (*"faltan los datos de marzo", "excluye devoluciones"*). Un número sin contexto es un número peligroso; dale al consultor el dato y la frase que puede repetir con seguridad ante su cliente.

7. **Guarda la consulta como pregunta reutilizable y registra el análisis.** Si el resultado aporta y se va a volver a necesitar, usa `create_question` para guardarlo en Metabase con un nombre claro y en la colección adecuada, de modo que el consultor pueda volver a abrirlo sin repetir todo. Rellena `assets/bitacora-de-analisis.md` con la pregunta, el plan, la fuente, el resultado, las validaciones y la interpretación: ese registro es el artefacto reutilizable que queda del trabajo.

8. **Decide el siguiente paso.** Si la respuesta cierra la pregunta, perfecto. Si reveló una anomalía, encadena con `investigacion-de-causas`. Si hay que presentarla a alguien, pasa a `storytelling-de-datos` o `informe-ejecutivo`. Deja siempre apuntado cuál es el siguiente movimiento.

> **Regla de oro:** ejecutar es fácil; lo difícil es saber si el número es verdad. Dedica al paso 5 tanto cuidado como a todos los anteriores juntos.

## Preguntas socráticas clave

Cuando la pregunta de negocio no está lo bastante acotada para traducirla a datos, agrupa 3–5 de estas y espera respuesta antes de ejecutar (más en `metodo-socratico`):

- **Unidad de análisis:** *"Cuando preguntas '¿cuántos clientes?', ¿cuentas personas, cuentas, o pedidos? ¿Una fila del resultado es un cliente o una compra?"*
- **Periodo:** *"¿Qué ventana de tiempo te interesa exactamente? ¿Por fecha de pedido o por fecha de pago?"*
- **Métrica:** *"'Ventas' ¿es número de pedidos, importe facturado, o importe cobrado? ¿Con o sin IVA? ¿Con o sin devoluciones?"*
- **Segmento y filtros:** *"¿Todo el negocio o solo un país / canal / línea de producto? ¿Incluimos los anulados o de prueba?"*
- **Qué cuenta como válido:** *"¿Qué estados de pedido cuentan? ¿Un cliente que pidió y devolvió, cuenta?"*
- **Para qué:** *"¿Qué decisión vas a tomar con este número? Eso me dice cuánta precisión necesitas."*

Si el consultor no sabe una respuesta, esa es justo la pregunta que debe llevar a su cliente. Hazla explícita.

## En Metabase

Qué tools del MCP usa la skill y en qué orden:

1. **`search`** — primero, para localizar la tabla, colección o pregunta existente relevante a partir de palabras de negocio (paso 2).
2. **`read_resource`** — a continuación, para leer el esquema de la tabla o el detalle de una pregunta y entender qué significa cada columna (paso 2).
3. **`construct_query`** — para armar la consulta estructurada (métrica, dimensión, filtros) sin escribir SQL (paso 4).
4. **`execute_query`** — para ejecutar esa consulta estructurada y traer los resultados (paso 4).
5. **`execute_sql`** — alternativa cuando hace falta algo a medida que la consulta estructurada no cubre; el SQL lo escribe la skill, no el consultor (paso 4).
6. **`create_question`** — al final, para guardar la consulta validada como pregunta reutilizable en Metabase (paso 7).

Orden típico: `search` → `read_resource` → `construct_query`/`execute_query` (o `execute_sql`) → validar → `create_question`.

## Qué necesita la skill (entradas)

- **Imprescindible:** la pregunta de negocio, aunque venga en bruto (*"¿cuántos clientes nuevos tuvimos?"*).
- **Imprescindible:** acceso al Metabase por MCP.
- **Muy útil:** el periodo de interés y el segmento (país, canal, producto).
- **Útil:** cómo define el negocio los conceptos clave (qué es "cliente activo", qué estados de pedido cuentan, si los importes llevan IVA).
- **Útil:** para qué se va a usar el dato (qué decisión depende de él).
- Si falta algo de esto, no se ejecuta a ciegas: se pregunta primero (ver preguntas socráticas).

## Resultado

- Una **respuesta con datos** a la pregunta de negocio, ya validada e interpretada en lenguaje llano.
- `assets/bitacora-de-analisis.md` relleno: pregunta, plan en una frase, fuente de datos (tabla/pregunta de Metabase), resultado, validaciones hechas, interpretación, limitaciones, supuestos y siguiente paso.
- Si aporta, una **pregunta guardada en Metabase** (vía `create_question`) lista para reutilizar.
- Una recomendación de **qué skill activar a continuación** (`investigacion-de-causas` si hay anomalía; `storytelling-de-datos` / `informe-ejecutivo` para comunicar).
</content>
</invoke>
