# TC-067 — Proporción dentro del área [ancho=1600, alto=800]

| Campo | Valor |
|---|---|
| Historia | HU-009 |
| Riesgo | R-11 (P3) |
| Técnica | EP |
| Tipo de ejecución | UI |
| Fecha de ejecución | 19/12/2026 14:49:20 |
| Duración | 0.81 s |
| **Estado** | **FAILED** |

## Diseño del caso

- **Precondición:** un área de impresión de 800 × 400 px en pantalla
- **Pasos:** Rosa sube una imagen de 1600 × 800 px
- **Resultado esperado:** la imagen se muestra a 800 × 400 px sin deformarse

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | El área de impresión mide 800 × 400 px en pantalla | ❌ No cumple | 798 × 400 |
| 2 | La imagen de 1600 × 800 px se muestra a 800 × 400 px sin deformarse | ❌ No cumple | 798 × 399 px |

## Registro de ejecución


## Capturas

![proporcion_1600x800.png](proporcion_1600x800.png)
