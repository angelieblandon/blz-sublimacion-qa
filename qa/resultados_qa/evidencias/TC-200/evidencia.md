# TC-200 — Rendimiento con 50 usuarios concurrentes (RNF-008)

| Campo | Valor |
|---|---|
| Historia | TRANSVERSAL |
| Riesgo | R-12 (P3) |
| Técnica | Carga |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:51:10 |
| Duración | 121.59 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Catálogo y 200 pedidos sembrados
- **Pasos:** 50 usuarios simulados recorren catálogo, cotizan y consultan sus pedidos durante 2 min
- **Resultado esperado:** p95 ≤ 3 s en cada operación; 0 errores 5xx

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | catalogo: p95 ≤ 3 s | ✅ Cumple | 27748 peticiones; p50 0.066 s; p95 0.085 s |
| 2 | cotizar: p95 ≤ 3 s | ✅ Cumple | 27748 peticiones; p50 0.081 s; p95 0.102 s |
| 3 | mis_pedidos: p95 ≤ 3 s | ✅ Cumple | 27748 peticiones; p50 0.067 s; p95 0.087 s |
| 4 | 0 errores 5xx | ✅ Cumple | 0 |

## Registro de ejecución

- 🔧 *Preparación:* 200 pedido(s) sembrado(s) en EN_PRODUCCION
- 🔧 *Preparación:* 50 usuarios simulados durante 120 s recorriendo catálogo, cotización y "Mis pedidos" (200 pedidos sembrados)
