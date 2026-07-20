# Validar el resultado antes de creérselo

Un número recién salido de Metabase **no es la verdad todavía**: es un candidato a verdad. Entre la consulta y la respuesta hay un paso obligatorio que casi nadie hace y que separa el análisis serio del peligroso: comprobar que el resultado es real. Esta guía es el checklist de ese paso.

La actitud correcta es la del escéptico amable: *"esto parece razonable, pero ¿cómo sé que no me estoy engañando?"*. Si un número te sorprende, sospecha del número antes que de la realidad.

## Checklist de validación

Pásalo siempre, en este orden. Basta con que uno falle para parar e investigar.

### 1. Orden de magnitud
¿El número está en el rango que esperarías? Si crees que el negocio hace unos cientos de pedidos al día y la consulta dice 7, o dice 4 millones, algo está mal **antes** de mirar los decimales.
- **Señal de alarma:** resultados con muchos más o muchos menos ceros de lo esperado.
- **Causas típicas:** filtro de más o de menos, unidad equivocada (céntimos por euros), un *join* que multiplica filas.

### 2. Los totales cuadran
Si has partido por una dimensión, ¿la suma de las partes da el total que esperabas? Saca el total general por separado y comprueba que las piezas suman eso.
- **Señal de alarma:** la suma de las categorías no coincide con el total, o lo supera.
- **Causas típicas:** filas que caen en dos categorías a la vez, nulos que no aparecen en ningún grupo, duplicados.

### 3. Número de filas razonable
¿Salen las filas que deberían? Si pediste 12 meses y salen 11, falta uno. Si esperabas un valor por cliente y salen el doble de filas que clientes, hay duplicación.
- **Señal de alarma:** menos grupos de los que existen, o muchos más.
- **Causas típicas:** un periodo sin datos que desaparece silenciosamente, o un *join* que duplica.

### 4. Nulos
¿Hay valores vacíos en las columnas que importan? Un nulo en la fecha hace que esa fila no entre en ningún mes; un nulo en el importe puede contar como cero o como nada según el cálculo.
- **Señal de alarma:** una categoría "(en blanco)" / "null" con peso, o totales más bajos de lo previsto.
- **Qué hacer:** decide explícitamente qué haces con los nulos (excluirlos, agruparlos aparte) y déjalo dicho.

### 5. Duplicados
¿Cada cosa se cuenta una sola vez? Es el error que más infla resultados sin que se note. Pasa sobre todo al cruzar tablas: un pedido con 3 líneas puede contarse 3 veces.
- **Señal de alarma:** conteos sospechosamente altos, importes inflados, "más clientes que personas".
- **Qué hacer:** cuenta valores **únicos** cuando la unidad lo exige; revisa si el cruce de tablas multiplica filas.

### 6. Zona horaria y límites de fecha
¿El periodo es exactamente el que pediste? Dos trampas: la **zona horaria** (un pedido de las 23:30 puede caer en otro día según el huso) y si el intervalo **incluye o no el último día**.
- **Señal de alarma:** un día o un mes con menos volumen de la cuenta justo en los bordes del periodo.
- **Qué hacer:** confirma qué columna de fecha usas y que el rango es cerrado donde toca (*del 1 al 31 incluido*).

### 7. Filtros realmente aplicados
¿Los filtros que dijiste están de verdad puestos? Es fácil hablar de "solo online" y que la consulta traiga todos los canales.
- **Señal de alarma:** el resultado no cambia al añadir un filtro que debería recortar, o aparecen categorías que habías excluido.
- **Qué hacer:** comprueba que cada filtro del plan está en la consulta; cuenta filas con y sin filtro para ver que recorta.

### 8. Denominador correcto (en tasas y promedios)
¿Estás dividiendo entre lo que toca? La mayoría de porcentajes erróneos vienen de un denominador equivocado.
- **Señal de alarma:** una tasa imposible (>100%) o absurdamente baja/alta.
- **Qué hacer:** di en voz alta numerador y denominador: *"compras dividido entre visitas"*. Si suena raro, lo es.

### 9. Sesgo de supervivencia y datos que faltan
¿Estás midiendo solo lo que ha "sobrevivido"? Si analizas clientes actuales, no ves a los que se fueron; si la tabla solo guarda pedidos completados, los abandonados no existen para ti.
- **Señal de alarma:** conclusiones demasiado optimistas, métricas que solo pueden mirar hacia los que siguen.
- **Qué hacer:** pregúntate quién o qué **no aparece** en la tabla y cómo eso sesga la lectura.

### 10. Coherencia con lo que ya se sabe
¿El resultado encaja con lo que el negocio ya cree saber? No para forzarlo a confirmar prejuicios, sino para detectar sorpresas que merecen una segunda mirada.
- **Señal de alarma:** un número que contradice de plano algo conocido y verificado.
- **Qué hacer:** si choca, valida el dato **dos veces** antes de defenderlo. Puede ser un hallazgo real... o un error.

## Cuando algo falla

- **No maquilles el número.** Vuelve atrás: normalmente el problema está en la tabla elegida (`read_resource`) o en la consulta (filtros, cruces, fechas).
- **Aísla la causa con un caso pequeño.** Mira una fila o un día concreto y sigue el cálculo a mano: suele revelar el fallo enseguida.
- **Si el resultado es raro pero correcto**, no es un error de validación: es un hallazgo. Ahí encadena con `investigacion-de-causas`.

## El cierre de la validación

Antes de interpretar, di explícitamente qué comprobaste: *"He verificado orden de magnitud, que no hay duplicados, que el periodo es enero–mayo cerrado y que el filtro de canal está aplicado; los nulos de fecha (12 filas) los he excluido."* Esa frase va a la bitácora y es lo que permite defender el número con la cabeza alta.
</content>
