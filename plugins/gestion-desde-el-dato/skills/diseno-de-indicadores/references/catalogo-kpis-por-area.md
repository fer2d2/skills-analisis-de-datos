# Catálogo de KPIs habituales por área

Punto de partida para no empezar la hoja en blanco. **No es una lista para copiar y pegar.** Cada negocio define sus conceptos a su manera, así que toma estos indicadores como inspiración y adáptalos: confirma las inclusiones/exclusiones con el cliente, comprueba en Metabase que el dato existe y redacta la ficha completa. Una definición de una línea nunca es suficiente para producción; es solo el titular.

> Aviso: muchos de estos KPIs tienen variantes según el modelo de negocio (recurrente vs. transaccional, B2B vs. B2C, producto vs. servicio). Elige los que respondan a una decisión real del cliente, no todos.

## Ventas / Comercial

- **Ingresos del periodo:** total facturado en una ventana, neto de devoluciones y descuentos.
- **Ticket medio:** ingresos dividido entre número de pedidos o clientes.
- **Tasa de conversión comercial:** oportunidades ganadas sobre oportunidades trabajadas.
- **Valor del pipeline cualificado:** suma del importe potencial de oportunidades abiertas que cumplen criterios de cualificación (leading).
- **Ciclo de venta medio:** días entre la creación de la oportunidad y su cierre.
- **Tasa de ganancia (win rate):** oportunidades ganadas sobre el total cerradas (ganadas + perdidas).
- **Crecimiento de ventas:** variación porcentual de ingresos frente al periodo comparable.
- **Cumplimiento de cuota:** ventas reales sobre objetivo asignado.

## Marketing

- **Coste por lead (CPL):** inversión de marketing entre número de leads generados.
- **Coste de adquisición de cliente (CAC):** coste total de ventas y marketing entre clientes nuevos captados.
- **Tasa de conversión del embudo:** porcentaje que avanza de una etapa a la siguiente (visita → lead → cliente).
- **Leads cualificados (MQL/SQL):** leads que cumplen criterios de calidad y avanzan, no el total bruto.
- **Retorno de la inversión publicitaria (ROAS):** ingresos atribuidos entre gasto en publicidad.
- **Tasa de interacción:** interacciones útiles sobre alcance (mejor que seguidores totales).
- **Tráfico cualificado:** visitas que realizan una acción de valor, no visitas a secas.

## Financiero

- **Margen bruto:** ingresos menos coste directo, sobre ingresos, en porcentaje.
- **Margen neto / beneficio:** beneficio después de todos los costes, sobre ingresos.
- **EBITDA:** beneficio antes de intereses, impuestos, depreciaciones y amortizaciones.
- **Flujo de caja operativo:** efectivo generado por la operación en el periodo.
- **Periodo medio de cobro:** días que tardas de media en cobrar una factura.
- **Periodo medio de pago:** días que tardas de media en pagar a proveedores.
- **Runway / liquidez:** meses de operación que cubre la caja actual al ritmo de gasto presente.
- **Ingreso recurrente mensual (MRR) / anual (ARR):** ingresos recurrentes normalizados por mes o año (negocios de suscripción).

## Operaciones

- **Entregas a tiempo (OTD):** porcentaje de pedidos entregados dentro del plazo prometido.
- **Tiempo de ciclo:** tiempo medio que tarda un proceso de principio a fin.
- **Tasa de defectos / errores:** unidades defectuosas sobre total producido o entregado.
- **Productividad por persona:** salida útil entre recursos empleados.
- **Coste unitario:** coste total de producción entre unidades producidas.
- **Tasa de utilización:** capacidad usada sobre capacidad disponible.
- **Tasa de cumplimiento de SLA:** casos atendidos dentro del nivel de servicio acordado.

## Cliente / Retención

- **Tasa de abandono (churn):** clientes que se van en el periodo sobre clientes al inicio.
- **Tasa de retención:** complementaria del churn; clientes que permanecen.
- **Valor de vida del cliente (LTV):** ingreso o margen total esperado de un cliente durante su relación.
- **Ratio LTV/CAC:** cuánto vale un cliente frente a lo que cuesta captarlo (sano por encima de 3).
- **NPS (Net Promoter Score):** disposición a recomendar, de promotores menos detractores.
- **CSAT (satisfacción):** porcentaje de clientes satisfechos tras una interacción.
- **Tasa de recompra:** clientes que vuelven a comprar en una ventana dada.
- **Ingreso neto por retención (NRR):** ingreso del mismo grupo de clientes hoy vs. hace un año, incluyendo subidas, bajadas y abandonos.

## Producto

- **Usuarios activos (DAU/WAU/MAU):** usuarios que realizan una acción de valor en el día, semana o mes.
- **Ratio de pegajosidad (stickiness):** activos diarios sobre activos mensuales (con qué frecuencia vuelven).
- **Tasa de adopción de una funcionalidad:** usuarios que usan una función sobre los que podrían.
- **Tasa de activación:** nuevos usuarios que alcanzan el primer momento de valor.
- **Tasa de retención por cohorte:** porcentaje de una cohorte que sigue activa pasados X días/semanas.
- **Time to value:** tiempo desde el alta hasta que el usuario obtiene el primer valor.
- **Frecuencia de uso:** número medio de sesiones o acciones por usuario activo.

---

Para cualquiera de estos: lleva el candidato al `## Proceso` de la skill, pásalo por el filtro de vanidad, haz la prueba de cordura en Metabase con `search`/`execute_query` y rellena la ficha en `assets/ficha-de-indicador.md`.
