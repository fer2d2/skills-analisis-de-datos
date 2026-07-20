# Cómo construir un árbol de métricas

Guía de apoyo para `arbol-de-metricas`. Aquí tienes los dos tipos de descomposición, la regla MECE explicada en llano, tres ejemplos completos por sector dibujados a mano y los errores que más se repiten. Léela cuando dudes de cómo partir un número o de si tu árbol está bien construido.

---

## Los dos tipos de descomposición

Solo hay dos maneras básicas de partir una métrica. Casi cualquier árbol mezcla las dos a distintos niveles.

### Multiplicativa (×)

El número es el **producto** de varios factores. Es la más potente porque cada factor suele ser una palanca conceptualmente independiente que un equipo distinto puede mover.

- "Ingresos = nº de clientes × frecuencia de compra × ticket medio"
- "Ingresos online = visitas × tasa de conversión × valor medio del pedido"
- "MRR = nº de clientes × ingreso medio por cliente (ARPA)"

Regla de oro: al multiplicar todos los hijos debe salir el padre. Y, muy útil para priorizar: en una rama multiplicativa, mejorar un factor un 10% (dejando los demás igual) mejora el padre un 10%. Eso hace que la sensibilidad sea fácil de leer.

### Aditiva (+ / −)

El número es la **suma** (o resta) de partes. Sirve para separar segmentos, canales, líneas de negocio o para distinguir lo que entra de lo que sale.

- "Ingresos totales = online + tienda física + mayorista"
- "Altas netas de clientes = altas brutas − bajas (churn)"
- "Margen = ingresos − coste de ventas − costes operativos"

Regla de oro: al sumar (y restar) los hijos debe salir el padre. La sensibilidad aquí no es proporcional: mover en 1.000 € una parte mueve el total en 1.000 €, da igual el tamaño de esa parte. Por eso conviene mirar el peso absoluto de cada sumando.

### ¿Cuál elijo?

Elige la descomposición que refleje **cómo el cliente gestiona el negocio**, no la más bonita. Si tiene equipos por canal, descompón por canal (aditiva). Si la palanca es la conversión, descompón en embudo (multiplicativa). Un mismo número se puede partir de varias formas válidas; la mejor es la que coloca las palancas reales del cliente en las hojas.

---

## La regla MECE: sin solapes y exhaustivo

Cada vez que partes un nodo en hijos, esos hijos tienen que cumplir dos condiciones. En inglés se llama MECE; en castellano llano:

- **Sin solapes (mutuamente excluyentes):** ningún dato cuenta dos veces. Si descompones ventas en "clientes nuevos" y "clientes recurrentes", un mismo pedido no puede caer en los dos. Si partes por canal, una venta omnicanal no puede sumarse en dos sitios. El solape infla el árbol y rompe la aritmética.
- **Exhaustivo (colectivamente completo):** los hijos cubren *todo* el padre, sin huecos. Si "Ingresos = online + tienda" pero existe un canal mayorista que olvidaste, el árbol no cuadrará. Cuando no estés seguro de haberlo cubierto todo, añade un cajón "otros" explícito en vez de dejar el hueco escondido.

La prueba de MECE es la misma que la validación aritmética: **si sumas (o multiplicas) los hijos y no sale el padre, o te sobra algo (solape) o te falta algo (no exhaustivo).**

---

## Ejemplo 1 — Retail / Ecommerce: descomponer ingresos

Raíz: ingresos del mes. Primer nivel multiplicativo (clientes × frecuencia × ticket), luego se baja a palancas.

```
INGRESOS DEL MES = 480.000 €
│
├── Nº de clientes que compran  (= 8.000)                         [× multiplicativa]
│   ├── Tráfico / visitas a la web  (= 200.000)                   ← palanca: marketing
│   └── Tasa de conversión  (= 4%)                                ← palanca: web/UX
│       ├── % que añade al carrito  (= 12%)                       ← palanca: ficha de producto
│       └── % que completa el pago  (= 33%)                       ← palanca: checkout / envíos
│
├── Frecuencia de compra (compras por cliente y mes) (= 1,2)      [× multiplicativa]
│   ├── % de clientes en programa de fidelización  (= 25%)        ← palanca: CRM / fidelización
│   └── Nº de campañas de email al mes  (= 4)                     ← palanca: marketing
│
└── Ticket medio por compra  (= 50 €)                             [× multiplicativa]
    ├── Nº de artículos por pedido  (= 2,1)                       ← palanca: cross-sell / bundles
    └── Precio medio por artículo  (= 23,8 €)                     ← palanca: pricing / mix
```

Comprobación: 8.000 × 1,2 × 50 € = 480.000 €. Cuadra.
Lectura para priorizar: la conversión (4%) y el % de checkout completado (33%) suelen ser las hojas más baratas de mover; subir precio medio mueve mucho pero arriesga volumen.

---

## Ejemplo 2 — SaaS: descomponer el MRR y el churn

