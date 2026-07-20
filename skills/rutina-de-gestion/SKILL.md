---
name: rutina-de-gestion
description: Úsala cuando ya hay indicadores y cuadros de mando, pero nadie los usa para decidir, y toca instaurar la rutina que los pone a trabajar: la reunión semanal, los roles y la gobernanza ligera del dato.
---

# Rutina de gestión

Llega un momento incómodo en casi todos los proyectos de datos: los indicadores están definidos, el cuadro de mando está montado y, aun así, las decisiones se siguen tomando igual que antes, por intuición y por quien habla más fuerte en la reunión. El dashboard se abre una vez al trimestre para enseñárselo a dirección y el resto del tiempo cría polvo. Eso es el **"dashboard cementerio"**, y no se resuelve con más gráficos: se resuelve con una **rutina**.

Esta skill instaura esa rutina. Convierte el trabajo anterior —preguntas, indicadores, paneles— en un hábito de gestión que de verdad se usa cada semana. El hilo conductor del curso lo dice sin rodeos: *"un indicador que no provoca una acción es ruido"*. La rutina es justamente el mecanismo que obliga a que cada número rojo se convierta en una decisión, en un responsable y en un plazo. Implementa el **Módulo 6 ("Implantar la cultura del dato")** del curso *"Gestión desde el dato"* (ver `FUNDAMENTOS-CURSO.md` en la raíz).

El producto no es un documento que se archiva: es una **rutina viva** —una reunión semanal corta, una lista de 3-5 indicadores comprometidos por equipo, una matriz de roles, una fuente única de verdad por indicador y una "vista de la reunión" en Metabase— más una plantilla de acta que cierra el ciclo Acción → Resultado semana a semana.

## Cuándo usarla

Úsala cuando:

- Ya existen **indicadores definidos** (de `diseno-de-indicadores`) y **cuadros de mando montados** (de `cuadro-de-mando-metabase`), pero **nadie decide nada con ellos**.
- El cliente dice cosas como "tenemos los datos pero no los miramos", "cada uno trae su cifra y no coinciden", o "el panel está, pero seguimos a ojo".
- Hay reuniones de seguimiento que se van en contemplar gráficos y comentar, sin que salga de ellas ninguna decisión con responsable y plazo.
- Quieres **blindar** todo el trabajo analítico anterior para que no acabe en el cementerio: que se use, que dispare acción y que se sostenga sin ti.

No la uses para **definir qué se mide** (eso es `diseno-de-indicadores`) ni para **construir el panel** (eso es `cuadro-de-mando-metabase`): aquí ambos se presuponen hechos. Tampoco es para **analizar un porqué puntual** (eso es `investigacion-de-causas`); aquí montamos el sistema que hace que esos análisis se pidan cuando un indicador se pone en rojo, no el análisis en sí.

## Proceso

1. **Confirmar las decisiones recurrentes del equipo y su cadencia.** Antes de hablar de indicadores, entiende qué decide de verdad este equipo y cada cuánto: "¿qué decisiones tomáis una y otra vez —semanal, quincenal, mensual— y a ojo de quién?". Una rutina de gestión solo tiene sentido si existe un ritmo de decisión al que engancharse. Apóyate en `comprension-del-negocio` para conocer el contexto y en `metodo-socratico` si el encargo viene vago. Si no hay ninguna decisión recurrente clara, esa es la primera conversación, no el dashboard.

2. **Seleccionar los 3-5 indicadores comprometidos por equipo.** De todo el catálogo de métricas existentes, elige por equipo solo los **3 a 5 que disparan acción**: los que, si se ponen en rojo, alguien tiene que mover ficha esa misma semana. Parte de las fichas de `diseno-de-indicadores`. El criterio es brutal: *"si este número empeora, ¿qué haríais? Si la respuesta es 'nada', fuera"*. Llamarlos **"comprometidos"** no es retórica: el equipo se compromete a mirarlos y a actuar sobre ellos. Menos es más; 3 que se usan valen más que 15 que se contemplan.

