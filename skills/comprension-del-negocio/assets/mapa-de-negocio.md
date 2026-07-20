# Mapa de negocio — [NOMBRE DEL CLIENTE]

> Plantilla de salida de la skill `comprension-del-negocio`. Rellena los bloques marcados `[OBLIGATORIO]`; los `[OPCIONAL]` enriquecen el mapa pero no lo bloquean. Donde no tengas certeza, usa un supuesto explícito y deja la pregunta en el bloque final.

- **Cliente:** [nombre]
- **Sector:** [retail / SaaS / servicios / otro]
- **Fecha del mapa:** [AAAA-MM-DD]
- **Elaborado por:** [tu nombre]
- **Estado:** Borrador / Validado con cliente

---

## 1. Modelo de negocio en una página [OBLIGATORIO]

Cómo crea y captura valor el cliente. Una frase por bloque.

- **Clientes (¿a quién sirve?):**
- **Propuesta de valor (¿qué problema resuelve?):**
- **Canales (¿cómo capta y entrega?):**
- **Ingresos (¿cómo entra el dinero?):** [venta única / recurrente / comisión / mixto]
- **Costes clave (¿qué se lleva el margen?):**
- **Métrica de salud (¿qué número resume si va bien?):**

**Resumen en una frase:** "El cliente gana dinero ________________."

---

## 2. Cadena de valor / viaje central [OBLIGATORIO]

Las etapas por las que pasa un cliente o un pedido, en orden y en lenguaje del cliente.

`Etapa 1 → Etapa 2 → Etapa 3 → Etapa 4 → Etapa 5`

Ejemplo: `Captación → Presupuesto → Primera compra → Recompra → Baja`

- **Puntos de fuga (dónde se cae la gente):** [OPCIONAL]

---

## 3. Mapa de decisiones [OBLIGATORIO]

| Decisión recurrente | Quién decide | Frecuencia | Con qué info se apoya hoy |
|---|---|---|---|
| | | | |
| | | | |
| | | | |

> Marca con ⚠️ las decisiones que hoy se toman "a ojo" o con datos que llegan tarde: son las oportunidades más claras.

---

## 4. Inventario de datos en Metabase [OBLIGATORIO]

Recursos existentes (colecciones, tablas, preguntas, dashboards) traducidos a lenguaje de negocio. Obtenido con `search` y `read_resource`.

| Recurso (nombre en Metabase) | Tipo | Qué representa en lenguaje de negocio | Fiable? |
|---|---|---|---|
| | tabla / pregunta / dashboard / colección | | sí / dudoso |
| | | | |

> Si no tuviste acceso a Metabase, déjalo en blanco y anótalo como pregunta pendiente.

---

## 5. Cruce negocio ↔ datos: huecos [OBLIGATORIO]

Para cada decisión clave del bloque 3, ¿hay datos que la sostengan?

| Decisión clave | Estado | Qué falta para cubrirla |
|---|---|---|
| | cubierto / parcial / hueco | |
| | | |

> Los **huecos** son el hallazgo más valioso del mapa. Ponlos en primer plano, no los disimules.

---

## 6. Glosario del cliente [OBLIGATORIO]

Cómo llama el cliente a cada cosa y qué significa exactamente.

| Término del cliente | Definición exacta | Ambigüedad / aclaración pendiente |
|---|---|---|
| Cliente activo | | |
| Venta | | ¿incluye IVA? ¿resta devoluciones? |
| | | |

---

## 7. Supuestos [OBLIGATORIO]

Lo que he dado por hecho sin confirmar. Cada uno marcado en voz alta.

- [SUPUESTO] ________________ — pendiente de confirmar.
- [SUPUESTO] ________________ — pendiente de confirmar.

---

## 8. Preguntas pendientes [OBLIGATORIO]

Lo que necesito preguntar al cliente para cerrar el mapa.

1.
2.
3.

---

## Validación [OPCIONAL]

- **Revisado con:** [persona del cliente]
- **Fecha de validación:**
- **Cambios tras validar:**
