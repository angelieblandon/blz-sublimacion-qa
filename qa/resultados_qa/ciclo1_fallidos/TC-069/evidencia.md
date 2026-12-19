# TC-069 — Proporción dentro del área [ancho=1500, alto=1500]

| Campo | Valor |
|---|---|
| Historia | HU-009 |
| Riesgo | R-11 (P3) |
| Técnica | EP |
| Tipo de ejecución | UI |
| Fecha de ejecución | 19/12/2026 14:49:22 |
| Duración | 0.91 s |
| **Estado** | **FAILED** |

## Diseño del caso

- **Precondición:** un área de impresión de 800 × 400 px en pantalla
- **Pasos:** Rosa sube una imagen de 1500 × 1500 px
- **Resultado esperado:** la imagen se muestra a 400 × 400 px sin deformarse

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | El área de impresión mide 800 × 400 px en pantalla | ❌ No cumple | 798 × 400 |
| 2 | La imagen de 1500 × 1500 px se muestra a 400 × 400 px sin deformarse | ✅ Cumple | 400 × 400 px |

## Registro de ejecución


## Capturas

![proporcion_1500x1500.png](proporcion_1500x1500.png)
