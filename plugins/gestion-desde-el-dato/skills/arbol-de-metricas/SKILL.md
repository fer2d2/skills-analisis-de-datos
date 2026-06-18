---
name: arbol-de-metricas
description: Úsala cuando tienes un número importante (el North Star o un KPI) y necesitas entender qué lo mueve y dónde se puede actuar. Construye un árbol de métricas que conecta ese indicador con las palancas operativas que el cliente sí puede tocar.
---

> "Un número solo, sin nada que explique de qué depende, no sirve para decidir." Cuando el cliente mira sus ingresos, su MRR o su margen y pregunta "¿por qué está bajando y qué hago?", no necesita otro gráfico: necesita ver cómo ese número se descompone en piezas, y cuáles de esas piezas él puede mover. Eso es un árbol de métricas (o *driver tree*): coger la métrica de arriba e ir partiéndola en sus factores hasta llegar a palancas concretas sobre las que alguien, mañana, puede actuar. Esta skill te enseña a construirlo con criterio, a ponerle números reales de Metabase y a usarlo para decidir dónde merece la pena empujar.

Esta skill viene **después** de `diseno-de-indicadores`: primero defines bien qué es cada métrica y cómo se calcula, y solo entonces la descompones. Se apoya en `metodo-socratico` para preguntar antes de dibujar.

## Cuándo usarla

- Cuando el cliente tiene un KPI principal (ingresos, MRR, margen, churn, número de pedidos) y pregunta "¿de qué depende esto?" o "¿dónde tengo que actuar para moverlo?".
- Cuando un número ha subido o bajado y nadie sabe explicar por qué porque no está descompuesto en sus partes.
- Cuando hay muchas ideas de mejora encima de la mesa ("bajemos precios", "captemos más leads", "reduzcamos bajas") y hace falta un marco para priorizar cuál mueve más la aguja.
- Antes de montar un cuadro de mando: el árbol te dice qué métricas merecen estar en el dashboard y cómo se relacionan entre sí.
- Como paso previo a investigar una causa: el árbol acota dónde mirar antes de lanzarte a `investigacion-de-causas`.

Si lo que necesitas es entender **por qué** se movió una palanca concreta (no descomponer el número), eso es `investigacion-de-causas`, no esta skill. El árbol te dice *dónde* mirar; la investigación te dice *por qué*.

## Proceso

1. **Fija la métrica raíz.** Empieza por arriba: ¿cuál es el número que quieres explicar? Normalmente es el North Star del cliente o el KPI que le quita el sueño. Anótalo con su definición exacta tal como quedó en `diseno-de-indicadores` (qué incluye, qué excluye, en qué periodo se mide). Una raíz mal definida contamina todo el árbol: si "ingresos" significa cosas distintas para el cliente y para ti, la descomposición no cuadrará nunca. Una sola raíz por árbol; si el cliente quiere explicar dos números distintos, son dos árboles.

2. **Elige el tipo de descomposición y baja un nivel.** Hay dos formas básicas de partir una métrica. **Multiplicativa**: el número es producto de factores, p. ej. "Ingresos = nº de clientes × frecuencia de compra × ticket medio". Sirve cuando cada factor es una palanca conceptualmente distinta. **Aditiva**: el número es suma de partes, p. ej. "Ingresos = línea online + línea tienda + mayorista", o "altas netas = altas brutas − bajas". Sirve para separar segmentos, canales o entradas/salidas. Elige la que mejor refleje cómo el cliente *gestiona* el negocio, no la más matemáticamente elegante. Descompón un solo nivel y comprueba que las piezas son MECE: sin solapes y cubriendo el todo (ver `references/como-construir-arbol.md`).

3. **Repite hasta llegar a palancas accionables en las hojas.** Por cada rama, vuelve a preguntar: "¿de qué depende *esto*?". Sigue descomponiendo nivel a nivel. La regla de parada es clara: **una hoja está terminada cuando es algo sobre lo que alguien puede actuar**. "Frecuencia de compra" todavía no es accionable; sigue bajando hasta "nº de campañas de email al mes" o "% de clientes en el programa de fidelización", que sí lo son. Si una hoja no se puede mover con una decisión o una acción, no es una hoja: es un nodo intermedio que pide más descomposición. No bajes infinitamente tampoco: para cuando llegas a algo que el cliente reconoce como una palanca real de su día a día.

4. **Valida la aritmética del árbol.** Antes de poner ningún dato, comprueba sobre el papel que los hijos reconstruyen al padre. En una rama multiplicativa, multiplicar los hijos debe dar el padre; en una aditiva, sumarlos. Si no cuadra, falta una pieza (un factor olvidado, un segmento que no contaste, las devoluciones que no restaste) o hay un solape (dos hijos cuentan lo mismo). Esta validación es la que distingue un árbol serio de un diagrama bonito: si la aritmética no cierra, el árbol miente.

5. **Pon valores reales donde el dato exista en Metabase.** Un árbol con números cobra otra fuerza. Para cada nodo donde el dato esté disponible, usa `execute_query` para calcular su valor real del último periodo y escríbelo junto al nombre del nodo. Empieza por la raíz y baja; cuando tengas los valores, vuelve a comprobar la aritmética con datos reales (los hijos deben reconstruir al padre dentro de un margen razonable). Donde no haya dato fiable, no inventes: marca el nodo como "[sin dato]" y anótalo como pregunta pendiente. Un árbol medio numerado y medio en blanco es honesto y útil; uno con cifras inventadas es peligroso.