Raíz: MRR (ingreso recurrente mensual). Primer nivel aditivo (de dónde sale el cambio del mes), con una rama de churn que se descompone aparte.

```
MRR A FIN DE MES = 220.000 €
│
└── Variación del MRR en el mes                                   [+ aditiva]
    ├── + MRR nuevo (altas)  (= +18.000 €)                        ← palanca: ventas / marketing
    │   ├── Nº de altas  (= 60)                                   ← palanca: generación de leads
    │   └── ARPA de las altas  (= 300 €)                          ← palanca: plan / pricing
    ├── + Expansión (upsell / más asientos)  (= +6.000 €)         ← palanca: customer success
    ├── − Contracción (downgrades)  (= −2.500 €)                  ← palanca: customer success
    └── − Churn (bajas)  (= −9.500 €)                             [se descompone abajo]

CHURN DEL MES = 9.500 €
│
└── Churn de ingresos = nº de clientes que se van × ARPA          [× multiplicativa]
    ├── Nº de clientes que se van  (= 32)
    │   ├── Tasa de churn de clientes nuevos (<3 meses)  (= 6%)   ← palanca: onboarding
    │   └── Tasa de churn de clientes maduros  (= 1,5%)           ← palanca: producto / valor
    └── ARPA de los que se van  (= 297 €)                         ← palanca: encaje del segmento
```

Comprobación (aditiva): +18.000 + 6.000 − 2.500 − 9.500 = +12.000 € de variación neta del mes.
Lectura: si el churn se concentra en clientes nuevos (6% vs 1,5%), la palanca no es el producto sino el onboarding. El árbol te lo dice antes de investigar.

---

## Ejemplo 3 — Servicios profesionales: descomponer utilización y margen

Raíz: margen del área de consultoría. Mezcla aditiva (ingresos − costes) y multiplicativa (los ingresos como horas facturables × tarifa).

```
MARGEN DEL MES = 90.000 €
│
├── Ingresos facturados  (= 300.000 €)                            [+ aditiva con costes abajo]
│   └── = Horas facturables × tarifa media                       [× multiplicativa]
│       ├── Horas facturables  (= 3.000 h)
│       │   ├── Nº de consultores  (= 25)                         ← palanca: contratación
│       │   ├── Horas disponibles por consultor  (= 160 h)        ← palanca: capacidad
│       │   └── % de utilización (horas facturadas / disponibles) (= 75%)  ← palanca: comercial / staffing
│       └── Tarifa media por hora  (= 100 €)                      ← palanca: pricing / mix de proyectos
│
└── − Costes  (= 210.000 €)                                       [− aditiva]
    ├── Coste de los consultores  (= 180.000 €)                   ← palanca: estructura salarial
    └── Costes de estructura  (= 30.000 €)                        ← palanca: gastos generales
```

Comprobación: ingresos 3.000 h × 100 € = 300.000 €; margen 300.000 − 210.000 = 90.000 €. Cuadra.
Lectura: en servicios, la utilización (75%) es casi siempre la palanca reina: subirla 5 puntos cae directo al margen sin contratar a nadie.

---

## Errores frecuentes (y cómo evitarlos)

1. **Hojas que no son accionables.** Terminar en "frecuencia de compra" o "tasa de conversión" y dejarlo ahí. Eso es un driver, no una palanca: nadie "mueve la conversión" directamente, mueve el checkout o la ficha de producto. Sigue bajando hasta algo que se pueda decidir.

2. **Aritmética que no cuadra.** Dibujar un árbol bonito sin comprobar que los hijos reconstruyen al padre. Si no cierra, falta una rama o hay un solape. Comprueba siempre, primero sobre el papel y luego con los datos reales.

3. **Solapes ocultos.** Partir en "clientes nuevos + clientes recurrentes + clientes de promoción" cuando un cliente nuevo con promoción cae en dos cajones. Define los hijos para que sean excluyentes.

4. **Mezclar niveles distintos.** Colgar del mismo padre un factor de alto nivel ("tráfico") junto a uno muy de detalle ("% de descuento en la newsletter del martes"). Cada nivel debe tener piezas comparables en granularidad.

5. **Descomponer por lo que es fácil de medir, no por lo que importa.** Partir el número como salen las tablas de Metabase en vez de como el cliente gestiona el negocio. El dato sirve al árbol, no al revés.

6. **Árbol sin dueños ni sensibilidad.** Un árbol que solo describe pero no dice qué palanca pesa más ni quién la mueve no ayuda a decidir. La estructura es la mitad; la priorización es la otra mitad.

7. **Confundir efecto matemático con esfuerzo real.** Que subir el precio un 10% dé +10% de ingresos en el papel no significa que sea la mejor palanca: puede hundir el volumen. Anota siempre, junto a la sensibilidad, una nota de cuán difícil es mover esa palanca de verdad.

8. **Inventar valores.** Rellenar nodos sin dato con cifras "aproximadas" para que el árbol quede completo. Un nodo "[sin dato]" honesto vale más que un número falso que el cliente tomará por bueno.
