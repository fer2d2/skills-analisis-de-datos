---
name: informe-ejecutivo
description: Cuando dirección necesite una decisión a partir de un análisis, genera un resumen ejecutivo de una página con la conclusión arriba (BLUF), hallazgos accionables e impacto cuantificado en negocio.
---

# Informe ejecutivo

Convierte un análisis en un documento orientado a la decisión para dirección. No es un informe técnico abreviado: es una página que pone la conclusión y la recomendación arriba del todo, justifica cada cifra con su "¿y qué?" y termina con próximos pasos claros (quién, qué, cuándo).

La pregunta que gobierna todo el documento es: **"¿Qué quiero que esta persona decida o haga después de leerlo?"** Si una frase no ayuda a esa decisión, sobra.

## Cuándo usarla

Úsala cuando:

- Tienes un análisis terminado y necesitas que **dirección, un comité o un cliente decida algo** con él (aprobar una inversión, parar una iniciativa, cambiar de rumbo).
- El destinatario **lee poco y dispone de poco tiempo**: necesita el mensaje en 30 segundos y el detalle solo si lo pide.
- Quieres un **artefacto reutilizable**: un documento que se reenvía, se lleva a una reunión o se adjunta a una decisión.

No la uses para:

- **Contar una historia con datos paso a paso** para convencer o alinear a una audiencia más amplia. Eso es `storytelling-de-datos` (formato hermano, más narrativo y visual).
- **Documentar la metodología o el análisis técnico** completo. Eso vive en `analisis-guiado-metabase` o `investigacion-de-causas`, y se enlaza desde el anexo.
- Un correo informativo sin decisión asociada. Si no hay decisión, probablemente no necesitas un informe ejecutivo.

## Proceso

1. **Confirmar audiencia, decisión y formato.** Antes de escribir, ten claro para quién es (¿CEO, comité de dirección, cliente, responsable de área?), **qué decisión habilita** el informe y qué longitud/formato espera (¿una página?, ¿correo?, ¿slide?). Si falta contexto, usa las *Preguntas socráticas clave*. Sin destinatario y sin decisión, el informe no se sostiene.

2. **Destilar el mensaje central en un titular de una frase.** Escribe el titular como si fuera el asunto de un correo que se lee y se entiende sin abrir nada más: una afirmación con sujeto, verbo y consecuencia. No "Análisis de la rotación de clientes", sino *"Perdemos 320.000 € al año por fugas en el primer mes, concentradas en un solo segmento"*. Si no consigues una frase, todavía no tienes el mensaje.

3. **Formular la recomendación principal.** Di **qué se debe hacer**, no solo qué pasa. Una recomendación útil es concreta y accionable: *"Recomendamos lanzar un plan de onboarding para el segmento PYME en Q3"*, no *"Conviene mejorar la retención". La recomendación va inmediatamente debajo del titular, antes de cualquier dato.

4. **Seleccionar 3–5 hallazgos clave, cada uno con su "¿y qué?".** Elige solo los hallazgos que sostienen la recomendación; descarta lo demás por interesante que sea. Cada hallazgo lleva tres cosas separadas: el **hecho** (cifra de respaldo, recuperada de Metabase con `search`/`read_resource`), la **interpretación** (qué significa) y el **"¿y qué?"** (por qué le importa a quien decide). Si una cifra no pasa la prueba del "¿y qué?", fuera.

5. **Cuantificar el impacto en términos de negocio.** Traduce las métricas técnicas al idioma de la dirección: **euros, tiempo, clientes, riesgo**. No "la tasa de conversión cae 4 puntos", sino *"esos 4 puntos equivalen a 180.000 € de ingresos no capturados al trimestre"*. Si no puedes cuantificar con precisión, da un rango y marca el supuesto.

6. **Añadir riesgos, limitaciones y supuestos con honestidad.** Di qué podría invalidar la conclusión, qué datos faltan y sobre qué supuestos descansan las cifras (*"asumimos que el patrón de los últimos 6 meses se mantiene"*). La credibilidad de un informe ejecutivo se gana siendo transparente con lo que no se sabe, no escondiéndolo.

7. **Definir próximos pasos (quién/qué/cuándo).** Cierra con acciones concretas en una tabla: responsable, acción y fecha. Sin dueño y sin fecha, una recomendación no se ejecuta. Incluye, si procede, la decisión que se pide explícitamente ("Se solicita aprobación de X antes del DD/MM").

8. **Montar el documento con la conclusión arriba (BLUF) y revisar.** Ordena: titular → recomendación → hallazgos → riesgos → próximos pasos → anexo enlazado a Metabase. Recorta sin piedad hasta que quepa en una página; todo el detalle va al anexo. Pasa la checklist de `references/principios-resumen-ejecutivo.md` antes de enviar.

## Qué necesita la skill (entradas)

- **El análisis de origen**: hallazgos y cifras ya elaborados (típicamente de `analisis-guiado-metabase` o `investigacion-de-causas`).
- **La audiencia**: quién lee y con qué nivel de detalle (técnico, directivo, cliente).
- **La decisión** que el informe debe habilitar.
- **El formato y la longitud** esperados (una página, correo, slide).
- **Acceso a Metabase** para recuperar y enlazar las cifras de respaldo (`search`, `read_resource`).

Si falta cualquiera de los tres primeros, **pregunta antes de redactar** (ver abajo). Si aun así no hay respuesta, aplica degradación elegante: asume el escenario más probable, **declara el supuesto en cabecera** ("Asumo audiencia: comité de dirección; decisión: aprobar inversión") y sigue.

## Preguntas socráticas clave

Plantea 3–5 si falta contexto, antes de escribir una sola línea:

1. **¿Para quién es?** ¿Quién lo lee y qué le importa a esa persona? (no es lo mismo un CFO que un director de operaciones).
2. **¿Qué decisión habilita?** ¿Qué quieres que decida o apruebe después de leerlo?
3. **¿Qué nivel de detalle quiere?** ¿Le basta el titular y la recomendación, o querrá ver hallazgos y anexo?
4. **¿Hay una fecha o un contexto de decisión?** ¿Se lleva a una reunión concreta, hay un plazo?
5. **¿Cuál es el formato y la extensión?** ¿Una página, un correo, una diapositiva?

## Resultado

Un **resumen ejecutivo de una página** (artefacto reutilizable), estructurado con la conclusión arriba (BLUF):

- **Titular** en una frase con el mensaje central.
- **Recomendación** principal, concreta y accionable.
- **3–5 hallazgos clave**, cada uno con su cifra de respaldo y su "¿y qué?", separando hecho / interpretación / recomendación.
- **Impacto cuantificado** en términos de negocio (€, tiempo, clientes).
- **Riesgos, limitaciones y supuestos** explícitos.
- **Próximos pasos** en tabla (quién / qué / cuándo).
- **Anexo opcional** con el detalle, enlazado a las preguntas y dashboards de Metabase que sostienen el informe.

Usa la plantilla de `assets/plantilla-informe-ejecutivo.md` como punto de partida.

## Referencias

- `references/principios-resumen-ejecutivo.md` — BLUF, la prueba del "¿y qué?", separar hecho/interpretación/recomendación, cómo cuantificar impacto, errores frecuentes y checklist antes de enviar.
- `assets/plantilla-informe-ejecutivo.md` — plantilla de salida lista para rellenar.
- Skills relacionadas: `storytelling-de-datos` (versión narrativa para audiencias amplias), `analisis-guiado-metabase` e `investigacion-de-causas` (origen de los hallazgos).
