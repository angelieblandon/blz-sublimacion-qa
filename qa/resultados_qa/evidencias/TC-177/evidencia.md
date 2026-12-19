# TC-177 — Filtrar los pedidos por validar

| Campo | Valor |
|---|---|
| Historia | HU-023 |
| Riesgo | R-10 (P3) |
| Técnica | EP |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:53:12 |
| Duración | 0.16 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** 3 pedidos en "Pago por validar" y 5 en otros estados
- **Pasos:** la administradora filtra por "Pago por validar"
- **Resultado esperado:** ve 3 pedidos, el más reciente primero; el resumen muestra 8 pedidos en total, repartidos por estado

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Ve 3 pedidos, el más reciente primero | ✅ Cumple | ["12/12/2026 10:00", "11/12/2026 10:00", "10/12/2026 10:00"] |
| 2 | El resumen muestra 8 pedidos en total, repartidos por estado | ✅ Cumple | {"Pendiente de pago": 1, "Pago por validar": 3, "Diseño en revisión": 1, "Diseño observado": 0, "En producción": 1, "Listo para entrega": 0, "Entregado": 1, "Cancelado": 1} |

## Registro de ejecución

- 🔧 *Preparación:* 1 pedido(s) sembrado(s) en PAGO_POR_VALIDAR el 2026-12-10T10:00:00
- 🔧 *Preparación:* 1 pedido(s) sembrado(s) en PAGO_POR_VALIDAR el 2026-12-11T10:00:00
- 🔧 *Preparación:* 1 pedido(s) sembrado(s) en PAGO_POR_VALIDAR el 2026-12-12T10:00:00
- 🔧 *Preparación:* 1 pedido(s) sembrado(s) en PENDIENTE_PAGO
- 🔧 *Preparación:* 1 pedido(s) sembrado(s) en EN_PRODUCCION
- 🔧 *Preparación:* 1 pedido(s) sembrado(s) en ENTREGADO
- 🔧 *Preparación:* 1 pedido(s) sembrado(s) en CANCELADO
- 🔧 *Preparación:* 1 pedido(s) sembrado(s) en DISENO_EN_REVISION

**1. Administradora → `GET /api/admin/pedidos?estado=Pago por validar` → 200**

Respuesta:
```json
{
 "pedidos": [
  {
   "codigo": "BLZ-2026-000003",
   "fecha": "12/12/2026 10:00",
   "cliente": "Rosa Díaz Quispe",
   "total": "22.00",
   "estado": "Pago por validar"
  },
  {
   "codigo": "BLZ-2026-000002",
   "fecha": "11/12/2026 10:00",
   "cliente": "Rosa Díaz Quispe",
   "total": "22.00",
   "estado": "Pago por validar"
  },
  {
   "codigo": "BLZ-2026-000001",
   "fecha": "10/12/2026 10:00",
   "cliente": "Rosa Díaz Quispe",
   "total": "22.00",
   "estado": "Pago por validar"
  }
 ],
 "pagina": 1,
 "total": 3
}
```

**2. Administradora → `GET /api/admin/resumen` → 200**

Respuesta:
```json
{
 "total": 8,
 "por_estado": {
  "Pendiente de pago": 1,
  "Pago por validar": 3,
  "Diseño en revisión": 1,
  "Diseño observado": 0,
  "En producción": 1,
  "Listo para entrega": 0,
  "Entregado": 1,
  "Cancelado": 1
 },
 "pagos_por_validar": 0,
 "disenos_por_revisar": 1,
 "alertas_stock": 0
}
```
