# TC-127 — Doble clic en "Registrar pago"

| Campo | Valor |
|---|---|
| Historia | HU-015 |
| Riesgo | R-02 (P1) |
| Técnica | CONC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:33 |
| Duración | 0.16 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** Rosa envía dos veces el mismo pago con la clave "p-77"
- **Resultado esperado:** ambas respuestas devuelven el mismo pago; el pedido tiene un solo pago "Por validar"

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Ambas respuestas devuelven el mismo pago | ✅ Cumple | [1, 1] |
| 2 | El pedido tiene un solo pago "Por validar" | ✅ Cumple | 1 |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (2 Taza blanca; total S/ 44.00)

**1. Rosa (clienta) → `POST /api/pedidos/BLZ-2026-000001/pagos` → 201**

Cabeceras: `Idempotency-Key: p-77`

Petición:
```json
{
 "tipo": "total",
 "medio": "Yape",
 "operacion": "YP77001122",
 "comprobante_id": 2
}
```
Respuesta:
```json
{
 "id": 1,
 "tipo": "total",
 "medio": "Yape",
 "operacion": "YP77001122",
 "monto": "44.00",
 "estado": "Por validar",
 "pedido": {
  "codigo": "BLZ-2026-000001",
  "estado": "Pago por validar",
  "version": 2
 }
}
```

**2. Rosa (clienta) → `POST /api/pedidos/BLZ-2026-000001/pagos` → 201**

Cabeceras: `Idempotency-Key: p-77`

Petición:
```json
{
 "tipo": "total",
 "medio": "Yape",
 "operacion": "YP77001122",
 "comprobante_id": 2
}
```
Respuesta:
```json
{
 "id": 1,
 "tipo": "total",
 "medio": "Yape",
 "operacion": "YP77001122",
 "monto": "44.00",
 "estado": "Por validar",
 "pedido": {
  "codigo": "BLZ-2026-000001",
  "estado": "Pago por validar",
  "version": 2
 }
}
```

**3. Rosa (clienta) → `GET /api/pedidos/BLZ-2026-000001` → 200**

Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "Pago por validar",
 "estado_codigo": "PAGO_POR_VALIDAR",
 "version": 2,
 "fecha": "19/12/2026 09:00",
 "modalidad": "recojo",
 "distrito": null,
 "direccion": null,
 "referencia": null,
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "subtotal": "44.00",
 "descuento": "0.00",
 "delivery": "0.00",
 "total": "44.00",
 "unidades": 2,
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
   "cantidad": 2,
   "precio_base": "22.00",
   "descuento_pct": 0,
   "unitario": "22.00",
   "total": "44.00",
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
   "operacion": "YP77001122",
   "monto": "44.00",
   "estado": "Por validar",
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
   "comentario": "Yape 44.00"
  }
 ]
}
```
