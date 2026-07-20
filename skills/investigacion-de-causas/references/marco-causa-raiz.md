# Marco de causa raíz

Guía de apoyo para la skill `investigacion-de-causas`. El orden importa: primero se confirma que el cambio es real, después se localiza dónde está, y solo al final se pregunta por qué. Saltarse pasos es la forma más rápida de llegar a una conclusión equivocada que suene convincente.

---

## 1. Checklist de artefactos a descartar primero (el paso cero)

Antes de buscar una sola causa de negocio, descarta que el "cambio" sea un espejismo de los datos. Recorre esta lista; si algo aplica, resuélvelo antes de seguir.

- **Cambio de definición o de fórmula.** ¿Alguien ha modificado qué incluye o excluye la métrica? Un día "clientes activos" pasa de "los que entraron este mes" a "los que entraron en 90 días" y el número se dispara sin que nada haya pasado en el negocio. Pregunta quién toca las definiciones y revisa el histórico de cambios.
- **Periodo incompleto.** ¿El último punto es un mes (o semana) cerrado, o aún entran datos? Las ventas del día en curso siempre parecen caer; las devoluciones y los pagos llegan con retraso. Compara siempre periodos cerrados con periodos cerrados.
- **Estacionalidad.** ¿El movimiento se repite cada año por estas fechas? Agosto, navidades, rebajas, inicio de curso, fines de semana. La defensa es comparar contra el **mismo periodo del año anterior** (interanual), no solo contra el mes anterior.
- **Efecto base.** ¿El periodo de referencia era anormalmente alto o bajo? Si el mes pasado hubo un pico por una campaña única, este mes "cae" sin que pase nada malo. Mira una serie de varios periodos, no solo dos puntos.
- **Cambio en el tracking o la recogida del dato.** ¿Se cambió el sistema, se añadió o quitó un filtro, se rompió una integración, se empezó a contar un canal nuevo? Un cambio técnico de medición se disfraza fácilmente de cambio de negocio.
- **Cambio en la composición de la base.** ¿Ha entrado un cliente enorme, una migración masiva, una promoción que metió mucho usuario de baja calidad? El agregado se mueve por el mix, no por el comportamiento.
- **Outliers y duplicados.** ¿Un puñado de registros extremos o duplicados está moviendo la media? Mira también la mediana y el recuento de filas.

**Regla:** si el cambio resulta ser un artefacto, el diagnóstico termina aquí. Dilo con claridad ("no es un cambio real: el mes de mayo aún no está cerrado") y ahórrale al cliente una investigación inútil.

---

## 2. Dimensiones típicas por las que segmentar

Un cambio agregado casi nunca está repartido por igual. Corta la métrica por estas dimensiones para encontrar dónde se concentra. Empieza por las más probables según el negocio y ve afinando.

- **Segmento de cliente:** plan o tarifa, tamaño (pyme vs. gran cuenta), antigüedad, sector.
- **Geografía:** país, región, ciudad. Útil para detectar problemas locales (un cambio fiscal, un competidor regional).
- **Canal:** de adquisición (orgánico, pago, referido), de venta (web, app, comercial), de soporte.
- **Producto:** línea, categoría, SKU, versión, plan contratado.
- **Cohorte temporal:** clientes que se dieron de alta en cada mes. Clave para churn y retención: un mal mes de captación tarda en notarse.
- **Dispositivo / plataforma:** móvil vs. escritorio, iOS vs. Android, navegador. Útil para métricas de producto y conversión.
- **Comportamiento previo:** usuarios nuevos vs. recurrentes, alto vs. bajo uso.

Técnica: para cada dimensión, compara el "antes" y el "después" por cada valor y calcula **cuánto del cambio total aporta cada grupo**. El foco es el grupo que explica la mayor parte del movimiento. A veces el agregado se mueve poco pero esconde dos grupos moviéndose fuerte en sentidos opuestos: eso también es un hallazgo.

---

## 3. Cómo construir un árbol de hipótesis

El error clásico es enamorarse de la primera explicación. El antídoto es listar todas las posibles **antes** de mirar los datos de contraste, y obligar a cada una a ser falsable.

1. **Enumera explicaciones plausibles** sin filtrar todavía: de producto, de precio, de mercado, de operaciones, de medición, de mix. Apunta también la corazonada del cliente, como una hipótesis más.
2. **Para cada hipótesis, escribe la prueba**: qué dato la **confirmaría** y qué dato la **descartaría**. Si no se te ocurre ninguna prueba, no es una hipótesis, es una opinión: fuera.
3. **Ordena por probabilidad y por coste de comprobación.** Empieza por las baratas de descartar y por las que el foco del paso 3 ya sugiere.
4. **Contrasta intentando refutar, no confirmar.** Una hipótesis que sobrevive a un intento honesto de tumbarla vale mucho más que una que solo buscabas confirmar.

Ejemplo de tabla:

