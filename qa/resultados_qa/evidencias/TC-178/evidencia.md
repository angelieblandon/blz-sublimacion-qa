# TC-178 — Fronteras del rango de fechas [fecha=30/11/2026 23:59:59]

| Campo | Valor |
|---|---|
| Historia | HU-023 |
| Riesgo | R-10 (P3) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:53:12 |
| Duración | 0.14 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** un pedido confirmado el 30/11/2026 23:59:59 hora de Lima
- **Pasos:** la administradora filtra del 01/12/2026 al 15/12/2026
- **Resultado esperado:** el pedido no aparece

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | El pedido no aparece | ✅ Cumple | aparece=False |

## Registro de ejecución

- 🔧 *Preparación:* 1 pedido(s) sembrado(s) en EN_PRODUCCION el 2026-11-30T23:59:59

**1. Administradora → `GET /api/admin/pedidos?desde=01/12/2026&hasta=15/12/2026` → 200**

Respuesta:
```json
{
 "pedidos": [],
 "pagina": 1,
 "total": 0,
 "mensaje": "No hay pedidos con estos filtros"
}
```
