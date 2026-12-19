# TC-203 — Respaldo diario con retención de 7 días (RNF-013)

| Campo | Valor |
|---|---|
| Historia | TRANSVERSAL |
| Riesgo | R-12 (P3) |
| Técnica | Procedimiento |
| Tipo de ejecución | NS |
| Fecha de ejecución | 19/12/2026 14:53:12 |
| Duración | 0.00 s |
| **Estado** | **BLOCKED** |

## Diseño del caso

- **Precondición:** Entorno de producción
- **Pasos:** Se restaura el respaldo del día anterior
- **Resultado esperado:** Datos y archivos recuperados

## Motivo del bloqueo

No existe un entorno de producción con respaldos programados; la restauración se verifica al publicar.

