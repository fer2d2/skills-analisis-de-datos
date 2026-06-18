# Traducir una pregunta de negocio a una consulta de datos

El consultor habla en lenguaje de negocio; la base de datos entiende otra cosa. Esta guía explica cómo cruzar ese puente **sin escribir SQL delante del consultor**, descomponiendo cualquier pregunta en cuatro piezas y reconociendo el patrón al que pertenece.

## Las cuatro piezas de toda pregunta

Casi cualquier pregunta analítica se descompone en estas cuatro piezas. Identifícalas antes de tocar Metabase:

1. **Métrica (qué medimos).** El número que va al centro. Ejemplos: número de pedidos, importe facturado, número de clientes distintos, ticket medio, tasa de conversión. Ojo a la diferencia entre **contar filas** (¿cuántos pedidos?) y **contar cosas únicas** (¿cuántos clientes distintos?): no es lo mismo y se confunde a menudo.

2. **Dimensión (cómo lo partimos).** El "por…" de la pregunta. *"Ventas **por mes**", "clientes **por país**", "pedidos **por canal**"*. Una pregunta puede no tener dimensión (un único número total) o tener varias (ventas por mes y por país). Cada dimensión añade una forma de cortar el dato.

3. **Filtro (qué incluimos y qué dejamos fuera).** El recorte: *"solo España", "solo pedidos pagados", "excluyendo devoluciones y pedidos de prueba"*. Los filtros que **no** se ponen son tan importantes como los que sí: si no excluyes los anulados, los estás contando.

4. **Periodo (qué ventana de tiempo).** *"De enero a mayo de 2026"*. Aquí hay dos trampas frecuentes: **qué fecha** se usa (fecha de pedido, de pago, de envío, de alta) y **si el intervalo incluye o no el último día**. Decláralo siempre de forma explícita.

A esto se suma una decisión transversal:

- **Granularidad (nivel de detalle de la fecha o la agrupación).** ¿Por día, por semana, por mes, por trimestre? La granularidad cambia por completo la lectura: una caída diaria puede ser ruido; una caída mensual, una tendencia.

## Cómo describir el plan sin SQL

Una vez tienes las cuatro piezas, escríbelas en una sola frase de negocio y enséñasela al consultor antes de ejecutar. Plantilla:

> "Vamos a **[métrica]**, agrupado por **[dimensión]**, entre **[periodo]**, solo de **[filtro]**, excluyendo **[lo que dejamos fuera]**."

Ejemplo: *"Vamos a sumar el importe facturado, agrupado por mes, entre enero y mayo de 2026, solo del canal online, excluyendo pedidos anulados y de prueba."* Si el consultor reconoce su pregunta en esa frase, vas bien. Si frunce el ceño, ajusta antes de gastar una ejecución.

## Patrones frecuentes (y cómo se nombran sin jerga)

La mayoría de preguntas caen en uno de estos patrones. Reconocer el patrón te dice qué consulta construir.

### 1. Conteo
**Pregunta tipo:** *"¿Cuántos pedidos hubo en mayo?"*, *"¿Cuántos clientes nuevos?"*
**Qué hace:** cuenta filas que cumplen un filtro. Cuidado con el conteo de **valores únicos** (clientes distintos) frente al de filas (pedidos). Si el cliente puede aparecer varias veces, cuentas clientes únicos, no líneas.
**Cómo lo dices:** *"Voy a contar cuántos pedidos hay entre el 1 y el 31 de mayo."*

### 2. Suma (total)
**Pregunta tipo:** *"¿Cuánto facturamos el trimestre pasado?"*
**Qué hace:** suma una columna de importe sobre las filas que cumplen el filtro.
**Trampa:** confirma la **unidad** (euros vs. céntimos) y si el importe lleva IVA o no.
**Cómo lo dices:** *"Voy a sumar el importe de todos los pedidos pagados del primer trimestre."*

### 3. Promedio / valor medio
**Pregunta tipo:** *"¿Cuál es el ticket medio?"*
**Qué hace:** divide un total entre un conteo. Aquí el **denominador** es crítico: ticket medio = importe total / número de pedidos, no / número de clientes.
**Cómo lo dices:** *"Voy a dividir el importe total entre el número de pedidos para sacar el ticket medio."*

### 4. Tasa o ratio (porcentaje)
**Pregunta tipo:** *"¿Qué porcentaje de visitas acaba en compra?"*, *"¿Qué tasa de devolución tenemos?"*
**Qué hace:** un numerador entre un denominador, en porcentaje. La pregunta clave siempre es **qué va abajo**: tasa de conversión = compras / visitas; tasa de devolución = devueltos / vendidos. Equivocar el denominador da un porcentaje sin sentido.
**Cómo lo dices:** *"Voy a calcular cuántos de cada 100 visitantes terminan comprando."*

### 5. Comparación entre periodos
**Pregunta tipo:** *"¿Vendimos más este mes que el anterior?"*, *"¿Cómo vamos respecto al año pasado?"*
**Qué hace:** la misma métrica en dos ventanas de tiempo, y la diferencia (absoluta y en %). Cuida que los periodos sean **comparables**: un mes en curso a medias no se compara con un mes completo; misma cantidad de días laborables, misma estacionalidad.
**Cómo lo dices:** *"Voy a comparar la facturación de mayo con la de abril y te doy la diferencia en euros y en porcentaje."*

### 6. Top-N (ranking)
**Pregunta tipo:** *"¿Cuáles son los 10 productos que más venden?"*, *"¿Qué clientes facturan más?"*
**Qué hace:** ordena por una métrica de mayor a menor y se queda con los primeros N. Decide si el ranking es por **unidades** o por **importe** (no dan el mismo orden) y qué pasa con los empates.
**Cómo lo dices:** *"Voy a ordenar los productos por importe vendido y te enseño los 10 primeros."*

### 7. Evolución temporal (serie)
**Pregunta tipo:** *"¿Cómo han evolucionado las ventas este año?"*
**Qué hace:** la métrica agrupada por una dimensión de tiempo (día/semana/mes). Elige la **granularidad** según el ruido: para ver tendencia, mensual; para detectar un evento concreto, diaria.
**Cómo lo dices:** *"Voy a sacar la facturación mes a mes desde enero para ver la tendencia."*

### 8. Cruce de dos dimensiones
**Pregunta tipo:** *"Ventas por país y por canal."*
**Qué hace:** la métrica partida por dos dimensiones a la vez (una tabla cruzada). Útil pero genera muchas filas; conviene un Top-N o un filtro encima para que sea legible.
**Cómo lo dices:** *"Voy a sacar la facturación separada por país y dentro de cada país por canal."*

## Antes de ejecutar, comprueba

- ¿Tengo identificadas las **cuatro piezas** (métrica, dimensión, filtro, periodo)?
- ¿Sé qué representa **una fila** del resultado?
- ¿He confirmado la **unidad** de los importes y qué **fecha** uso?
- ¿He decidido qué **dejo fuera** (anulados, pruebas, devoluciones)?
- ¿El consultor ha visto el **plan en una frase** y lo ha validado?

Si todo está, construye la consulta (`construct_query`/`execute_query`, o `execute_sql` si el patrón lo exige) y pasa a validar el resultado con `references/validar-resultado.md`.
</content>
