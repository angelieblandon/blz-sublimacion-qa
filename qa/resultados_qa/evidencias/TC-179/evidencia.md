# TC-179 — Fronteras del rango de fechas [fecha=01/12/2026 00:00:00]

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

- **Precondición:** un pedido confirmado el 01/12/2026 00:00:00 hora de Lima
- **Pasos:** la administradora filtra del 01/12/2026 al 15/12/2026
- **Resultado esperado:** el pedido aparece

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | El pedido aparece | ✅ Cumple | aparece=True |

## Registro de ejecución

- 🔧 *Preparación:* 1 pedido(s) sembrado(s) en EN_PRODUCCION el 2026-12-01T00:00:00

**1. Administradora → `GET /api/admin/pedidos?desde=01/12/2026&hasta=15/12/2026` → 200**

Respuesta:
```json
{
 "pedidos": [
  {
   "codigo": "BLZ-2026-000001",
   "fecha": "01/12/2026 00:00",
   "cliente": "Rosa Díaz Quispe",
   "total": "22.00",
   "estado": "En producción"
  }
 ],
 "pagina": 1,
 "total": 1
}
```
