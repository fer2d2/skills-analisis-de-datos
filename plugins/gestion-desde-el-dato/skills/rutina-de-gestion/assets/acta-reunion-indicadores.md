# Acta de reunión de indicadores

Plantilla de la skill `rutina-de-gestion`. Rellénala en cada reunión semanal. Es un documento vivo: el bloque "Seguimiento" se hereda de un acta a la siguiente para cerrar el ciclo Acción → Resultado. Borra los textos de ejemplo entre paréntesis.

Marcadores: `[OBLIGATORIO]` no puede quedar vacío; `[OPCIONAL]` se rellena si aplica.

---

## Cabecera

- **Equipo:** [OBLIGATORIO] (p. ej. "Soporte al cliente")
- **Fecha de la reunión:** [OBLIGATORIO] (AAAA-MM-DD)
- **Dueño de la rutina:** [OBLIGATORIO] (quién convoca y dirige)
- **Asistentes:** [OBLIGATORIO]
- **Duración objetivo:** 10-15 min

---

## 1. Indicadores comprometidos y semáforo `[OBLIGATORIO]`

Los 3-5 indicadores del equipo, cada uno con su estado de la semana. Semáforo respecto a su meta: 🟢 en objetivo · 🟡 atención · 🔴 fuera de objetivo.

| Indicador | Valor esta semana | Meta / umbral | Semáforo | Tendencia (vs. semana pasada) | Fuente única de verdad |
|-----------|-------------------|---------------|----------|-------------------------------|------------------------|
| (p. ej. Tickets sin responder >24h) | (8) | (≤ 5) | 🔴 | (↑ empeora) | ([OFICIAL] enlace Metabase) |
| | | | | | |
| | | | | | |

> Recordatorio: los 🟢 se nombran y se pasa de largo. El tiempo se invierte en los 🔴 y 🟡.

---

## 2. Acciones decididas esta semana `[OBLIGATORIO]`

Una fila por cada indicador en rojo o ámbar. Ningún rojo sale de la reunión sin acción, responsable y plazo.

| Indicador en rojo/ámbar | Causa probable (una frase) | Acción decidida | Responsable | Plazo | Tipo |
|-------------------------|----------------------------|-----------------|-------------|-------|------|
| (Tickets sin responder >24h) | (Pico de altas + una baja en el turno) | (Refuerzo de 2 personas en el turno de tarde) | (Coord. de turno) | (Próximo lunes) | Actuar |
| | | | | | Actuar / Investigar / Vigilar |

**Tipo de respuesta:**
- *Actuar* — sabemos qué hacer, se ejecuta ya.
- *Investigar* — no sabemos el porqué; se delega un análisis (`investigacion-de-causas`) con dueño y fecha.
- *Vigilar* — puede ser ruido de una semana; se revisa la próxima sin acción (usar con criterio, no como excusa).

---

## 3. Seguimiento de las acciones de la semana anterior `[OBLIGATORIO]`

Copiado de la tabla "Acciones" del acta anterior. Esto cierra el ciclo: ¿se hizo?, ¿funcionó?

| Acción de la semana pasada | Responsable | ¿Se hizo? | ¿El indicador mejoró? | Decisión |
|----------------------------|-------------|-----------|------------------------|----------|
| (Refuerzo turno de tarde) | (Coord. de turno) | (Sí) | (Sí, de 8 a 3 tickets) | Cerrar |
| | | Sí / No / Parcial | Sí / No / Aún pronto | Cerrar / Reabrir / Escalar |

> Si una acción no se hizo o no funcionó: reabrir con nuevo responsable/plazo, o escalar.

---

## 4. Matriz de roles del equipo `[OBLIGATORIO]`

Quién define, quién mide y quién actúa para cada indicador comprometido. Sin celdas vacías. (Suele cambiar poco; se revisa de vez en cuando, no cada semana.)

| Indicador | Define (definición y umbrales) | Mide (garantiza el dato) | Actúa (toma la acción) |
|-----------|--------------------------------|--------------------------|------------------------|
| (Tickets sin responder >24h) | (Resp. de Soporte) | (Analista de datos) | (Coord. de turno) |
| | | | |
| | | | |

---

## 5. Definiciones comunes `[OPCIONAL]`

Frase compartida de cada indicador donde haya riesgo de malentendido. Custodiada por el rol "Define".

- **(Cliente activo):** (cliente con al menos una compra en los últimos 90 días).
- 

---

## 6. Temas escalados o pendientes de análisis `[OPCIONAL]`

Rojos que necesitan más que una acción directa: análisis de causas, decisión de un nivel superior, etc. Con dueño y fecha.

| Tema | A quién se escala / delega | Plazo |
|------|----------------------------|-------|
| | | |

---

## 7. Notas y supuestos `[OPCIONAL]`

- Supuestos asumidos esta semana (p. ej. "el dato de X no se actualizó el viernes; se asume el del jueves").
- Cualquier nota relevante para la próxima reunión.

---

## Cierre

- **Próxima reunión:** [OBLIGATORIO] (fecha y hora)
- **Recordatorio de la regla de oro:** una reunión de indicadores que no termina con acciones, responsables y plazos es una reunión de contemplación.
