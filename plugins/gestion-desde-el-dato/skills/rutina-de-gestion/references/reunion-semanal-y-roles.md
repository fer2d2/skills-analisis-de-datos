# Reunión semanal de indicadores, roles y gobernanza ligera

Guía de apoyo para la skill `rutina-de-gestion`. Implementa el Módulo 6 ("Implantar la cultura del dato") del curso *"Gestión desde el dato"*. Aquí está el "cómo" práctico: cómo dirigir la reunión, cómo repartir los roles y cómo sostener el dato sin montar una burocracia.

> Idea de fondo: *un indicador que no provoca una acción es ruido.* La reunión semanal es la máquina que convierte indicadores rojos en decisiones.

---

## 1. La reunión semanal basada en indicadores

### Para qué sirve (y para qué NO)

**Sirve para** decidir qué hacer con lo que va mal. **No sirve para** informar, contemplar gráficos, dar un repaso exhaustivo ni discutir definiciones. Si la reunión se va en "mira cómo ha subido esto", ha fracasado.

### Principios de diseño de la reunión

- **Corta:** 10-15 minutos por equipo. Si dura más, sobra gente, sobran indicadores o sobra debate.
- **Set fijo:** siempre los mismos 3-5 indicadores comprometidos. No se improvisan métricas nuevas en la reunión.
- **Foco en el rojo:** los verdes se nombran y se pasa de largo; el tiempo se invierte en los rojos y ámbares.
- **Salida obligatoria:** cada rojo sale con **acción + responsable + plazo**. Sin eso, no se cierra el punto.
- **Misma hora, mismo sitio, misma gente:** el hábito se sostiene en la regularidad, no en la voluntad.

> Ejemplo del curso: *"Cada equipo tiene 3 indicadores comprometidos, se revisan en 10 minutos y se dedica el tiempo restante a resolver los que están en rojo."*

### Agenda tipo (10-15 minutos)

| Min | Bloque | Qué se hace |
|-----|--------|-------------|
| 0-3 | **Seguimiento de la semana pasada** | Repasar las acciones decididas la última vez: ¿se hicieron?, ¿el indicador mejoró? Cerrar las que funcionaron, reabrir las que no. |
| 3-5 | **Foto del semáforo** | Mirar la vista de la reunión. Nombrar los verdes de pasada (sin comentar). Identificar rojos y ámbares. |
| 5-13 | **Decidir sobre los rojos** | Por cada rojo: causa probable en una frase → decisión → responsable → plazo. Si necesita análisis serio, se delega (a `investigacion-de-causas`) con dueño y fecha, no se debate en la sala. |
| 13-15 | **Cierre** | Releer en voz alta la lista de acciones con su responsable y plazo. Confirmar la próxima reunión. |

### Qué hacer con un indicador en rojo

1. **No improvisar el análisis en la sala.** Una frase de causa probable basta para decidir el siguiente paso.
2. **Decidir el tipo de respuesta:**
   - *Acción directa* — sabemos qué hacer: se asigna y punto.
   - *Investigar* — no sabemos el porqué: se delega un análisis con dueño y plazo (`investigacion-de-causas`).
   - *Vigilar* — puede ser ruido de una semana: se marca para revisar la próxima, sin acción todavía (con criterio, no como excusa para no decidir).
3. **Registrar** la decisión en el acta. Lo que no se escribe, no ocurrió.

### Regla anti-parálisis

Ningún rojo abandona la reunión sin una de estas tres etiquetas con nombre y fecha: **actuar**, **investigar** o **vigilar**. "Lo hablamos" no es una de ellas.

---

## 2. Matriz de roles: define / mide / actúa

El error clásico es asumir que "el dueño del indicador" es una sola persona que hace todo. En la práctica conviene separar tres responsabilidades, porque cuando se confunden, nadie responde:

| Rol | Pregunta que responde | Responsabilidad |
|-----|----------------------|-----------------|
| **Define** | *¿Qué significa exactamente este indicador?* | Es dueño de la **definición**: el cálculo, los umbrales, qué entra y qué no. Si alguien duda de qué mide, pregunta a esta persona. |
| **Mide** | *¿El número está bien y al día?* | **Garantiza el dato**: que la fuente única de verdad esté actualizada y sea correcta. Si el número parece raro, lo revisa esta persona. |
| **Actúa** | *¿Qué hacemos cuando se pone en rojo?* | **Toma la acción** cuando salta la alerta. Es quien rinde cuentas del indicador en la reunión. |

Pueden coincidir en una persona (en equipos pequeños es habitual) o repartirse, pero **los tres roles deben tener nombre**. Un indicador sin "Actúa" se queda en rojo y nadie se da por aludido.

### Ejemplo

Indicador: **"Tickets de soporte sin responder en más de 24 h"**.

