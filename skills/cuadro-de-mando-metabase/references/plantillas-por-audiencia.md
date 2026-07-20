# Plantillas de cuadro de mando por audiencia

Tres plantillas según para quién es el panel. **Audiencias distintas piden cuadros distintos, no más filtros.** Un director y un operativo no necesitan el mismo dashboard con un filtro extra: necesitan dos paneles con métricas, nivel de detalle y frecuencia diferentes. Usa estas plantillas como punto de partida y adáptalas siempre al cliente.

La regla que las distingue: **a más alto el nivel, más agregación, menos métricas y menos frecuencia; a más operativo, más detalle accionable y más frecuencia.**

---

## 1. Dirección — "¿Cómo va el negocio?"

**Para quién:** comité de dirección, gerencia, dueños. Poco tiempo, miran el panel para decidir dónde poner el foco y dónde no.

**Pregunta principal:** *"¿Vamos bien o mal respecto a nuestros objetivos, y qué cambió?"*

**Frecuencia de uso:** mensual o trimestral (a veces un vistazo semanal). No es una pantalla que se mire cada día.

**Qué métricas:**
- **Estrella (1–2):** la North Star del negocio y/o el resultado financiero clave. Por ejemplo *"Ingresos del mes vs. objetivo"* o *"Margen acumulado del trimestre"*.
- **Apoyo (3–4):** los grandes indicadores de salud, cada uno con su tendencia y su comparativa vs. objetivo. Por ejemplo: nuevos clientes, tasa de retención/churn, ticket medio, caja.
- **Desglose (2–3):** el corte estratégico que importa a dirección: por línea de negocio, por región, por canal. Lo justo para saber **dónde** está la fuerza o el problema, no el detalle.

**Layout (boceto):**
```
[ ESTRELLA grande: resultado vs. objetivo ]   [ semáforo / variación ]
[ Tendencia 12 meses de la estrella (línea) ]
[ Apoyo 1 ] [ Apoyo 2 ] [ Apoyo 3 ] [ Apoyo 4 ]   (números con flecha vs. periodo anterior)
[ Desglose por línea de negocio (barras) ] [ Desglose por región (barras/mapa) ]
```

**Filtros:** mínimos. Fecha (mes/trimestre) y, como mucho, un selector de línea de negocio. Dirección quiere el titular hecho, no ponerse a filtrar.

**Tono:** menos de 8 tarjetas. Cada una debe poder explicarse en una frase. Si dirección tiene que pensar más de diez segundos, sobra detalle.

---

## 2. Mando intermedio — "¿Cómo va mi área y dónde actúo?"

**Para quién:** responsables de área, jefes de equipo (ventas, marketing, soporte, operaciones). Conocen bien su parcela y usan el panel para gestionar la semana.

**Pregunta principal:** *"¿Mi área cumple sus objetivos y qué palanca muevo para mejorar?"*

**Frecuencia de uso:** semanal, a veces diaria. Es una herramienta de seguimiento, no solo de reporte.

**Qué métricas:**
- **Estrella (1–2):** el objetivo del área. Por ejemplo *"Ventas del equipo vs. cuota del mes"* o *"Tickets resueltos dentro de SLA"*.
- **Apoyo (4–6):** las métricas operativas que el responsable mueve: actividad del embudo, conversión por etapa, tiempo medio, carga por persona, leading indicators que anticipan el resultado.
- **Desglose (3–5):** aquí el desglose es protagonista, no accesorio. Por comercial, por producto, por campaña, por agente. Es donde el mando ve **quién/qué** va bien o mal para actuar.

**Layout (boceto):**
```
[ ESTRELLA: objetivo del área vs. cuota ]   [ progreso del mes ]
[ Embudo / etapas (barras) ]   [ Tendencia semanal (línea) ]
[ Apoyo 1 ] [ Apoyo 2 ] [ Apoyo 3 ]
[ Desglose por persona/producto (barras o tabla con ranking) ]
[ Tabla de seguimiento: top casos a atender ]
```

**Filtros:** fecha (semana/mes), y filtros de su parcela que **sí** va a tocar: por miembro del equipo, por producto, por campaña. Drill-down útil: clic en una barra → detalle de esa categoría.

**Tono:** 8–12 tarjetas. Equilibra resultado (lagging) y palancas (leading). El desglose tiene que llevar a una acción concreta: *"este comercial va flojo en conversión, hablo con él"*.

---

## 3. Operativo — "¿Qué hago ahora?"

**Para quién:** equipo de primera línea (agentes de soporte, comerciales, almacén, planta). Usan el panel como lista de trabajo, no para reflexionar sobre tendencias.

**Pregunta principal:** *"¿Qué tengo que atender hoy/ahora y en qué orden?"*

**Frecuencia de uso:** diaria, incluso en tiempo casi real (refresco frecuente). Es una pantalla de trabajo.

**Qué métricas:**
- **Estrella (1–2):** el indicador de "estado ahora": *"Pedidos pendientes de enviar"*, *"Tickets abiertos por encima de SLA"*, *"Cola de llamadas"*.
- **Apoyo (2–4):** ritmo del día vs. lo esperado: hechos hoy, pendientes, tiempo medio actual, alertas activas.
- **Detalle (protagonista):** **tablas accionables**. Cada fila es algo que alguien tiene que hacer, ordenada por prioridad/urgencia, con quién, qué y desde cuándo.

**Layout (boceto):**
```
[ ESTRELLA: pendientes ahora ]  [ Hechos hoy vs. objetivo ]  [ Alertas activas ]
[ Tendencia intradía (línea sencilla) ]
[ TABLA accionable: casos pendientes ordenados por prioridad ]
   ( ID | cliente/pedido | estado | responsable | antigüedad | acción )
```

**Filtros:** los de su trabajo inmediato: por estado, por prioridad, por "asignados a mí". Fecha casi siempre es "hoy" por defecto. Nada de filtros estratégicos.

**Tono:** poca agregación, mucho detalle. El éxito es que la persona abra el panel y sepa **exactamente** qué hacer sin preguntar a nadie. Aquí la tabla manda y los gráficos son secundarios.

---

## Cómo elegir y combinar

- Si te piden "un panel para toda la empresa", casi seguro son **varios** cuadros enlazados, uno por audiencia, no uno gigante.
- El mismo indicador aparece con **distinto nivel de detalle** según la audiencia: para dirección, "ventas del mes"; para el mando, "ventas por comercial"; para el operativo, "los pedidos de hoy de este comercial".
- Cuando dudes de qué plantilla aplicar, vuelve al propósito en una frase y a la frecuencia de uso: te dicen el nivel.
