# TC-100 — Doble clic y corte de red

| Campo | Valor |
|---|---|
| Historia | HU-012 |
| Riesgo | R-05 (P1) |
| Técnica | CONC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:47 |
| Duración | 0.19 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Rosa confirma con la clave de idempotencia "a1b2c3"
- **Pasos:** la petición se repite dos veces con la misma clave
- **Resultado esperado:** las tres respuestas devuelven el mismo pedido "BLZ-2026-000001"; existe un solo pedido y el stock se descontó una sola vez

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Las tres respuestas devuelven el mismo pedido "BLZ-2026-000001" | ✅ Cumple | ["BLZ-2026-000001", "BLZ-2026-000001", "BLZ-2026-000001"] |
| 2 | Existe un solo pedido y el stock se descontó una sola vez (100 → 88) | ✅ Cumple | pedidos 1; stock 88 |

## Registro de ejecución


**1. Rosa (clienta) → `POST /api/pedidos` → 201**

Cabeceras: `Idempotency-Key: a1b2c3`

Petición:
```json
{
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "modalidad": "delivery",
 "distrito": "Miraflores",
 "direccion": "Av. Larco 123, dpto. 402"
}
```
Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "Pendiente de pago",
 "estado_codigo": "PENDIENTE_PAGO",
 "version": 1,
 "fecha": "19/12/2026 09:00",
 "modalidad": "delivery",
 "distrito": "Miraflores",
 "direccion": "Av. Larco 123, dpto. 402",
 "referencia": "",
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "subtotal": "237.60",
 "descuento": "26.40",
 "delivery": "15.00",
 "total": "252.60",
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
  }
 ]
}
```

**2. Rosa (clienta) → `POST /api/pedidos` → 201**

Cabeceras: `Idempotency-Key: a1b2c3`

Petición:
```json
{
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "modalidad": "delivery",
 "distrito": "Miraflores",
 "direccion": "Av. Larco 123, dpto. 402"
}
```
Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "Pendiente de pago",
 "estado_codigo": "PENDIENTE_PAGO",
 "version": 1,
 "fecha": "19/12/2026 09:00",
 "modalidad": "delivery",
 "distrito": "Miraflores",
 "direccion": "Av. Larco 123, dpto. 402",
 "referencia": "",
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "subtotal": "237.60",
 "descuento": "26.40",
 "delivery": "15.00",
 "total": "252.60",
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
  }
 ]
}
```

**3. Rosa (clienta) → `POST /api/pedidos` → 201**

Cabeceras: `Idempotency-Key: a1b2c3`

Petición:
```json
{
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "modalidad": "delivery",
 "distrito": "Miraflores",
 "direccion": "Av. Larco 123, dpto. 402"
}
```
Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "Pendiente de pago",
 "estado_codigo": "PENDIENTE_PAGO",
 "version": 1,
 "fecha": "19/12/2026 09:00",
 "modalidad": "delivery",
 "distrito": "Miraflores",
 "direccion": "Av. Larco 123, dpto. 402",
 "referencia": "",
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "subtotal": "237.60",
 "descuento": "26.40",
 "delivery": "15.00",
 "total": "252.60",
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
  }
 ]
}
```

**4. Rosa (clienta) → `GET /api/pedidos` → 200**

Respuesta:
```json
{
 "pedidos": [
  {
   "codigo": "BLZ-2026-000001",
   "fecha": "19/12/2026 09:00",
   "total": "252.60",
   "estado": "Pendiente de pago"
  }
 ],
 "pagina": 1,
 "total": 1
}
```
