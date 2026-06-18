---
name: investigacion-de-causas
description: Úsala cuando un indicador sube o baja de forma inesperada y hay que diagnosticar el porqué de forma estructurada, sin saltar a conclusiones, para pasar de "el churn subió un 12%" a "el churn subió por el segmento X tras el cambio Y".
---

# Investigación de causas

Cuando una métrica se mueve, la reacción natural es buscar un culpable y contar la primera historia que encaje: "subió el churn porque el producto ha empeorado", "cayeron las ventas por la competencia". Casi siempre es la explicación equivocada, y a veces ni siquiera ha pasado nada: el "cambio" era un dato incompleto del último mes o una definición que alguien tocó sin avisar. Esta skill impone disciplina: primero confirmar que el cambio es **real**, luego localizar **dónde** se concentra, y solo entonces preguntar **por qué**, contrastando cada hipótesis con datos.

El objetivo es llegar a una conclusión defendible: la causa más probable, la evidencia que la sostiene, el nivel de confianza honesto y la acción recomendada. No un relato bonito, sino un diagnóstico que aguante que alguien lo discuta.

## Cuándo usarla

Úsala cuando:

- Un KPI se ha movido más de lo esperado y alguien pregunta "¿qué ha pasado?": el churn sube, las ventas caen, el tiempo de carga se dispara, la conversión se desploma.
- Aparece una alarma en un cuadro de mando (un semáforo en rojo) y hay que explicar el porqué antes de actuar.
- Tienes una correlación llamativa ("desde que cambiamos X, bajó Y") y necesitas comprobar si es causa real o casualidad.
- Sospechas que un agregado engaña: el total mejora pero te huele que algún segmento importante está empeorando (efecto Simpson).

No la uses para definir qué medir (eso es `diseno-de-indicadores`) ni para construir el panel donde se ve la métrica (`cuadro-de-mando-metabase`). Aquí ya hay un movimiento sobre la mesa y toca explicarlo. Si lo que quieres es explorar datos en general sin una hipótesis concreta, usa `analisis-guiado-metabase`.

## Proceso

1. **Definir el cambio con precisión.** Antes de investigar nada, fija exactamente qué se movió: qué métrica (con su definición), cuánto (en puntos y en porcentaje), en qué periodo y **respecto a qué referencia**. "El churn subió" no es investigable; "el churn mensual de clientes de pago pasó del 4,1% en abril al 4,6% en mayo, +0,5 puntos, +12% relativo, comparado con el mes anterior" sí lo es. Decide y deja escrita la referencia: ¿comparas con el mes pasado, con el mismo mes del año anterior, con la media de los últimos seis meses? Una comparación mal elegida fabrica cambios que no existen.

2. **Confirmar que el cambio es real (paso cero).** Este es el paso que casi todos se saltan y el que más errores evita. Antes de buscar causas, descarta que sea un **artefacto**: ¿se ha cambiado la definición o la fórmula de la métrica? ¿El último periodo está **incompleto** (mes a medias, datos que aún entran con retraso)? ¿Es **estacionalidad** normal (agosto, navidades, fines de semana)? ¿Es **efecto base** (el periodo de referencia era anormalmente alto o bajo)? ¿Ha cambiado el **tracking** o la forma de recoger el dato? Recorre el checklist de `references/marco-causa-raiz.md`. Si el cambio resulta ser un artefacto, el trabajo termina aquí: dilo claramente y evita una caza de brujas inútil.

3. **Localizar dónde se concentra.** Un cambio agregado casi nunca está repartido por igual: suele venir de un segmento concreto. Descompón la métrica por las dimensiones relevantes —segmento de cliente, geografía, canal de adquisición, producto o plan, cohorte temporal, dispositivo— y mira en cuál se concentra el movimiento. Apóyate en `analisis-guiado-metabase` para construir las consultas; usa `construct_query` o `execute_query` para cortar la métrica por cada dimensión y compara el "antes" con el "después". El patrón típico es "el churn global subió +0,5 puntos, pero **todo** viene del plan Básico en España, que pasó del 6% al 11%; el resto está plano". Eso es el foco.

4. **Formular el árbol de hipótesis.** Con el foco localizado, enumera las explicaciones posibles **antes** de enamorarte de ninguna. Para cada hipótesis, escribe explícitamente qué dato la **confirmaría** y qué dato la **descartaría**. "Subió el churn del plan Básico porque subimos el precio en mayo" → se confirma si el churn se dispara justo en los clientes que vieron la subida y no en los demás; se descarta si los clientes a precio antiguo también se van. Una hipótesis que no se puede probar ni con un dato ni con otro no es una hipótesis, es una opinión: déjala fuera.

5. **Contrastar las hipótesis con datos.** Una a una, busca en Metabase la prueba que definiste y ve **descartando**. La actitud correcta es intentar tumbar cada hipótesis, no confirmarla: si sobrevive a un intento honesto de refutarla, gana fuerza. Usa `execute_query` o `execute_sql` para las consultas de contraste. Anota el veredicto de cada una —confirmada, descartada, sin datos suficientes— en la tabla de hipótesis. No pares en la primera que encaje: a menudo conviven dos causas.

