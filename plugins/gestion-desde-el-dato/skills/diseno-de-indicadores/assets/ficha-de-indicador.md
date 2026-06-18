# Ficha de indicador

> Plantilla del entregable estrella de `diseno-de-indicadores`. Rellena un archivo por cada indicador. Los campos `[OBLIGATORIO]` deben estar completos antes de validar con el cliente; los `[OPCIONAL]` se rellenan si aplican. Escribe todo en lenguaje de negocio, sin SQL ni jerga técnica.

---

## Identificación

- **Nombre del indicador:** `[OBLIGATORIO]` — claro y único. Ej.: "Tasa de abandono mensual de clientes".
- **Alias / siglas:** `[OPCIONAL]` — cómo lo llama el equipo. Ej.: "Churn mensual".
- **Tipo:** `[OBLIGATORIO]` — adelantado (leading) / de resultado (lagging).
- **¿Es la North Star?** `[OPCIONAL]` — sí / no.

## Para qué sirve

- **Pregunta de decisión que responde:** `[OBLIGATORIO]` — la decisión concreta que cambia según su valor. Ej.: "¿Tenemos que reforzar la retención antes de seguir captando?".
- **Definición en lenguaje de negocio:** `[OBLIGATORIO]` — una o dos frases que cualquiera entienda. Ej.: "De cada 100 clientes que teníamos a principio de mes, cuántos se han ido al acabar el mes".

## Verificación SMART y acción

- **Checklist SMART:** `[OBLIGATORIO]` — marca cada casilla; si alguna no se puede marcar, reformula o descarta el indicador.
  - [ ] **Específico** — mide una sola cosa, sin ambigüedad.
  - [ ] **Medible** — hay un dato que lo calcula.
  - [ ] **Alcanzable** — la meta es realista.
  - [ ] **Relevante** — responde a una decisión real.
  - [ ] **Temporal** — tiene horizonte y frecuencia.
- **¿Qué acción dispara?** `[OBLIGATORIO]` — qué se hace si el indicador se pone en rojo y **quién** actúa (una persona, no "el equipo"). Ej.: "Si supera el 4,5%, el responsable de Customer Success lanza la campaña de retención y revisa las bajas una a una". Si no puedes contestar, el indicador todavía no sirve (test de acción).

## Cómo se calcula

- **Fórmula en lenguaje natural:** `[OBLIGATORIO]` — sin SQL. Ej.: "Clientes que cancelan durante el mes dividido entre clientes activos al inicio del mes, en porcentaje".
  - **Numerador (qué se cuenta arriba):** `[OBLIGATORIO]` — Ej.: "Clientes con baja efectiva en el mes".
  - **Denominador (entre qué se divide):** `[OBLIGATORIO]` — Ej.: "Clientes activos el día 1 del mes".
- **Qué se INCLUYE:** `[OBLIGATORIO]` — Ej.: "Bajas voluntarias e impagos confirmados".
- **Qué se EXCLUYE:** `[OBLIGATORIO]` — Ej.: "Cuentas de prueba internas, pausas temporales y bajas por fallecimiento".
- **Unidad y formato:** `[OBLIGATORIO]` — Ej.: "Porcentaje con un decimal".
- **Ventana temporal:** `[OBLIGATORIO]` — Ej.: "Mes natural".

## De dónde sale el dato

- **Fuente única de verdad en Metabase:** `[OBLIGATORIO]` — la pregunta o tabla **concreta** que se considera la única fuente válida para este indicador, para que todos midan e interpreten lo mismo (gobernanza ligera). Anota el ID o el nombre exacto. Ej.: "Pregunta #214 'Churn mensual', colección 'Operaciones', sobre las tablas `clientes` y `suscripciones'".
- **Prueba de cordura realizada:** `[OBLIGATORIO]` — valor de muestra calculado y periodo. Ej.: "Mayo 2026: 3,2% sobre 1.480 clientes. Orden de magnitud confirmado con el cliente". Indica si se usó `search` / `execute_query`.
- **Limitaciones / supuestos del dato:** `[OPCIONAL]` — aproximaciones o degradaciones. Ej.: "No distinguimos impago de baja voluntaria; se cuentan juntos (supuesto a confirmar)".

## Cómo se lee

- **Segmentaciones / cortes:** `[OPCIONAL]` — cómo se desglosa. Ej.: "Por plan, por país, por antigüedad del cliente".
- **Frecuencia de actualización y revisión:** `[OBLIGATORIO]` — Ej.: "Se calcula a diario; se revisa en el comité mensual".
- **Meta / objetivo:** `[OBLIGATORIO]` — valor deseado y de dónde sale. Ej.: "Por debajo del 3% mensual (media histórica 2025: 3,5%)".
- **Umbrales de semáforo:** `[OBLIGATORIO]`
  - 🟢 Verde: `[OBLIGATORIO]` — Ej.: "Menor que 3%".
  - 🟠 Ámbar: `[OBLIGATORIO]` — Ej.: "Entre 3% y 4,5%".
  - 🔴 Rojo: `[OBLIGATORIO]` — Ej.: "Mayor que 4,5%".
- **Tendencia:** `[OBLIGATORIO]` — frente a qué periodo se compara para ver si mejora o empeora. Ej.: "Variación respecto al mes anterior, en puntos porcentuales". Un valor en rojo pero mejorando se gestiona distinto a uno que empeora.
- **Comparativa de referencia (contexto):** `[OPCIONAL]` — frente a qué referencia externa se mira. Ej.: "Mismo mes del año anterior, meta o benchmark del sector".

## Gobierno

- **Responsable (owner):** `[OBLIGATORIO]` — una persona, no un departamento. Ej.: "Responsable de Customer Success".
- **Contramétrica asociada:** `[OPCIONAL]` — el número que no se debe romper al optimizar este. Ej.: "Tiempo de respuesta de soporte, para no retener a base de saturar al equipo".
- **Riesgos de manipulación:** `[OBLIGATORIO]` — cómo se podría "mejorar" haciendo trampa y cómo se detecta. Ej.: "Retrasar el registro de bajas para el mes siguiente; se vigila con el desfase entre solicitud y baja efectiva".

## Control de versiones

- **Fecha de definición:** `[OBLIGATORIO]`
- **Versión:** `[OBLIGATORIO]` — Ej.: "v1.0".
- **Validado con el cliente:** `[OBLIGATORIO]` — sí / no, y quién. Ej.: "Validado por Dirección de Operaciones el 18/06/2026".
- **Cambios respecto a la versión anterior:** `[OPCIONAL]` — si se cambia la definición, anótalo para no comparar series no comparables.
