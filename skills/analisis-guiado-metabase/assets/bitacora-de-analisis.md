# Bitácora de análisis

> Plantilla de salida de la skill `analisis-guiado-metabase`. Rellénala al terminar cada análisis: es el artefacto reutilizable que queda del trabajo y lo que permite repetir, auditar o defender el resultado más adelante. Los campos `[OBLIGATORIO]` no pueden quedar en blanco; los `[OPCIONAL]` se rellenan si aplican.

---

## 1. Pregunta de negocio `[OBLIGATORIO]`

> La pregunta tal como la formuló el consultor, en lenguaje de negocio.

_Ej.: "¿Cuántos clientes distintos compraron por primera vez entre enero y mayo de 2026 en el canal online?"_

- **Unidad de análisis (qué es una fila del resultado):** `[OBLIGATORIO]`
- **Periodo:** `[OBLIGATORIO]`
- **Segmento / filtros pedidos:** `[OBLIGATORIO]`
- **Para qué se va a usar (decisión que depende del dato):** `[OPCIONAL]`

## 2. Plan en una frase `[OBLIGATORIO]`

> La métrica, la dimensión, el periodo y los filtros en una sola frase, tal como se validó con el consultor antes de ejecutar.

_Ej.: "Vamos a contar clientes únicos con su primer pedido, agrupados por mes, entre el 1 de enero y el 31 de mayo de 2026, solo del canal online, excluyendo pedidos anulados y de prueba."_

- **¿Validado con el consultor antes de ejecutar?** `[OBLIGATORIO]` (Sí / No — y por qué)

## 3. Fuente de datos `[OBLIGATORIO]`

> De dónde sale el dato en Metabase.

- **Tabla(s) usada(s):** `[OBLIGATORIO]`
- **Pregunta de Metabase reutilizada (si la hubo):** `[OPCIONAL]`
- **Columnas clave y qué significan en negocio:** `[OBLIGATORIO]`
  _Ej.: `fecha_pedido` = fecha de la compra; `importe_total` = en euros, con IVA; `estado` = "pagado"/"anulado"._
- **Cómo se obtuvo:** `[OBLIGATORIO]` (consulta estructurada con `construct_query`/`execute_query`, o SQL a medida con `execute_sql`)

## 4. Resultado `[OBLIGATORIO]`

> El número o la tabla que salió, en bruto. Pega aquí la cifra o las filas relevantes.

_Ej.: "Total enero–mayo: 4.218 clientes nuevos. Por mes: ene 612, feb 701, mar 890, abr 998, may 1.017."_

## 5. Validaciones hechas `[OBLIGATORIO]`

> Qué comprobaste antes de creerte el resultado (ver `references/validar-resultado.md`). Marca lo verificado y anota lo relevante.

- [ ] Orden de magnitud razonable
- [ ] Los totales cuadran (las partes suman el total)
- [ ] Número de filas esperado (no faltan periodos)
- [ ] Nulos revisados y tratados
- [ ] Sin duplicados (conteo de únicos donde toca)
- [ ] Periodo y zona horaria correctos (intervalo cerrado donde corresponde)
- [ ] Filtros realmente aplicados
- [ ] Denominador correcto (en tasas/promedios)
- [ ] Sesgo de supervivencia / datos que faltan considerado
- [ ] Coherente con lo que ya se sabe

**Notas de validación:** `[OBLIGATORIO]`
_Ej.: "Excluidos 12 pedidos con fecha nula. Comprobado que el filtro de canal recorta (sin él salían 9.400). Mayo en curso: solo hasta el día 31, mes completo."_

## 6. Interpretación de negocio `[OBLIGATORIO]`

> Qué responde el dato, en lenguaje llano y listo para repetir ante el cliente.

- **Qué responde:** `[OBLIGATORIO]`
- **Qué NO responde:** `[OBLIGATORIO]` _Ej.: "Cuenta clientes, no ingresos; no dice si volvieron a comprar."_

## 7. Limitaciones `[OBLIGATORIO]`

> Lo que el resultado no cubre o donde hay que tener cuidado.

_Ej.: "Excluye el canal de tiendas físicas. Marzo tuvo una incidencia de registro que pudo perder algunos altas."_

## 8. Supuestos `[OBLIGATORIO]`

> Lo que se dio por hecho para poder calcular. Hacerlos explícitos evita malentendidos.

_Ej.: "Se asume que 'cliente nuevo' = primer pedido pagado. Importes en euros con IVA. 'Online' = canales web y app."_

## 9. ¿Guardado en Metabase? `[OPCIONAL]`

- **Pregunta guardada con `create_question`:** `[OPCIONAL]` (nombre y colección)
- **Por qué se guardó (o por qué no):** `[OPCIONAL]`

## 10. Siguiente paso `[OBLIGATORIO]`

> Qué hacer a continuación.

- [ ] La pregunta queda cerrada.
- [ ] Apareció una **anomalía** → encadenar con `investigacion-de-causas`.
- [ ] Hay que **comunicarlo** → `storytelling-de-datos` / `informe-ejecutivo`.
- [ ] Quedan **preguntas para el cliente** (lo que ni Claude ni el consultor pueden responder aún):
  - `[OPCIONAL]`
</content>
