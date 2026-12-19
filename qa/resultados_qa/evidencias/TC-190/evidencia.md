# TC-190 — Cambio de costo mientras un cliente confirma

| Campo | Valor |
|---|---|
| Historia | HU-024 |
| Riesgo | R-08 (P2) |
| Técnica | CONC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:51:02 |
| Duración | 0.23 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Rosa está por confirmar con delivery a "Lince" (Zona 1, S/ 10.00) y subtotal S/ 80.00
- **Pasos:** la administradora cambia la Zona 1 a S/ 12.00 y luego Rosa confirma
- **Resultado esperado:** el pedido guarda S/ 12.00; si Rosa confirmó antes del cambio, su pedido conserva S/ 10.00

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | El pedido de Rosa guarda S/ 12.00 (subtotal S/ 80.00) | ✅ Cumple | ["80.00", "12.00"] |
| 2 | El pedido confirmado antes del cambio conserva S/ 10.00 | ✅ Cumple | 10.00 |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (10 Llavero; total S/ 90.00)
- 🔧 *Preparación:* Carlos confirmó antes del cambio: BLZ-2026-000001 con delivery S/ 10.00

**1. Administradora → `PATCH /api/admin/zonas/1` → 200**


Petición:
```json
{
 "costo": "12.00"
}
```
Respuesta:
```json
{
 "id": 1,
 "nombre": "Zona 1",
 "costo": "12.00",
 "activo": true,
 "distritos": [
  "Breña",
  "Jesús María",
  "Lima",
  "Lince",
  "Magdalena del Mar",
  "Pueblo Libre",
  "San Miguel"
 ]
}
```

**2. Rosa (clienta) → `POST /api/pedidos` → 201**


Petición:
```json
{
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "modalidad": "delivery",
 "distrito": "Lince",
 "direccion": "Av. Larco 123, dpto. 402"
}
```
Respuesta:
```json
{
 "codigo": "BLZ-2026-000002",
 "estado": "Pendiente de pago",
 "estado_codigo": "PENDIENTE_PAGO",
 "version": 1,
 "fecha": "19/12/2026 09:00",
 "modalidad": "delivery",
 "distrito": "Lince",
 "direccion": "Av. Larco 123, dpto. 402",
 "referencia": "",
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "subtotal": "80.00",
 "descuento": "0.00",
 "delivery": "12.00",
 "total": "92.00",
 "unidades": 10,
 "fecha_estimada": "23/12/2026",
 "observaciones": 0,
 "reembolso": "No aplica",
 "saldo_pendiente": "0.00",
 "saldo_pagado": false,
 "entregado_en": null,
 "lineas": [
  {
   "id": 2,
   "descripcion": "Llavero rectangular",
   "cantidad": 10,
   "precio_base": "8.00",
   "descuento_pct": 0,
   "unitario": "8.00",
   "total": "80.00",
   "archivo_id": 2,
   "texto": "",
   "version_diseno": 1
  }
 ],
 "pagos": [],
 "eventos": [
  {
   "id": 2,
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

**3. Carlos (cliente) → `GET /api/pedidos/BLZ-2026-000001` → 200**

Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "Pendiente de pago",
 "estado_codigo": "PENDIENTE_PAGO",
 "version": 1,
 "fecha": "19/12/2026 09:00",
 "modalidad": "delivery",
 "distrito": "Lince",
 "direccion": "Av. Larco 123, dpto. 402",
 "referencia": "",
 "receptor": "Carlos Quispe",
 "celular": "987654321",
 "subtotal": "80.00",
 "descuento": "0.00",
 "delivery": "10.00",
 "total": "90.00",
 "unidades": 10,
 "fecha_estimada": "23/12/2026",
 "observaciones": 0,
 "reembolso": "No aplica",
 "saldo_pendiente": "0.00",
 "saldo_pagado": false,
 "entregado_en": null,
 "lineas": [
  {
   "id": 1,
   "descripcion": "Llavero circular",
   "cantidad": 10,
   "precio_base": "8.00",
   "descuento_pct": 0,
   "unitario": "8.00",
   "total": "80.00",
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
   "usuario": "Carlos Quispe Ramos",
   "desde": null,
   "hacia": "Pendiente de pago",
   "accion": "Pedido confirmado",
   "comentario": null
  }
 ]
}
```
