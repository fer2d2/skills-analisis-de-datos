# Informe de causa raíz: [nombre del indicador que se movió]

> Plantilla de salida de la skill `investigacion-de-causas`. Rellena los campos `[OBLIGATORIO]` siempre; los `[OPCIONAL]` solo si aportan. Borra estas instrucciones y los corchetes al entregar. Todo en lenguaje de negocio, sin SQL ni jerga técnica.

- **Fecha del análisis:** [OBLIGATORIO]
- **Quién lo firma:** [OBLIGATORIO]
- **Para quién / qué decisión alimenta:** [OPCIONAL]

---

## 1. El cambio, con precisión `[OBLIGATORIO]`

- **Métrica:** [nombre y definición en una línea: qué incluye y qué excluye]
- **Movimiento:** de [valor inicial] a [valor final], es decir [±X puntos] / [±X% relativo]
- **Periodo:** [periodo observado, p. ej. "mayo 2026"]
- **Referencia de comparación:** [contra qué se compara: mes anterior / interanual / media de N periodos] — *y por qué se eligió esa*

> Ejemplo: "El churn mensual de clientes de pago pasó del 4,1% (abril) al 4,6% (mayo), +0,5 puntos / +12% relativo. Comparado con el mes anterior; el interanual confirma que mayo del año pasado fue del 4,0%."

## 2. ¿El cambio es real? (paso cero) `[OBLIGATORIO]`

Artefactos comprobados y descartados (marca el resultado de cada uno):

| Posible artefacto | ¿Descartado? | Comentario |
|---|---|---|
| Cambio de definición / fórmula | Sí / No | |
| Periodo incompleto (datos a medias) | Sí / No | |
| Estacionalidad | Sí / No | |
| Efecto base (referencia anómala) | Sí / No | |
| Cambio en el tracking / recogida | Sí / No | |
| Cambio de composición (mix) / outliers | Sí / No | |

**Veredicto:** [el cambio es real y procede investigarlo / el cambio es un artefacto y aquí termina el análisis — explica cuál].

## 3. Dónde se concentra `[OBLIGATORIO]`

Descomposición de la métrica por la(s) dimensión(es) relevante(s). Incluye una fila por valor y cuánto aporta cada uno al cambio total.

| Segmento ([dimensión]) | Valor antes | Valor después | Cambio | Aporte al cambio total |
|---|---|---|---|---|
| [grupo A] | | | | |
| [grupo B] | | | | |
| [resto] | | | | |
| **Total** | | | | **100%** |

**Foco identificado:** [dónde se concentra el movimiento en una frase: "casi todo viene del plan Básico en España"].

*Dimensiones probadas:* [OPCIONAL] [lista de las que se segmentó, incluso las que salieron planas].

## 4. Árbol de hipótesis `[OBLIGATORIO]`

| Hipótesis | Qué la confirmaría | Qué la descartaría | Evidencia encontrada | Veredicto |
|---|---|---|---|---|
| [hipótesis 1] | | | | Confirmada / Descartada / Sin datos |
| [hipótesis 2] | | | | |
| [hipótesis 3] | | | | |

## 5. Causa más probable `[OBLIGATORIO]`

[Explicación de la causa raíz en lenguaje claro. Si aplica, incluye la cadena de "5 porqués" hasta la causa de proceso/organizativa.]

- **Evidencia que la sostiene:** [los datos y consultas concretas, no una intuición]
- **Mecanismo (cómo causa el efecto):** [la historia de cómo A provoca B]
- **Descartadas causa vs. correlación y efecto Simpson:** [Sí — cómo se comprobó]

## 6. Nivel de confianza `[OBLIGATORIO]`

**[Alta / Media / Baja]** — [por qué ese nivel: qué está sólido y qué cabo queda suelto].

## 7. Acción recomendada `[OBLIGATORIO]`

- **Qué hacer:** [acción concreta derivada de la causa, no del síntoma]
- **Quién:** [OPCIONAL] [responsable]
- **Cómo sabremos si funciona:** [OPCIONAL] [métrica y umbral a vigilar]

## 8. Supuestos `[OBLIGATORIO]`

- [Todo lo asumido y no probado con datos, marcado como tal.]

## 9. Preguntas pendientes `[OPCIONAL]`

- [Qué falta por confirmar y qué dato adicional subiría la confianza antes de decisiones caras.]
