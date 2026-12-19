# TC-068 — Proporción dentro del área [ancho=3000, alto=1500]

| Campo | Valor |
|---|---|
| Historia | HU-009 |
| Riesgo | R-11 (P3) |
| Técnica | EP |
| Tipo de ejecución | UI |
| Fecha de ejecución | 19/12/2026 14:49:21 |
| Duración | 0.90 s |
| **Estado** | **FAILED** |

## Diseño del caso

- **Precondición:** un área de impresión de 800 × 400 px en pantalla
- **Pasos:** Rosa sube una imagen de 3000 × 1500 px
- **Resultado esperado:** la imagen se muestra a 800 × 400 px sin deformarse

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | El área de impresión mide 800 × 400 px en pantalla | ❌ No cumple | 798 × 400 |
| 2 | La imagen de 3000 × 1500 px se muestra a 800 × 400 px sin deformarse | ❌ No cumple | 798 × 399 px |

## Registro de ejecución


## Capturas

![proporcion_3000x1500.png](proporcion_3000x1500.png)
