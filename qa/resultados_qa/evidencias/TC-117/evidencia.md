# TC-117 — Cancelación simultánea a la aprobación del diseño

| Campo | Valor |
|---|---|
| Historia | HU-014 |
| Riesgo | R-04 (P1) |
| Técnica | CONC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:38 |
| Duración | 0.20 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** el pedido de Rosa en "Diseño en revisión" con version 4
- **Pasos:** Rosa cancela y la administradora aprueba el diseño, ambas con version 4
- **Resultado esperado:** solo una acción prospera; la otra recibe 409 ESTADO_CAMBIO con el estado actual del pedido

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Solo una acción prospera (200 y 409) | ✅ Cumple | [200, 409] |
| 2 | La otra recibe 409 ESTADO_CAMBIO con el estado actual | ✅ Cumple | {"codigo": "ESTADO_CAMBIO", "mensaje": "El pedido cambió. Recarga para ver su estado actual.", "estado_actual": "En producción", "version_actual": 4} |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 237.60)
- 🔧 *Preparación:* Pago total registrado para BLZ-2026-000001 (S/ 237.60)
- 🔧 *Preparación:* Administradora validó el pago total de BLZ-2026-000001
- 🔧 *Preparación:* Pedido BLZ-2026-000001 en "Diseño en revisión" con version 3

**1. Administradora → `POST /api/admin/pedidos/BLZ-2026-000001/aprobar` → 200**


Petición:
```json
{
 "version": 3
}
```
Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "En producción",
 "estado_codigo": "EN_PRODUCCION",
 "version": 4,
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
 "pagos": [
  {
   "id": 1,
   "tipo": "total",
   "medio": "Yape",
   "operacion": "YP547060032",
   "monto": "237.60",
   "estado": "Validado",
   "motivo_rechazo": null,
   "comprobante_id": 2,
   "fecha": "19/12/2026 09:00"
  }
 ],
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
   "hacia": "Pago por validar",
   "accion": "Pago registrado (total)",
   "comentario": "Yape 237.60"
  },
  {
   "id": 3,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
   "desde": "Pago por validar",
   "hacia": "Diseño en revisión",
   "accion": "Pago validado (total)",
   "comentario": "S/ 237.60"
  },
  {
   "id": 4,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
   "desde": "Diseño en revisión",
   "hacia": "En
… (recortado, 1962 caracteres)
```

**2. Rosa (clienta) → `POST /api/pedidos/BLZ-2026-000001/cancelar` → 409**


Petición:
```json
{
 "motivo": "Ya no lo necesito",
 "version": 3
}
```
Respuesta:
```json
{
 "codigo": "ESTADO_CAMBIO",
 "mensaje": "El pedido cambió. Recarga para ver su estado actual.",
 "estado_actual": "En producción",
 "version_actual": 4
}
```
