# TC-146 — Fronteras del comentario y de las observaciones [previas=0, largo=501]

| Campo | Valor |
|---|---|
| Historia | HU-018 |
| Riesgo | R-04 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:39 |
| Duración | 0.20 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** el pedido en "Diseño en revisión" con 0 observaciones anteriores
- **Pasos:** la administradora lo observa con un comentario de 501 caracteres
- **Resultado esperado:** responde 422 COMENTARIO_INVALIDO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 422 COMENTARIO_INVALIDO | ✅ Cumple | 422 COMENTARIO_INVALIDO |

**Notas:** Comentario de 501 caracteres

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 237.60)
- 🔧 *Preparación:* Pago total registrado para BLZ-2026-000001 (S/ 237.60)
- 🔧 *Preparación:* Administradora validó el pago total de BLZ-2026-000001
- 🔧 *Preparación:* El pedido tiene 0 observaciones anteriores

**1. Administradora → `POST /api/admin/pedidos/BLZ-2026-000001/observar` → 422**


Petición:
```json
{
 "comentario": "El logo se ve pixelado El logo se ve pixelado El logo se ve pixelado El logo se ve pixelado El logo se ve pixelado El logo se ve pixelado El logo se ve pixelado El logo se ve pixelado El logo se ve pixelado El logo se ve pixelado El logo se ve pixelado El logo se ve pixelado El logo se ve pixelado El logo se ve pixelado El logo se ve pixelado El logo se ve pixelado El logo se ve pixelado El logo se ve pixelado El logo se ve pixelado El logo se ve pixelado El logo se ve pixelado El logo se ve pixe",
 "version": 3
}
```
Respuesta:
```json
{
 "codigo": "COMENTARIO_INVALIDO",
 "mensaje": "El comentario debe tener de 10 a 500 caracteres.",
 "campo": "comentario"
}
```
