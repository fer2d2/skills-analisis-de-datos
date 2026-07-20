# Especificación del cuadro de mando

> Plantilla para diseñar el panel **antes** de construirlo en Metabase, y para guiar la construcción.
> Rellena cada campo. Lo marcado `[OBLIGATORIO]` no puede quedar vacío: si no lo sabes, es una pregunta para el cliente, no un hueco que rellenar a ojo. Lo `[OPCIONAL]` mejora el panel pero no lo bloquea.
> Todo lo que asumas va en "Supuestos", marcado como tal.

---

## 1. Propósito en una frase `[OBLIGATORIO]`

> *"Este cuadro de mando responde **[pregunta]** para **[audiencia]** que necesita **[decisión]**."*

Ejemplo: *"Responde 'cómo va la captación este mes' para el responsable de marketing, que necesita decidir en qué canales reforzar la inversión."*

**Tu frase:** _____________________________________________

> Si no cabe en una frase, el alcance es demasiado ancho. Estréchalo o parte el panel en dos.

---

## 2. Audiencia `[OBLIGATORIO]`

| Campo | Valor |
|---|---|
| ¿Quién lo va a mirar? (rol concreto) | |
| Nivel (dirección / mando intermedio / operativo) | |
| Pregunta principal que se hace al abrirlo | |
| Frecuencia de uso (mensual / semanal / diaria / tiempo real) | |
| Comodidad con los datos (baja / media / alta) | |
| Decisión que toma con el panel | |

> Una sola audiencia por cuadro. Si hay dos perfiles distintos, son dos cuadros.

---

## 3. Jerarquía de métricas `[OBLIGATORIO]`

**Número(s) estrella** (1, máximo 2 — lo primero que la audiencia quiere saber):
- ____________________________________________

**Métricas de apoyo** (3–5 — contextualizan o explican la estrella):
- ____________________________________________
- ____________________________________________
- ____________________________________________

**Desgloses de detalle** (cortes por segmento / producto / región / canal):
- ____________________________________________
- ____________________________________________

> Tope total: **menos de 10–12 métricas**. Si sobran, fuera o a otro panel.
> Reutiliza las fichas de `diseno-de-indicadores` (ya traen definición, fuente y meta).

---

## 4. Boceto del layout (en texto) `[OBLIGATORIO]`

> Patrón: **estrella → tendencias → desgloses → detalle**. Lo más importante, arriba a la izquierda. Tamaño proporcional a la importancia.

```
[ ESTRELLA grande ]              [ comparativa / semáforo ]
[ Tendencia de la estrella (línea) ]
[ Apoyo 1 ] [ Apoyo 2 ] [ Apoyo 3 ]
[ Desglose A (barras) ]          [ Desglose B (barras) ]
[ Tabla de detalle (si aplica) ]
```

(Edita el boceto a tu caso.)

---

## 5. Lista de tarjetas `[OBLIGATORIO]`

> Una fila por tarjeta del dashboard. La "Fuente en Metabase" indica si se reutiliza una pregunta existente (con su id/nombre) o si se crea nueva.

| # | Métrica / título de la tarjeta (en lenguaje de negocio) | Pregunta que responde | Visual | Fuente en Metabase (reutilizar / nueva) | Comparativa |
|---|---|---|---|---|---|
| 1 | | | Número grande | | vs. mes anterior |
| 2 | | | Línea | | |
| 3 | | | Barras | | |
| 4 | | | | | |
| 5 | | | | | |

> Recordatorio de visual: evolución → línea; comparación → barras; una cifra → número grande; parte/todo (con cuidado) → barras apiladas; detalle → tabla.
> Los nombres de las tarjetas hablan de negocio, no de tablas ni SQL.

---

## 6. Filtros `[OBLIGATORIO]`

| Filtro | ¿Quién lo usa y para qué decisión? | ¿Se justifica? |
|---|---|---|
| Fecha (rango / periodo) | | Sí (casi siempre) |
| Segmento (región / producto / canal) `[OPCIONAL]` | | |
| Otro `[OPCIONAL]` | | |

**Drill-down** `[OPCIONAL]`: ¿se puede hacer clic en una barra para bajar al detalle? Desde → hacia: __________________

> Cada filtro debe ganarse el sitio. Si nadie lo va a tocar, fuera. El panel debe responder la pregunta principal **sin tocar nada**.

---

## 7. Colección y dashboard en Metabase `[OBLIGATORIO]`

| Campo | Valor |
|---|---|
| Nombre de la colección | |
| Nombre del dashboard | |
| Carpeta/ubicación (no la raíz) | |

---

## 8. Criterio de éxito `[OBLIGATORIO]`

> ¿Cómo sabremos, dentro de un mes, que este cuadro de mando sirve?

- La audiencia responde su pregunta principal en menos de 10 segundos, sin explicación: ☐
- La audiencia lo consulta sola, sin que se lo recuerden: ☐
- Bajan las peticiones ad-hoc del tipo "pásame el dato de...": ☐
- Otro: ____________________________________________

---

## 9. Supuestos `[OBLIGATORIO si hay alguno]`

> Todo lo asumido por falta de información o porque el dato ideal no existía (degradación elegante). A confirmar con el cliente.

- _____________________________________________
- _____________________________________________

---

## 10. Pendiente de confirmar con el cliente `[OPCIONAL]`

- _____________________________________________
- _____________________________________________