| Hipótesis | Qué la confirmaría | Qué la descartaría | Veredicto |
|---|---|---|---|
| La subida de precio de mayo disparó el churn | El churn sube solo en clientes que vieron el nuevo precio | Los clientes a precio antiguo se van igual | Confirmada |
| Una incidencia técnica frustró a los usuarios | Pico de tickets/errores en las mismas fechas | No hay incidencias registradas | Descartada |
| Entró mucho cliente de baja calidad por una promo | La cohorte de la promo tiene churn muy superior | La promo no cambió el perfil de churn | Sin datos suficientes |

---

## 4. Los 5 porqués con datos

La técnica de los "5 porqués" evita quedarse en el síntoma, pero solo sirve si cada porqué se apoya en un dato, no en una suposición encadenada.

> 1. ¿Por qué subió el churn? → Porque se fue mucho cliente del plan Básico en España. *(dato: segmentación)*
> 2. ¿Por qué se fue el plan Básico? → Porque les subimos el precio en mayo. *(dato: el churn se concentra en quienes vieron el nuevo precio)*
> 3. ¿Por qué la subida los echó? → Porque la recibieron sin aviso previo. *(dato: no hubo comunicación; pico de bajas en los días siguientes al cargo)*
> 4. ¿Por qué no hubo aviso? → Porque no existe un proceso de comunicación de cambios de precio. *(dato: contexto operativo)*
> 5. ¿Por qué no existe ese proceso? → Porque nunca se había subido el precio a clientes en cartera. *(causa raíz organizativa)*

La causa raíz suele ser de proceso, no del síntoma. Pero no fuerces los cinco niveles: para cuando dejes de tener datos que respalden el siguiente porqué, y marca a partir de ahí como supuesto.

---

## 5. Causa vs. correlación

Que dos cosas se muevan a la vez no prueba que una cause la otra. Antes de declarar una causa, exige:

- **Mecanismo:** una historia creíble de **cómo** A provoca B. Si no sabes explicar el cómo, probablemente no es causa.
- **Orden temporal:** la causa debe **preceder** al efecto. Si el churn ya subía antes del cambio de precio, el precio no fue (o no fue el único).
- **Ausencia de tercera variable:** ¿hay algo que mueva a la vez la supuesta causa y el efecto? El clásico: "las ventas de helado y los ahogamientos suben juntos" → la causa común es el calor, no el helado.
- **Dosis-respuesta (si aplica):** a más causa, más efecto. Si el churn sube más donde la subida de precio fue mayor, la hipótesis gana mucha fuerza.

Desconfía de las coincidencias temporales: en un negocio pasan muchas cosas el mismo mes. Que algo coincida con tu cambio favorito no lo convierte en culpable.

---

## 6. La paradoja de Simpson (un agregado que engaña)

Es el motivo por el que **nunca** debes fiarte solo del número agregado. Una tendencia puede invertirse al separar por segmentos, porque cambia el peso de los grupos.

**Ejemplo.** La conversión global de la web sube del 2,5% al 3,3% de un mes a otro. Parece buena noticia. Al segmentar por dispositivo:

| Dispositivo | Peso del tráfico (antes → después) | Conversión (antes → después) |
|---|---|---|
| Escritorio | 20% → 70% | 5,0% → 4,0% |
| Móvil | 80% → 30% | 1,9% → 1,7% |
| **Global** | 100% | **2,5% → 3,3%** |

Comprobación: antes, 0,20×5,0 + 0,80×1,9 = 2,5%; después, 0,70×4,0 + 0,30×1,7 = 3,3%. Cada dispositivo **empeoró** (escritorio del 5,0 al 4,0; móvil del 1,9 al 1,7), pero el agregado **mejoró**. ¿Cómo? Solo cambió el mix: pasó a entrar mucho más tráfico de escritorio, que convierte mejor en términos absolutos, y eso tira del global hacia arriba aunque dentro de cada grupo todo vaya peor. La lección práctica: si el total mejora pero cada segmento empeora (o al revés), estás ante un cambio de composición, no de comportamiento. Segmenta siempre antes de celebrar o lamentar un movimiento del agregado.

---

## 7. Niveles de confianza

Termina cada diagnóstico con un nivel de confianza honesto. Es lo que separa un informe serio de una afirmación gratuita.

- **Alta:** evidencia directa y convergente. Hay mecanismo, orden temporal correcto, el efecto se concentra justo donde la causa actúa y otras hipótesis quedaron descartadas con datos. Se puede actuar con seguridad.
- **Media:** la evidencia apunta claramente a la causa, pero queda algún cabo suelto: una hipótesis alternativa no del todo descartada, o falta confirmar el mecanismo. Se puede actuar, vigilando.
- **Baja:** correlación razonable pero sin prueba sólida del mecanismo, o datos insuficientes para descartar alternativas. Sirve como hipótesis de trabajo, no como conclusión. Recomienda qué dato adicional subiría la confianza antes de tomar decisiones caras.

Regla de oro: es mejor decir "confianza media, falta confirmar X" que vender una causa como cierta y que la realidad la desmienta a la semana siguiente.
