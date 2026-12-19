# TC-109 — Cancelar un pedido sin pagar

| Campo | Valor |
|---|---|
| Historia | HU-014 |
| Riesgo | R-04 (P1) |
| Técnica | EP |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:36 |
| Duración | 0.18 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** el pedido "BLZ-2026-000001" de Rosa en "Pendiente de pago" con 12 tazas blancas
- **Pasos:** Rosa lo cancela con el motivo "Ya no lo necesito"
- **Resultado esperado:** responde 200 y el pedido queda "Cancelado" con reembolso "No aplica"; el stock de "Taza blanca 11 oz" aumenta en 12

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 200 y el pedido queda "Cancelado" con reembolso "No aplica" | ✅ Cumple | 200 Cancelado No aplica |
| 2 | El stock de "Taza blanca 11 oz" aumenta en 12 | ✅ Cumple | 88 → 100 |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 237.60)

**1. Rosa (clienta) → `POST /api/pedidos/BLZ-2026-000001/cancelar` → 200**


Petición:
```json
{
 "motivo": "Ya no lo necesito"
}
```
Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "Cancelado",
 "estado_codigo": "CANCELADO",
 "version": 2,
 "fecha": "19/12/2026 09:00",
 "modalidad": "recojo",
 "distrito": null,
 "direccion": null,
 "referencia": null,
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "subtotal": "237.60",
 "descuento": "26.40",
 "delivery": "0.00",
 "total": "237.60",
 "unidades": 12,
 "fecha_estimada": "23/12/2026",
 "observaciones": 0,
 "reembolso": "No aplica",
 "saldo_pendiente": "0.00",
 "saldo_pagado": false,
 "entregado_en": null,
 "lineas": [
  {
   "id": 1,
   "descripcion": "Taza blanca 11 oz",
   "cantidad": 12,
   "precio_base": "22.00",
   "descuento_pct": 10,
   "unitario": "19.80",
   "total": "237.60",
   "archivo_id": 1,
   "texto": "",
   "version_diseno": 1
  }
 ],
 "pagos": [],
 "eventos": [
  {
   "id": 1,
   "fecha": "19/12/2026 09:00",
   "usuario": "Rosa Díaz Quispe",
   "desde": null,
   "hacia": "Pendiente de pago",
   "accion": "Pedido confirmado",
   "comentario": null
  },
  {
   "id": 2,
   "fecha": "19/12/2026 09:00",
   "usuario": "Rosa Díaz Quispe",
   "desde": "Pendiente de pago",
   "hacia": "Cancelado",
   "accion": "Pedido cancelado",
   "comentario": "Ya no lo necesito"
  }
 ]
}
```
