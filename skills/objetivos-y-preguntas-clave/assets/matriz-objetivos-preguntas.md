# Matriz de objetivos y preguntas clave

> Plantilla de salida de la skill `objetivos-y-preguntas-clave`.
> Rellena los campos `[OBLIGATORIO]`. Los `[OPCIONAL]` se completan si hay información; si no, déjalos como supuesto.
> El objetivo de este documento es alinear al cliente ANTES de diseñar indicadores. No es el dashboard; es el mapa.

---

## Datos del encargo

- **Cliente / proyecto:** `[OBLIGATORIO]`
- **Fecha:** `[OBLIGATORIO]`
- **Quién decide con esto y cada cuánto:** `[OBLIGATORIO]` (ej. "Dirección, revisión mensual")
- **Sector / modelo de negocio:** `[OPCIONAL]`
- **Acceso a Metabase comprobado:** `[OPCIONAL]` Sí / No / Parcial

---

## Objetivos reformulados (OKR ligero)

Para cada objetivo, primero la cita literal del cliente, luego la reformulación medible.

### Objetivo 1 `[OBLIGATORIO]`
- **Tal como lo dijo el cliente:** "`...`"
- **Objetivo reformulado:** `...`
- **Resultados clave (con horizonte y referencia):**
  - RC1: `pasar de [X] a [Y] antes de [fecha]`
  - RC2: `[OPCIONAL]`
  - RC3: `[OPCIONAL]`

### Objetivo 2 `[OPCIONAL]`
- **Tal como lo dijo el cliente:** "`...`"
- **Objetivo reformulado:** `...`
- **Resultados clave:**
  - RC1: `...`

*(Repite por cada objetivo. Rara vez más de 3-4.)*

---

## Matriz principal

Una fila por pregunta de decisión. Una pregunta debe poder terminar la frase "...para decidir si...".

| # | Objetivo | Resultado clave | Pregunta de decisión `[OBLIGATORIO]` | Métrica candidata — adelantada (leading) | Métrica candidata — de resultado (lagging) | ¿Dato disponible? | Prioridad |
|---|---|---|---|---|---|---|---|
| 1 | O1 | RC1 | "¿...para decidir si...?" | `...` | `...` | Disponible / Parcial / Hueco | Alta / Media / Baja |
| 2 | O1 | RC1 | | | | | |
| 3 | O2 | RC1 | | | | | |
| 4 | | | | | | | |

**Leyenda "¿Dato disponible?"** (comprobado con `search` / `read_resource` en Metabase):
- **Disponible** — el dato existe y es fiable.
- **Parcial** — existe pero hay que transformarlo, cruzarlo o limpiarlo.
- **Hueco** — no hay dato; habría que instrumentar o pedir un volcado.

**Leyenda "Prioridad"** (impacto en la decisión × viabilidad del dato):
- **Alta** — alto impacto + dato disponible o parcial. Empezar por aquí.
- **Media** — alto impacto pero dato en hueco (lista de deseos de datos), o impacto medio con dato listo.
- **Baja** — bajo impacto. Fuera, aunque el dato esté a mano.

---

## Matriz de priorización (visual)

Coloca el número de cada pregunta en su cuadrante.

```
              VIABILIDAD DEL DATO
              Baja            Alta
            +---------------+---------------+
   Alto     | Lista de      | EMPEZAR       |
  IMPACTO   | deseos de     | POR AQUÍ      |
   en la    | datos         |               |
  decisión  +---------------+---------------+
   Bajo     | Descartar     | Quizá, si     |
            |               | sobra tiempo  |
            +---------------+---------------+
```

---

## Supuestos explícitos `[OBLIGATORIO]`

Todo lo que hemos asumido sin confirmar. Si un supuesto cae, la matriz cambia.

- `[supuesto: punto de partida del RC1 ~ ... , pendiente de confirmar]`
- `...`

---

## Preguntas pendientes de validar con el cliente `[OBLIGATORIO]`

Lo que necesitamos resolver antes de avanzar.

- ¿Son estas las decisiones que de verdad necesitas tomar?
- ¿Falta algún objetivo crítico?
- `...`

---

## Siguiente paso

Una vez validada esta matriz y acordadas las **3-5 preguntas prioritarias**, pasar a `diseno-de-indicadores` para convertir cada métrica candidata en un indicador con definición, fórmula, umbral y origen del dato.
