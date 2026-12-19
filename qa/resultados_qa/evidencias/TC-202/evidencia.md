# TC-202 — Compatibilidad con Safari, Edge y Firefox (RNF-010)

| Campo | Valor |
|---|---|
| Historia | TRANSVERSAL |
| Riesgo | R-12 (P3) |
| Técnica | Inspección |
| Tipo de ejecución | NS |
| Fecha de ejecución | 19/12/2026 14:53:12 |
| Duración | 0.00 s |
| **Estado** | **BLOCKED** |

## Diseño del caso

- **Precondición:** Dos últimas versiones de cada navegador
- **Pasos:** Se repite el flujo E2E de pago total
- **Resultado esperado:** Mismo resultado en todos los navegadores

## Motivo del bloqueo

El entorno de ejecución solo tiene Chromium; Safari, Edge y Firefox requieren una granja de navegadores o equipos reales.

