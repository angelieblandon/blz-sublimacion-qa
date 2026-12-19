# TC-071 — Cambios rápidos de variante

| Campo | Valor |
|---|---|
| Historia | HU-009 |
| Riesgo | R-11 (P3) |
| Técnica | CONC |
| Tipo de ejecución | UI |
| Fecha de ejecución | 19/12/2026 14:53:18 |
| Duración | 0.75 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** Rosa cambia el color del polo a celeste, luego a rosado y luego a gris claro en menos de 2 s
- **Resultado esperado:** la vista previa final muestra el polo gris claro con su diseño

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | La vista previa final muestra el polo gris claro con su diseño | ✅ Cumple | gris claro — rgb(217, 217, 217) |

## Registro de ejecución

- 🔧 *Preparación:* Tres cambios de color en 0.04 s: celeste → rosado → gris claro

## Capturas

![polo_gris_claro.png](polo_gris_claro.png)
