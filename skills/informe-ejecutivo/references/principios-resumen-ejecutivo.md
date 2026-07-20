# Principios del resumen ejecutivo

Guía de criterio para escribir un informe que dirección lea, entienda y use para decidir. Léela antes de redactar y úsala como checklist antes de enviar.

---

## 1. BLUF: la conclusión primero (Bottom Line Up Front)

Dirección lee de arriba abajo y para de leer en cuanto tiene lo que necesita. Por eso **la conclusión y la recomendación van en las primeras tres líneas**, no al final.

El orden correcto es al revés del informe académico:

```
Titular (el mensaje)  →  Recomendación  →  Pruebas (hallazgos)  →  Detalle (anexo)
```

No:

```
Contexto  →  Metodología  →  Análisis  →  ...  →  Conclusión (enterrada en la página 4)
```

**Prueba rápida:** si alguien lee solo la primera frase y el primer punto, ¿sabe qué pasa y qué debe hacer? Si no, no es BLUF.

**Ejemplo.**
- Enterrado: *"Tras analizar los datos de los últimos 12 meses y cruzar varias fuentes, hemos observado patrones que sugieren oportunidades de mejora en la retención..."*
- BLUF: *"Recomendamos invertir 50.000 € en onboarding para PYMES: recuperaría 320.000 € anuales que hoy perdemos por fugas en el primer mes."*

---

## 2. La prueba del "¿y qué?"

Cada dato del informe debe responder a la pregunta que se hace quien decide: **"¿y eso por qué me importa?"**. Si una cifra no tiene respuesta, sobra.

Una cifra sola es un hecho mudo. Su "¿y qué?" la convierte en algo que mueve una decisión.

| Cifra (hecho) | "¿Y qué?" (por qué importa) |
|---|---|
| "El churn del mes 1 es del 18%." | "Es triple que el del resto de meses: la fuga está concentrada al principio, donde sí podemos actuar." |
| "El segmento PYME pesa el 22% de clientes." | "Pero genera el 41% de los ingresos: perderlo duele el doble." |
| "El tiempo de respuesta subió a 3 días." | "Por encima de 2 días la renovación cae un 15%: estamos quemando contratos en soporte." |

**Regla:** si después de escribir una cifra no consigues completar la frase "...lo que significa que deberíamos...", esa cifra no va en el cuerpo del informe (como mucho, al anexo).

---

## 3. Separar hecho, interpretación y recomendación

El error más corrosivo para la credibilidad es **mezclar los tres niveles** y presentar una opinión como si fuera un dato. Mantenlos visiblemente separados.

- **Hecho:** lo que dicen los datos, verificable. *"Las ventas del segmento PYME cayeron un 12% en Q2."*
- **Interpretación:** qué crees que significa. *"La caída coincide con el cambio de precios de abril; probablemente es la causa."*
- **Recomendación:** qué propones hacer. *"Recomendamos revertir el alza para PYMES y medir el efecto durante 60 días."*

Quien decide tiene derecho a aceptar tu hecho pero discrepar de tu interpretación, o aceptar la interpretación pero elegir otra acción. Si los fundes en una sola frase, le quitas esa capacidad y el informe se vuelve sospechoso.

**Señal de alarma:** palabras como "obviamente", "claramente", "es evidente que" suelen tapar una interpretación disfrazada de hecho.

---

## 4. Cuantificar el impacto en términos de negocio

Dirección piensa en **euros, tiempo, clientes y riesgo**, no en métricas técnicas. Traduce siempre.

| No digas (técnico) | Di (negocio) |
|---|---|
| "La conversión cae 4 puntos." | "Esos 4 puntos son 180.000 € de ingresos no capturados al trimestre." |
| "El CTR del email bajó al 1,2%." | "Llegamos a 6.000 clientes menos al mes con la misma inversión." |
| "El p95 de latencia es de 4s." | "1 de cada 20 usuarios espera 4 segundos; ahí perdemos ~8% de carritos." |
| "La cohorte tiene baja retención." | "De cada 100 clientes nuevos, 18 se van antes de pagar la segunda factura." |

**Cómo cuantificar cuando no tienes el dato exacto:**

1. **Usa un rango y márcalo:** *"entre 150.000 € y 200.000 € anuales (estimación; ver supuesto A)"*.
2. **Haz explícito el cálculo en el anexo:** clientes afectados × valor medio × frecuencia.
3. **Si de verdad no se puede cuantificar, dilo:** *"No tenemos el dato de ingresos por segmento; el impacto es cualitativo"*. Es más creíble que un número inventado.

---

## 5. Errores frecuentes

**El informe técnico disfrazado.** Coger el análisis y recortarlo. Resultado: jerga, metodología y métricas técnicas, sin recomendación. *Antídoto:* reescribe desde la decisión, no desde el análisis. Pregúntate "¿qué quiero que decida?" y construye hacia atrás.

**Enterrar la conclusión.** Empezar por el contexto y dejar el mensaje para el final. *Antídoto:* aplica BLUF; mueve la última frase al principio.

**Exceso de detalle.** Meter todo lo que descubriste "porque costó trabajo". *Antídoto:* todo lo que no sostiene la recomendación va al anexo o se borra. Una página en el cuerpo.

**Recomendaciones vagas.** "Habría que mejorar", "convendría revisar", "se recomienda optimizar". No son accionables. *Antídoto:* cada recomendación con verbo concreto, responsable y plazo. *"Lanzar X en Q3, responsable Operaciones."*

**Cifras sin "¿y qué?".** Tablas y porcentajes que el lector no sabe por qué le enseñas. *Antídoto:* la prueba del "¿y qué?" para cada número.

**Falsa precisión.** "Ahorraremos 187.432,17 €" cuando es una estimación gruesa. *Antídoto:* redondea y da rango; la precisión espuria destruye confianza.

**Esconder los riesgos.** Vender solo la cara buena. *Antídoto:* una sección honesta de riesgos y supuestos hace el informe más creíble, no menos.

---

## 6. Adaptar el tono a la audiencia

- **CEO / comité de dirección:** máxima brevedad, foco en estrategia, riesgo y retorno. Una página o menos.
- **Director de área (operaciones, marketing):** algo más de detalle operativo, hallazgos con palancas concretas.
- **Cliente externo:** cuidado con la jerga interna; más contexto, tono institucional.
- **Perfil financiero (CFO):** todo en € y con supuestos de cálculo accesibles en el anexo.

---

## 7. Checklist antes de enviar

Antes de dar por terminado el informe, comprueba:

- [ ] **¿La primera frase es el mensaje?** Se entiende sin leer nada más (BLUF).
- [ ] **¿Hay una recomendación clara** y accionable arriba, con verbo concreto?
- [ ] **¿Cada hallazgo pasa la prueba del "¿y qué?"** Si una cifra no, fuera del cuerpo.
- [ ] **¿Están separados** hecho, interpretación y recomendación?
- [ ] **¿El impacto está en € / tiempo / clientes**, no en métricas técnicas?
- [ ] **¿Cabe en una página?** El detalle está en el anexo.
- [ ] **¿Hay riesgos, limitaciones y supuestos** explícitos y honestos?
- [ ] **¿Los próximos pasos tienen** quién, qué y cuándo?
- [ ] **¿El anexo enlaza** a las preguntas/dashboards de Metabase que sostienen las cifras?
- [ ] **¿Cero jerga técnica** que la audiencia no use a diario?
- [ ] **¿El tono encaja** con quien lo va a leer?
