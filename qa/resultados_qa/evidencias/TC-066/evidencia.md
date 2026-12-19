# TC-066 — Vista previa de una taza

| Campo | Valor |
|---|---|
| Historia | HU-009 |
| Riesgo | R-11 (P3) |
| Técnica | EP |
| Tipo de ejecución | UI |
| Fecha de ejecución | 19/12/2026 14:53:13 |
| Duración | 0.89 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Rosa subió "logo_cumple.png" de 2000 × 1500 px para una taza blanca
- **Pasos:** escribe "Feliz cumple, Ana"
- **Resultado esperado:** la vista previa muestra el diseño dentro del área de impresión y el texto centrado debajo; muestra la nota "Vista previa referencial; los colores pueden variar ligeramente"

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | El diseño se muestra dentro del área de impresión | ✅ Cumple | imagen 475 × 356 px dentro de un área de 800 × 400 px |
| 2 | El texto aparece debajo del diseño y centrado | ✅ Cumple | Feliz cumple, Ana |
| 3 | Muestra la nota "Vista previa referencial; los colores pueden variar ligeramente" | ✅ Cumple | Vista previa referencial; los colores pueden variar ligeramente |

## Registro de ejecución

- 🔧 *Preparación:* Navegador 1280 × 900 en la página de la taza blanca

## Capturas

![vista_previa_taza.png](vista_previa_taza.png)