3. **Asignar roles por indicador: quién define, quién mide, quién actúa.** Para cada indicador comprometido, separa tres responsabilidades que suelen confundirse: **quién es dueño de la definición** (qué significa exactamente y cómo se calcula), **quién garantiza el dato** (que el número esté actualizado y sea correcto) y **quién toma la acción** cuando salta la alerta. Pueden ser la misma persona o tres distintas, pero deben tener nombre y apellido. Un indicador sin dueño de la acción no provoca acción: se queda en rojo y nadie se da por aludido. Usa la matriz de `references/reunion-semanal-y-roles.md`.

4. **Fijar la fuente única de verdad de cada indicador en Metabase.** El número oficial de cada indicador debe salir de **un único sitio**: una pregunta o un cuadro de mando concreto en Metabase, no del Excel de cada uno. Con `search` localiza las preguntas y modelos que ya calculan cada indicador, y con `read_resource` inspecciónalos para confirmar que la definición coincide con la ficha. Si hay duplicados que dan cifras distintas, **consolida**: elige el oficial, márcalo como fuente de verdad y retira o renombra el resto. Así se acaba el "tu cifra contra mi cifra", que es donde mueren la mitad de las reuniones de datos.

5. **Diseñar la "vista de la reunión".** Monta un cuadro de mando **sobrio** que muestre solo los 3-5 indicadores comprometidos del equipo, cada uno con su **semáforo** (verde/ámbar/rojo respecto a su meta) y su tendencia. Nada más: ni desgloses, ni curiosidades, ni métricas "por si acaso". Es la pantalla que se proyecta en la reunión semanal y que se ve de un vistazo. Apóyate en `cuadro-de-mando-metabase` para construirla; si ya existe el panel general, esta es una vista filtrada y reducida. En Metabase: `create_collection` para la carpeta del equipo, `create_dashboard` para el panel y `update_dashboard` para dejar solo lo comprometido.

6. **Definir el guion de la reunión semanal (10-15 minutos).** Escribe el guion fijo y corto: (a) repaso rápido del semáforo —solo se nombran los verdes, no se comentan—; (b) foco en los **rojos y ámbares**: para cada uno, causa probable y, sobre todo, **decisión**; (c) por cada rojo se asigna **acción, responsable y plazo**. La regla de la reunión: *"el tiempo no se gasta en mirar gráficos, se gasta en decidir qué hacer con los que están en rojo"*. Como dice el curso: cada equipo revisa sus 3 indicadores en 10 minutos y dedica el resto a resolver los rojos. Detalle en `references/reunion-semanal-y-roles.md`.

7. **Establecer el bucle de seguimiento (cerrar el ciclo).** Toda acción decidida se **registra** en el acta y se **revisa la semana siguiente**: ¿se hizo?, ¿el indicador mejoró? Esto cierra el ciclo Pregunta → Indicador → **Acción → Resultado**: sin esta vuelta, la reunión genera buenas intenciones que nadie persigue. La primera parte de cada reunión es revisar las acciones de la anterior. Usa la plantilla `assets/acta-reunion-indicadores.md`, que arrastra el seguimiento de una semana a la siguiente.

8. **Detectar y corregir los errores frecuentes.** Pasa la rutina por tres filtros: **vanity metrics** (métricas que siempre suben y quedan bonitas pero no cambian ninguna decisión — fuera de los comprometidos); **sobremedición** (medir de todo y no actuar sobre casi nada — recorta hasta los 3-5 que importan); y **parálisis por análisis** (reuniones que analizan sin decidir nunca — impón que ningún rojo se cierre sin acción, responsable y plazo). Revisa el catálogo de errores y antídotos en `references/reunion-semanal-y-roles.md`.

## Qué necesita la skill (entradas)

- **Los indicadores ya definidos** (fichas de `diseno-de-indicadores`) y, si existe, el **cuadro de mando** montado (`cuadro-de-mando-metabase`). Aquí seleccionamos y ponemos a trabajar, no definimos ni construimos desde cero.
- **El equipo y su ritmo de decisión**: quién se reúne, cada cuánto, y qué decide. Sin un ritmo al que engancharse, no hay rutina.
- **Las personas con nombre y apellido** para los roles define/mide/actúa de cada indicador. Sin dueños, no hay acción.
- **Acceso al Metabase del cliente por MCP**, con permisos para buscar, leer y crear colecciones y dashboards (consolidar la fuente única de verdad y montar la vista de la reunión).

