# Árbol de métricas

> Plantilla de salida de la skill `arbol-de-metricas`. Rellena cada bloque. Lo que no se sepa va a "Supuestos y preguntas pendientes", no se inventa.
> Convención: `[OBLIGATORIO]` debe quedar resuelto antes de entregar; `[OPCIONAL]` enriquece pero no bloquea.

---

**Cliente / proyecto:** [nombre]
**Fecha:** [fecha]
**Consultor:** [nombre]
**Periodo analizado:** [p. ej. mayo 2026]

## 1. Métrica raíz

> El número que estamos explicando, con su definición exacta (la de `diseno-de-indicadores`).

- **Nombre:** [OBLIGATORIO — p. ej. "Ingresos del mes"]
- **Definición:** [OBLIGATORIO — qué incluye, qué excluye, en qué periodo]
- **Valor real (Metabase):** [OBLIGATORIO si hay dato — si no, "[sin dato]"]
- **Tipo de descomposición principal:** [OBLIGATORIO — multiplicativa / aditiva / mixta]

## 2. El árbol

> Dibujado en texto con indentación. Marca cada nivel con `[×]` o `[+/−]` según cómo se combine con sus hermanos. Pon el valor real de Metabase junto a cada nodo donde exista; donde no, "[sin dato]". Las hojas accionables se señalan con `← palanca: [quién]`.

```
[OBLIGATORIO]

MÉTRICA RAÍZ = [valor]
│
├── Driver de primer nivel A = [valor]          [× o +/−]
│   ├── ... = [valor]
│   └── Palanca = [valor]                        ← palanca: [equipo dueño]
│
├── Driver de primer nivel B = [valor]          [× o +/−]
│   └── Palanca = [valor]                        ← palanca: [equipo dueño]
│
└── Driver de primer nivel C = [valor]          [× o +/−]
    └── Palanca = [valor]                        ← palanca: [equipo dueño]
```

**Comprobación aritmética:** [OBLIGATORIO — escribe la cuenta que demuestra que los hijos reconstruyen la raíz, p. ej. "8.000 × 1,2 × 50 € = 480.000 € ✅". Si no cuadra, explica por qué y qué falta.]

## 3. Tabla de palancas

> Cada hoja accionable del árbol. La sensibilidad es el efecto sobre la raíz de mejorar la palanca (orientativo); el esfuerzo, cuán difícil es moverla de verdad.

| Palanca | Nivel (1º / 2º / hoja) | Accionable (sí/no) | Accionable por | Sensibilidad estimada | Esfuerzo de mover |
|---------|------------------------|--------------------|----------------|-----------------------|-------------------|
| [OBLIGATORIO] | | | | p. ej. "+10% → +10% raíz" | alto/medio/bajo |
| | | | | | |
| | | | | | |

## 4. Dónde conviene actuar (recomendación)

> Síntesis para negocio, no diagrama mudo. ¿Qué palancas mueven más y el cliente controla? ¿Cuáles mueven mucho pero no dependen de él? ¿Cuáles son marginales?

[OBLIGATORIO]

- Palancas prioritarias (mucho efecto + las controla el cliente): [...]
- Palancas de mucho efecto pero fuera de su control (mercado/terceros): [...]
- Palancas marginales (no perder tiempo): [...]

## 5. Supuestos y preguntas pendientes

> Nodos sin dato, dueños por confirmar, sensibilidades por afinar, descomposiciones por validar con el cliente. Marca cada uno ✅ confirmado o ⚠️ por verificar.

- [ ] [supuesto / pregunta] — ⚠️ por verificar
- [ ] [nodo sin dato en Metabase] — pendiente de localizar la tabla

## 6. Pregunta de validación al cliente

> La frase con la que devuelves el árbol.

"Esto es de qué depende vuestro [métrica raíz] y dónde veo que podéis actuar. ¿Reconocéis estas palancas como vuestras? ¿Falta alguna o hay alguna que no controléis?"

## 7. Siguiente paso recomendado [OPCIONAL]

[ ] `cuadro-de-mando-metabase` (llevar las palancas clave a un dashboard) · [ ] `investigacion-de-causas` (entender por qué se movió una palanca) · [ ] otra: ___
