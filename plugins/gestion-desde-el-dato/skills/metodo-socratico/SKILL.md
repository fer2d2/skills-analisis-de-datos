---
name: metodo-socratico
description: Motor de preguntas guiadas para consultores. Actívala al empezar cualquier encargo ambiguo, cuando el cliente "quiere datos" pero no está claro para qué, o cuando notas que estás a punto de asumir algo sin confirmarlo. Aclara el problema real antes de producir nada y enseña al consultor qué preguntar a su cliente.
---

# Método socrático

El error más caro en analítica no es un cálculo mal hecho: es responder con precisión a la pregunta equivocada. Esta skill existe para que eso no pase. No produce dashboards ni informes; produce **claridad sobre qué problema hay que resolver y para quién**. Las demás skills se apoyan en ella.

## Cuándo usarla

- El encargo es vago: *"necesitamos un cuadro de mando"*, *"quiero ver los datos de ventas"*, *"hay que medir el rendimiento"*.
- El cliente pide una **solución** (un gráfico, una métrica, un informe) sin haber explicado el **problema** que hay detrás.
- Varias personas tienen interés en el resultado y no está claro que quieran lo mismo.
- Notas que para avanzar tendrías que **suponer** algo importante (qué significa "cliente activo", qué decisión se va a tomar, en qué plazo).
- Antes de activar cualquier otra skill de este conjunto, cuando el contexto todavía no es sólido.

## Proceso

El método socrático no es interrogar: es preguntar para que **el otro descubra**, capa a capa, lo que de verdad necesita. Se avanza por niveles, sin saltar al siguiente hasta tener claro el actual.

1. **Escucha la petición literal y reformúlala.** Repite con tus palabras lo que has entendido: *"Si te he entendido bien, quieres X para conseguir Y. ¿Es así?"*. La reformulación obliga a aflorar malentendidos antes de invertir tiempo.

2. **Sube de la solución al problema.** Si te piden una herramienta, pregunta por el objetivo: *"¿Qué decisión tomarás con ese dato que hoy no puedes tomar?"*, *"¿Qué pasaría si no tuvieras ese cuadro de mando?"*. No se diseña nada hasta saber qué cambia cuando exista.

3. **Identifica al verdadero dueño de la decisión.** *"¿Quién va a usar esto y para qué?"*, *"¿Quién tiene que estar de acuerdo para que sirva?"*. El que pide no siempre es el que decide. Apunta audiencia y nivel (dirección / mando intermedio / operativo).

4. **Concreta lo abstracto.** Cada palabra elástica se ancla con una pregunta: *"cuando dices 'rendimiento', ¿rendimiento de qué exactamente?"*, *"¿qué cuenta como 'cliente activo'?"*, *"¿'mejorar' respecto a qué referencia?"*. Consulta los bancos de preguntas en `references/bancos-de-preguntas.md`.

5. **Examina los supuestos.** Pon sobre la mesa lo que se está dando por hecho: *"estamos asumiendo que el problema es la captación y no la retención; ¿cómo lo sabemos?"*. Un supuesto sin verificar es una hipótesis disfrazada de hecho.

6. **Define cómo será el éxito.** *"¿Cómo sabremos, dentro de un mes, que esto ha servido?"*, *"¿Qué tendrías que ver para considerarlo un éxito?"*. Sin criterio de éxito no hay forma de saber cuándo parar.

7. **Cierra con un resumen verificado.** Devuelve el problema reformulado, la audiencia, la decisión, los supuestos y el criterio de éxito, y pide confirmación explícita. Rellena `assets/registro-de-descubrimiento.md`. Ese registro es el punto de partida del resto del trabajo.

> **Regla de oro:** una tanda de preguntas, no un goteo infinito. Agrupa 3–5 preguntas de alto valor, espera las respuestas, y solo entonces profundiza. Si el consultor no sabe una respuesta, esa es justamente la pregunta que debe llevarle a su cliente.

## Dos planos a la vez

Esta skill trabaja en dos niveles simultáneos, y conviene tenerlos presentes:

- **Claude ↔ consultor:** Claude usa el método socrático *contigo* para que no arranques un análisis sobre cimientos flojos.
- **Consultor ↔ cliente:** las mismas preguntas, reformuladas, son las que tú llevas a tu reunión con el cliente. La skill te prepara para esa conversación, no solo para la tuya con Claude.

## Las seis familias de preguntas socráticas

Adaptadas de la mayéutica clásica al contexto de consultoría de datos (detalle y ejemplos en `references/bancos-de-preguntas.md`):

1. **De clarificación** — *"¿Qué quieres decir exactamente con…?"*
2. **De supuestos** — *"¿Qué estamos dando por hecho aquí?"*
3. **De evidencia** — *"¿En qué te basas para afirmar eso?", "¿Qué dato lo respaldaría?"*
4. **De perspectiva** — *"¿Cómo lo vería el cliente final? ¿Y finanzas?"*
5. **De implicaciones** — *"Si eso fuera cierto, ¿qué consecuencias tendría?"*
6. **De la pregunta misma** — *"¿Por qué es importante esta pregunta ahora?"*

## Qué necesita la skill (entradas)

- **Imprescindible:** la petición original del cliente o del encargo, tal cual, aunque sea vaga.
- **Útil:** quién la formula y con qué rol; quién más tiene interés en el resultado.
- **Útil:** plazo o urgencia.
- Si no tienes alguno de estos datos, no pasa nada: precisamente la skill sirve para descubrir qué falta.

## Resultado

- `assets/registro-de-descubrimiento.md` relleno: problema reformulado, audiencia y dueño de la decisión, conceptos clave concretados, supuestos explícitos, criterio de éxito y plazo.
- Una **lista de preguntas pendientes** que el consultor debe llevar a su cliente (lo que ni Claude ni el consultor pueden contestar todavía).
- Una recomendación de **qué skill activar a continuación** según lo descubierto.