6. **Marca qué palancas son accionables, por quién, y estima su sensibilidad.** No todas las hojas pesan igual ni son del mismo dueño. Por cada palanca anota tres cosas: si es **accionable** (¿hay una decisión o acción real que la mueva?), **quién** la mueve (marketing, ventas, operaciones, producto, dirección) y su **sensibilidad**: si mejoro esta palanca un X%, ¿cuánto sube la raíz? La sensibilidad sale de la propia estructura del árbol (en una rama multiplicativa, +10% en un factor es +10% en el producto, si lo demás no cambia). No necesitas precisión de tres decimales: necesitas saber si una palanca es de gran efecto o de efecto marginal. Distingue además el efecto matemático del esfuerzo real de moverla: subir el ticket medio un 10% puede ser carísimo, captar un 10% más de leads puede ser barato.

7. **Sintetiza dónde conviene actuar y valídalo con el cliente.** Cierra con una recomendación, no con un diagrama mudo: "De todas las palancas, las dos que más mueven el número y que vosotros controláis son X e Y; Z mueve mucho pero no depende de vosotros; W es marginal, no perdáis tiempo ahí". Vuelca todo en la plantilla `assets/arbol-de-metricas.md` y devuélveselo al cliente con la pregunta clave: "¿Reconoces estas palancas como tuyas? ¿Hay alguna que falte o que no controles?". El árbol solo está terminado cuando el cliente ve en él las teclas que de verdad puede tocar.

## En Metabase

La única herramienta que de verdad necesitas aquí es `execute_query`, para poner un valor real a cada nodo del árbol cuando el dato exista: calculas el número de la raíz y de cada factor del último periodo y los anotas en el diagrama. Si todavía no sabes qué tablas alimentan cada nodo, apóyate primero en `search` y `read_resource` para localizar el dato (igual que en `comprension-del-negocio`). No hace falta crear preguntas ni dashboards en esta fase: el árbol es un artefacto de pensamiento; los gráficos vienen después, en `cuadro-de-mando-metabase`, cuando ya sabes qué nodos merecen seguimiento continuo. En lenguaje llano: aquí estás desmontando el motor para ver de qué piezas está hecho el número, no construyendo todavía el salpicadero.

## Preguntas socráticas clave

Elige tres a cinco según el caso; no las dispares todas seguidas.

- "Si tuvieras que explicarle a alguien de qué depende este número, ¿en qué dos o tres factores lo partirías?"
- "Cuando este número se mueve, ¿qué soléis mirar primero para entender qué ha pasado?"
- "De las piezas que componen este número, ¿cuáles podéis mover vosotros y cuáles dependen del mercado o de terceros?"
- "Si pudieras mejorar una sola de estas palancas un 10%, ¿cuál crees que daría más resultado? ¿Y cuál sería más fácil de mover?"
- "¿Quién es el dueño de cada una de estas palancas dentro de la empresa?"
- "Esta cuenta que he hecho, ¿cuadra con cómo lo entendéis vosotros? ¿Falta algo en la fórmula?"

## Qué necesita la skill (entradas)

- La métrica raíz ya definida, idealmente salida de `diseno-de-indicadores`: nombre, fórmula y periodo. Si no está definida, párate y defínela antes; un árbol sobre una raíz ambigua no sirve.
- El sector y el modelo de negocio del cliente (retail/ecommerce, SaaS, servicios...), para elegir la descomposición correcta. Lo tienes en el mapa de `comprension-del-negocio` si ya se hizo.
- Acceso de lectura a Metabase con `execute_query` para numerar los nodos. Si no lo tienes, el árbol se entrega igual con la estructura y las palancas, dejando los valores como pendientes.
- Idealmente, una conversación con quien conoce las palancas operativas, para saber qué se puede mover de verdad y quién lo mueve.

Si falta el acceso a datos o la conversación con negocio, no te bloquees: entrega el árbol estructural con las palancas marcadas y los valores y dueños señalados como preguntas pendientes. Un árbol sin números pero bien descompuesto ya orienta la decisión.

## Resultado

Un **árbol de métricas** (artefacto reutilizable, siguiendo `assets/arbol-de-metricas.md`) que contiene:

- La métrica raíz con su definición y, si hay dato, su valor real.
- El árbol dibujado en texto, con cada nivel descompuesto hasta llegar a palancas accionables en las hojas, y valores reales de Metabase donde existan.
- Una tabla de palancas: cada palanca con su nivel, si es accionable, quién la mueve y su sensibilidad estimada.
- La recomendación de dónde conviene actuar (qué palancas mueven más y el cliente controla).
- Los supuestos explícitos y las preguntas pendientes (nodos sin dato, dueños por confirmar, sensibilidades por afinar).

Este árbol alimenta a las demás skills: dice qué métricas merecen un sitio en `cuadro-de-mando-metabase` y acota dónde mirar antes de lanzar una `investigacion-de-causas`.
