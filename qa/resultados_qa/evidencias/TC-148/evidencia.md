# TC-148 — Fronteras del comentario y de las observaciones [previas=3, largo=50]

| Campo | Valor |
|---|---|
| Historia | HU-018 |
| Riesgo | R-04 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:39 |
| Duración | 0.36 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** el pedido en "Diseño en revisión" con 3 observaciones anteriores
- **Pasos:** la administradora lo observa con un comentario de 50 caracteres
- **Resultado esperado:** responde 409 LIMITE_OBSERVACIONES

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 409 LIMITE_OBSERVACIONES | ✅ Cumple | 409 LIMITE_OBSERVACIONES |

**Notas:** Comentario de 50 caracteres

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 237.60)
- 🔧 *Preparación:* Pago total registrado para BLZ-2026-000001 (S/ 237.60)
- 🔧 *Preparación:* Administradora validó el pago total de BLZ-2026-000001
- 🔧 *Preparación:* Administradora: observar en BLZ-2026-000001
- 🔧 *Preparación:* Cliente corrigió el diseño de BLZ-2026-000001
- 🔧 *Preparación:* Administradora: observar en BLZ-2026-000001
- 🔧 *Preparación:* Cliente corrigió el diseño de BLZ-2026-000001
- 🔧 *Preparación:* Administradora: observar en BLZ-2026-000001
- 🔧 *Preparación:* Cliente corrigió el diseño de BLZ-2026-000001
- 🔧 *Preparación:* El pedido tiene 3 observaciones anteriores

**1. Administradora → `POST /api/admin/pedidos/BLZ-2026-000001/observar` → 409**


Petición:
```json
{
 "comentario": "El logo se ve pixelado El logo se ve pixelado El l",
 "version": 9
}
```
Respuesta:
```json
{
 "codigo": "LIMITE_OBSERVACIONES",
 "mensaje": "Ya se observó 3 veces; ahora solo puedes aprobar o rechazar."
}
```