- **Define:** Responsable de Soporte — decide que cuenta a partir de la primera respuesta, no del cierre, y fija el umbral en rojo > 5 tickets.
- **Mide:** Analista de datos — mantiene la pregunta de Metabase que es la fuente oficial y verifica que el dato entra a diario.
- **Actúa:** Coordinador del turno — cuando salta el rojo, redistribuye la cola o pide refuerzo, y lo reporta el lunes.

### Cómo rellenar la matriz

Una fila por indicador comprometido. Si una celda queda vacía, no es un detalle administrativo: es un agujero por el que se escapa la acción. No cierres la rutina con celdas vacías.

---

## 3. Gobernanza ligera del dato

"Ligera" es la palabra clave: lo justo para que todos hablen del mismo número, sin montar un comité ni un manual de 40 páginas. Dos piezas, nada más.

### a) Definiciones comunes

Que **todos entiendan lo mismo** por cada indicador. "Cliente activo" no puede significar una cosa para Ventas y otra para Finanzas. Para cada indicador comprometido, una frase compartida y aceptada:

> *"Cliente activo = cliente con al menos una compra en los últimos 90 días."*

Esa frase vive en la ficha del indicador (de `diseno-de-indicadores`) y la custodia el rol **Define**. Cuando surge una discusión de "depende de cómo lo cuentes", se zanja con la definición, no con quien grite más.

### b) Fuente única de verdad

Un **único sitio** —una pregunta o un cuadro de mando concreto en Metabase— que da el **número oficial** de cada indicador. Esto mata el "tu cifra contra mi cifra", que es donde se evaporan las reuniones de datos.

Cómo fijarla, en la práctica:

1. Con `search`, localiza todas las preguntas y modelos que calculan ese indicador.
2. Con `read_resource`, inspecciona cada candidata y compara su lógica con la definición común.
3. **Elige una como oficial.** Renómbrala con claridad (p. ej. *"[OFICIAL] Clientes activos — fuente de verdad"*) y enlázala desde la ficha del indicador.
4. **Retira o renombra los duplicados** para que nadie los confunda con el oficial.
5. La vista de la reunión bebe **solo** de las fuentes oficiales.

> Síntoma de que falta gobernanza: dos personas traen a la reunión dos cifras distintas del mismo indicador y la discusión pasa a ser sobre los datos, no sobre la decisión. Con fuente única, eso no ocurre.

---

## 4. Errores frecuentes y cómo evitarlos

| Error | Cómo se reconoce | Antídoto |
|-------|------------------|----------|
| **Vanity metrics** | Métricas que casi siempre suben y quedan bien en una foto, pero no cambian ninguna decisión (seguidores totales, visitas acumuladas, usuarios registrados de toda la vida). | Pregunta de filtro: *"si esto empeora, ¿qué hacemos?"*. Si la respuesta es "nada", fuera de los comprometidos. Mide tasas y deltas, no acumulados que solo crecen. |
| **Sobremedición** | Decenas de métricas en seguimiento "para tenerlas". La reunión no llega a todo y no se actúa sobre casi nada. | Regla de los **3-5 comprometidos** por equipo. El resto se archiva (sigue existiendo, pero no en la pantalla semanal). Menos es más. |
| **Parálisis por análisis** | Se analiza el porqué en profundidad reunión tras reunión, pero nunca se decide ni se actúa. | Ningún rojo se cierra sin **acción + responsable + plazo**. Lo que pide análisis serio se delega con dueño y fecha (`investigacion-de-causas`), no se debate sin fin en la sala. |
| **"Tu cifra contra mi cifra"** | Dos fuentes dan números distintos del mismo indicador; la reunión se va en cuadrar cifras. | Fuente única de verdad por indicador (sección 3.b) y definición común (3.a). |
| **Reunión de contemplación** | Se repasan todos los gráficos, se comentan, y se sale sin ninguna decisión. | Foco solo en rojos y ámbares; verdes de pasada. Salida obligatoria con acciones. La regla de oro: si no salen decisiones, no era una reunión de gestión. |
| **Rutina sin dueño** | La reunión depende de que el consultor la convoque; en cuanto se va, se deja de hacer. | Asignar un dueño interno de la rutina (normalmente el responsable del equipo), hora fija y acta que se hereda semana a semana. El éxito es que funcione sin ti. |

---

## Checklist para dar la rutina por instaurada

- [ ] Cada equipo tiene **3-5 indicadores comprometidos** (no más).
- [ ] Cada indicador tiene **Define / Mide / Actúa** con nombre.
- [ ] Cada indicador tiene **definición común** y **fuente única de verdad** en Metabase.
- [ ] Existe una **vista de la reunión** sobria con semáforos.
- [ ] La reunión tiene **hora fija, dueño interno y guion** de 10-15 min.
- [ ] Hay un **acta** que registra acciones y arrastra el seguimiento a la semana siguiente.
- [ ] El equipo es capaz de celebrarla y actuar **sin el consultor**.
