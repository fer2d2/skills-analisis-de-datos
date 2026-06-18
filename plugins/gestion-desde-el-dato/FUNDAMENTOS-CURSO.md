# Fundamentos: "Gestión desde el dato"

Estas skills no son una colección suelta de trucos: implementan el marco conceptual del curso **"Gestión desde el dato"** de Radmas. Este documento resume las ideas y reglas del curso y dice **qué skill materializa cada una**, para que el equipo vea la trazabilidad entre la formación y la herramienta.

> **Hilo conductor del curso:** *un indicador que no provoca una acción es ruido.* Todo lo demás se deriva de aquí.

---

## La idea central: tener datos ≠ gestionar desde el dato

Gestionar desde el dato es **tomar decisiones basándose en evidencia medible**, no en intuición, jerarquía o costumbre. No elimina el criterio profesional: hace que el dato sea el punto de partida de la conversación, no la opinión de quien habla más alto en la reunión.

> *"Una organización gestiona desde el dato cuando cada responsable puede responder, con números actualizados, a la pregunta: ¿cómo va lo que es importante para mi equipo?"*

Muchas organizaciones se quedan en **tener datos** (un dashboard con 30 gráficos que se abre una vez al trimestre) sin llegar a **gestionar desde el dato** (4 indicadores que el responsable revisa cada lunes y que disparan una acción).

---

## El ciclo: Pregunta → Indicador → Acción → Resultado

El corazón del método. Todo indicador debe poder recorrer este ciclo; si falta un eslabón, el indicador sobra.

```
  ┌─────────────┐
  │ 1. PREGUNTA │  ← ¿Qué necesito saber?
  └──────┬──────┘
         ▼
  ┌──────────────┐
  │ 2. INDICADOR │  ← ¿Qué número me lo dice?
  └──────┬───────┘
         ▼
  ┌──────────────┐
  │  3. ACCIÓN   │  ← ¿Qué hago con lo que veo?
  └──────┬───────┘
         ▼
  ┌──────────────┐
  │ 4. RESULTADO │  ← ¿Ha funcionado? (vuelvo a medir)
  └──────┬───────┘
         └────────→ (vuelve al paso 1)
```

**Regla:** si un indicador no genera acción, no es un indicador útil. Es decoración.

Lo materializan: **`metodo-socratico`** (paso 1), **`objetivos-y-preguntas-clave`** (1→2), **`diseno-de-indicadores`** (2), **`analisis-guiado-metabase`** e **`investigacion-de-causas`** (3), **`rutina-de-gestion`** (3→4).

---

## Mapa curso → skills

| Módulo del curso | Reglas clave | Skill que lo implementa |
|------------------|--------------|--------------------------|
| **1 · ¿Qué es gestionar desde el dato?** | Ciclo Pregunta→Indicador→Acción→Resultado · anti-patrón *Dashboard Cementerio* | `metodo-socratico`, `cuadro-de-mando-metabase` |
| **2 · ¿Por qué importa?** | Intuición vs. evidencia · Balanced Scorecard, OKR, GQM | `objetivos-y-preguntas-clave` |
| **3 · Anatomía de un buen indicador** | **Criterios SMART** · leading vs. lagging · regla de oro (un indicador = una pregunta) · umbrales, tendencias y contexto | `diseno-de-indicadores` |
| **4 · De la pregunta al indicador** | Método **GQM** (Goal → Question → Metric) | `objetivos-y-preguntas-clave` |
| **5 · Diseñar para la acción** | Few (2006) · regla de **5-7 indicadores por vista** · jerarquía visual (semáforos, sparklines, excepciones) · evitar *data vomit* | `cuadro-de-mando-metabase` |
| **6 · Implantar la cultura del dato** | Reunión semanal basada en indicadores · roles (define/mide/actúa) · gobernanza ligera (definiciones comunes, fuente única de verdad) · errores frecuentes | `rutina-de-gestion` |

---

## Las reglas que toda skill aplica

1. **El ciclo manda.** Antes de medir, pregunta. Después de medir, actúa. Si no hay acción posible, no se mide.
2. **SMART para indicadores.** Específico, Medible, Alcanzable, Relevante, Temporal. Un indicador que falla un criterio se reformula o se descarta. → `diseno-de-indicadores`.
3. **GQM para construir indicadores.** Objetivo → Pregunta → Métrica. Si no puedes formular la pregunta intermedia, la métrica no te sirve. → `objetivos-y-preguntas-clave`.
4. **Regla de oro:** un indicador debe contestar **una pregunta concreta**. Métricas "por si acaso" = ruido.
5. **Menos es más:** 5-7 indicadores por vista. Cada widget debe provocar una decisión. → `cuadro-de-mando-metabase`.
6. **Huye del Dashboard Cementerio:** si nadie lo abre salvo para presentar a dirección, falló el diseño.
7. **Gobernanza ligera:** definiciones comunes y una única fuente de verdad por indicador. → `rutina-de-gestion`, ficha de indicador.

---

## Frameworks de referencia (Módulo 2)

- **Balanced Scorecard** (Kaplan & Norton, 1992) — mide en cuatro perspectivas: Financiera, Cliente, Procesos internos, Aprendizaje y crecimiento. *Si solo mides dinero, llegas tarde.* Útil para definir las áreas estratégicas a medir.
- **OKR** (Doerr, 1999) — conecta un objetivo cualitativo con resultados clave medibles. Fuerza a preguntarse *"¿cómo sabré que he tenido éxito?"* antes de empezar. Útil para objetivos trimestrales por equipo.
- **GQM — Goal, Question, Metric** (Basili, 1984) — el más directo para construir cada indicador concreto: del objetivo a la pregunta, de la pregunta a la métrica.

*No son excluyentes:* Balanced Scorecard para las áreas estratégicas, OKR para los objetivos del trimestre, GQM para diseñar cada indicador.
