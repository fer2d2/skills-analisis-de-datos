# Guía práctica: el lienzo de negocio simplificado

Esta guía te ayuda a rellenar el bloque "modelo de negocio en una página" del mapa. Es un lienzo reducido y adaptado a consultoría de datos: no buscamos un plan de empresa, buscamos entender lo justo para saber **qué medir y qué decisiones sostener**.

Rellena cada bloque con frases del cliente, no con teoría. Si un bloque te queda vacío, eso es una pregunta pendiente, no un fallo.

---

## Los bloques del lienzo

### 1. Clientes (¿a quién sirve?)
A quién vende o sirve el cliente. Si hay varios tipos, sepáralos: no es lo mismo el comprador puntual que el cliente recurrente, ni la empresa grande que el autónomo.

Pregunta:
- "¿Quiénes son vuestros clientes? ¿Hay varios tipos muy distintos?"
- "¿Cuál de esos tipos os deja más dinero? ¿Y cuál os da más trabajo?"

Para datos importa: casi siempre querrás **segmentar** por tipo de cliente. Si el cliente no distingue tipos, anótalo.

### 2. Propuesta de valor (¿qué problema resuelve?)
Qué problema le resuelve al cliente y por qué le eligen a él y no a la competencia.

Pregunta:
- "Si un cliente os elige en lugar del de al lado, ¿por qué lo hace?"
- "¿Qué pasaría si mañana no existierais?"

### 3. Canales (¿cómo llega y cómo entrega?)
Por dónde capta clientes (marketing, comercial, boca a boca) y por dónde entrega el producto o servicio (tienda física, web, app, equipo de campo).

Pregunta:
- "¿Por dónde os llegan los clientes nuevos?"
- "¿Cómo reciben lo que venden?"

Para datos importa: cada canal suele tener su propia fuente de datos (web analytics, TPV, CRM). Apunta qué canal vive en qué sistema.

### 4. Ingresos (¿cómo entra el dinero?)
El mecanismo por el que entra el dinero. Es el bloque más importante para datos. Distingue:
- **Venta única / transaccional**: se cobra por pedido (retail, ecommerce).
- **Recurrente / suscripción**: se cobra cada periodo (SaaS, membresías).
- **Comisión / marketplace**: se cobra un porcentaje por intermediar.
- **Mixto**: varias de las anteriores.

Pregunta:
- "¿Cobráis una vez por venta, o cada mes/año?"
- "¿De dónde viene el grueso de la facturación?"
- "¿Hay ingresos recurrentes? ¿Qué porcentaje?"

### 5. Costes clave (¿qué se lleva el margen?)
Qué costes son grandes o variables y mueven de verdad el margen. No buscamos contabilidad, buscamos los dos o tres costes que el cliente vigila.

Pregunta:
- "¿Qué coste os preocupa más vigilar?"
- "Cuando vendéis más, ¿qué coste sube con vosotros?"

### 6. Métrica de salud (¿qué número resume si va bien?)
El número que el dueño mira para saber si el mes va bien. A veces es facturación, a veces ocupación, a veces nuevos clientes. Es una pista enorme de por dónde empezar a medir.

Pregunta:
- "Si solo pudieras mirar un número para saber si el mes va bien, ¿cuál sería?"

---

## Ejemplos por sector

Úsalos como plantilla mental, no como respuesta. Cada cliente real se desviará.

### Retail / ecommerce
- **Clientes**: compradores finales; a menudo se separan nuevos vs. recurrentes.
- **Propuesta**: surtido, precio, conveniencia, rapidez de entrega.
- **Canales**: tienda física, web, marketplaces. Datos repartidos entre TPV y plataforma online.
- **Ingresos**: venta única transaccional. Métricas típicas: ticket medio, unidades por pedido, frecuencia de compra.
- **Costes clave**: coste de producto (margen bruto), logística, devoluciones, marketing de captación.
- **Métrica de salud**: ventas del día/semana y margen; recurrencia de clientes.
- **Cadena de valor típica**: captación → visita/sesión → compra → entrega → recompra → baja.
- **Trampas de definición**: ¿"venta" incluye IVA?, ¿restas devoluciones?, ¿un "cliente" es por email o por tarjeta?

### SaaS / suscripción
- **Clientes**: cuentas (empresas) y usuarios; suele importar el segmento por tamaño o plan.
- **Propuesta**: software que resuelve un dolor concreto de forma recurrente.
- **Canales**: web self-service, equipo comercial, partners.
- **Ingresos**: recurrente. Métricas típicas: MRR/ARR, altas, bajas (churn), expansión.
- **Costes clave**: infraestructura, soporte, coste de captación (CAC).
- **Métrica de salud**: MRR neto y churn.
- **Cadena de valor típica**: lead → demo/prueba → alta → activación (primer uso real) → renovación → expansión o baja.
- **Trampas de definición**: ¿"cliente activo" es quien paga o quien usa?, ¿el churn se mide por cuentas o por euros?, ¿una prueba gratuita cuenta como cliente?

### Servicios profesionales / consultoría
- **Clientes**: empresas que contratan proyectos o retainers.
- **Propuesta**: experiencia y entrega de un resultado, normalmente a medida.
- **Canales**: relaciones, referidos, comercial directo.
- **Ingresos**: por proyecto o por horas; a veces retainer recurrente.
- **Costes clave**: el principal es el tiempo de las personas (utilización del equipo).
- **Métrica de salud**: facturación por consultor, utilización (horas facturables / disponibles), pipeline.
- **Cadena de valor típica**: contacto → propuesta → adjudicación → entrega del proyecto → cobro → recurrencia.
- **Trampas de definición**: ¿"proyecto cerrado" es entregado o cobrado?, ¿qué horas son "facturables"?, ¿un cliente con dos proyectos cuenta una vez o dos?

---

## Cómo usar el lienzo en la conversación

1. No pidas que rellenen el lienzo: pregunta y rellénalo tú.
2. Empieza por Ingresos y Clientes; son los que más orientan el trabajo de datos.
3. Cada vez que una respuesta sea ambigua, anótala en el glosario del cliente, no la resuelvas tú.
4. Cierra repitiéndole el lienzo en voz alta: "Entonces ganáis dinero así, ¿correcto?". Esa devolución es donde aparecen los matices que valen oro.