Si falta lo esencial —por ejemplo, no hay aún indicadores claros o no hay decisiones recurrentes—, dilo y trabaja con supuestos explícitos, o devuelve el caso a la skill anterior que toque (`diseno-de-indicadores`, `comprension-del-negocio`) en lugar de montar una rutina sobre el vacío.

## Preguntas socráticas clave

Cuando falte contexto, antes de montar nada pregunta (elige 3-5):

1. "¿**Quién** mira estos indicadores cada semana y **qué decide** con ellos?"
2. "¿Qué pasa **hoy** cuando un número se pone en rojo? ¿Alguien hace algo, o se comenta y se sigue?"
3. "¿De **dónde sale** el número oficial de cada indicador? ¿Todos miráis el mismo sitio o cada uno trae el suyo?"
4. "De todo lo que medís, ¿cuáles son los **3-5 que, si empeoran, os obligan a actuar** esa misma semana?"
5. "Por cada indicador clave: ¿quién lo **define**, quién **garantiza el dato** y quién **toma la acción** cuando salta?"
6. "Vuestras reuniones de seguimiento, ¿salen con **decisiones, responsables y plazos**, o con la sensación de haberlo comentado?"

## Errores frecuentes (y cómo evitarlos)

- **Vanity metrics.** Métricas que siempre suben y lucen bien pero no informan ninguna decisión (seguidores totales, visitas acumuladas). Antídoto: si no dispara acción al empeorar, no es un indicador comprometido. Fuera de la vista de la reunión.
- **Sobremedición.** Medir de todo "para tenerlo" y acabar sin actuar sobre nada. Antídoto: la regla de los 3-5 comprometidos por equipo; el resto, archivado, no en la pantalla semanal.
- **Parálisis por análisis.** Reuniones que diseccionan el dato pero nunca deciden. Antídoto: ningún rojo se cierra sin **acción + responsable + plazo**; lo que necesita más análisis se delega a `investigacion-de-causas` con dueño y fecha.
- **"Tu cifra contra mi cifra".** Dos fuentes que dan números distintos del mismo indicador. Antídoto: una sola fuente de verdad por indicador en Metabase (paso 4).

## Regla de oro

**Una reunión de indicadores que no termina con acciones, responsables y plazos es una reunión de contemplación.** Si de la rutina no sale ninguna decisión, el dashboard sigue muerto por muy bonito que sea.

## Resultado

- Una **rutina de gestión instaurada y documentada** (formato `assets/acta-reunion-indicadores.md`): los 3-5 indicadores comprometidos con su semáforo, la matriz de roles define/mide/actúa, el guion de la reunión semanal y el bucle de seguimiento.
- La **fuente única de verdad** de cada indicador fijada y consolidada en Metabase, sin definiciones duplicadas.
- La **"vista de la reunión"** construida en Metabase: un cuadro de mando sobrio con los comprometidos y sus semáforos.
- Un **acta reutilizable** que, semana a semana, registra acciones y comprueba resultados, cerrando el ciclo Acción → Resultado. El criterio de éxito: que el equipo celebre la reunión y actúe **sin ti**.

## Referencias

- `references/reunion-semanal-y-roles.md`: cómo dirigir la reunión semanal (agenda de 10-15 min y qué hacer con los rojos), la matriz de roles define/mide/actúa con ejemplos, la gobernanza ligera (definiciones comunes y fuente única de verdad) y el catálogo de errores frecuentes con antídotos.
- `assets/acta-reunion-indicadores.md`: la plantilla de acta a rellenar en cada reunión.

## Skills relacionadas

- **Antes:** `diseno-de-indicadores` (de aquí salen los indicadores que ahora seleccionamos), `cuadro-de-mando-metabase` (de aquí sale el panel sobre el que montamos la vista de la reunión) y `comprension-del-negocio` (para conocer las decisiones recurrentes del equipo).
- **Durante:** `metodo-socratico` (para aclarar el ritmo de decisión si el encargo es vago) e `investigacion-de-causas` (a donde se delega un rojo que pide análisis con dueño y plazo).
- **Cierra el ciclo** Pregunta → Indicador → Acción → Resultado del curso "Gestión desde el dato".