6. **Distinguir causa de correlación y vigilar el efecto Simpson.** Que dos cosas se muevan a la vez no significa que una cause la otra; puede haber una tercera variable detrás, o ser pura coincidencia temporal. Pregúntate: ¿hay un mecanismo que explique cómo A provoca B? ¿El cambio en la supuesta causa precede al del efecto? Y comprueba la **paradoja de Simpson**: que el agregado no esté ocultando lo contrario en los segmentos (un total que sube mientras cada grupo por separado baja, solo porque cambió el peso de los grupos). Si no segmentas, te la juegas. El detalle y un ejemplo están en `references/marco-causa-raiz.md`.

7. **Concluir y registrar.** Cierra con la **causa más probable**, la evidencia concreta que la sostiene (las consultas y los números, no una intuición), el **nivel de confianza** honesto (alta / media / baja, según la fuerza de la evidencia) y la **acción recomendada**. Aplica los "5 porqués" para no quedarte en el síntoma: "subió el churn → porque subimos el precio → porque no avisamos con antelación → porque no había proceso de comunicación de cambios → ...". Vuelca todo en la plantilla `assets/informe-causa-raiz.md`. Si hay que comunicarlo a dirección, pásalo a `informe-ejecutivo` o `storytelling-de-datos`.

## Qué necesita la skill (entradas)

- **El cambio a investigar**, lo más concreto posible: qué métrica, cuánto se movió y respecto a qué. Si solo tienes "algo va mal", empieza por las preguntas socráticas.
- **La definición exacta de la métrica** (de `diseno-de-indicadores` o de la ficha del indicador). Sin saber qué incluye y excluye, no puedes ni confirmar que el cambio es real.
- **Acceso al Metabase** del cliente con las tablas que permiten segmentar: clientes, pedidos, eventos, con sus dimensiones (plan, país, canal, fecha de alta).
- **Contexto de lo que pasó en el negocio** en ese periodo: cambios de precio, campañas, lanzamientos, incidencias técnicas, cambios en el equipo. Muchas causas no están en los datos, sino en el calendario de la empresa.

Si falta lo esencial, dilo y trabaja con supuestos explícitos en lugar de inventar una causa que suene convincente.

## Preguntas socráticas clave

Cuando falte contexto, antes de investigar pregunta (elige 3–5):

1. "¿Cuánto se ha movido exactamente y respecto a qué lo estáis comparando: el mes pasado, el mismo mes del año anterior, la media?"
2. "¿Está cerrado el periodo o aún entran datos? ¿Se ha tocado hace poco la definición o la forma de medirlo?"
3. "¿Es la primera vez que veis este movimiento o pasa cada año por estas fechas?"
4. "¿Qué cambió en el negocio ese mes: precios, campañas, lanzamientos, alguna incidencia?"
5. "Si tuvierais que apostar, ¿cuál creéis que es la causa? (para tenerla como hipótesis, no como conclusión)"
6. "¿Qué decisión vais a tomar con el diagnóstico? Eso marca cuánta profundidad y confianza necesitamos."

## Principios

- **Confirmar antes de culpar.** El paso cero no es opcional: medio diagnóstico fallido es perseguir un cambio que nunca ocurrió.
- **Entender antes de producir.** Mejor cinco preguntas que una causa inventada que encaje con el prejuicio del cliente.
- **Causa no es correlación.** Exige un mecanismo y un orden temporal; desconfía de los agregados sin segmentar.
- **Supuestos explícitos.** Toda inferencia que no esté probada con datos va marcada como supuesto y con su nivel de confianza.
- **Degradación elegante.** Si una hipótesis no se puede contrastar con los datos disponibles, dilo y baja la confianza; no la cuentes como cierta.
- **El resultado es un artefacto reutilizable.** El informe de causa raíz queda escrito, con su evidencia, para que cualquiera pueda revisarlo y discutirlo.

## Resultado

Un **informe de causa raíz** (formato `assets/informe-causa-raiz.md`) con: la definición precisa del cambio, la comprobación de que es real (artefactos descartados), dónde se concentra (tabla por segmento), la tabla de hipótesis con su prueba y veredicto, la causa más probable con su evidencia, el nivel de confianza, la acción recomendada, los supuestos y las preguntas pendientes. Un diagnóstico que aguanta el escrutinio, listo para decidir o para comunicarse con `informe-ejecutivo` / `storytelling-de-datos`.

## Referencias

- `references/marco-causa-raiz.md`: checklist de artefactos a descartar, dimensiones típicas por las que segmentar, cómo construir un árbol de hipótesis, los 5 porqués con datos, causa vs. correlación, la paradoja de Simpson con ejemplo y los niveles de confianza.
- `assets/informe-causa-raiz.md`: la plantilla del informe.

## Skills relacionadas

- **Para las consultas:** `analisis-guiado-metabase` (cómo construir y ejecutar las segmentaciones en Metabase).
- **Para descomponer:** `arbol-de-metricas` (qué dimensiones y qué métricas componen la que se movió).
- **Para comunicar el hallazgo:** `informe-ejecutivo` y `storytelling-de-datos` (cómo contarlo a dirección sin perder el rigor).
