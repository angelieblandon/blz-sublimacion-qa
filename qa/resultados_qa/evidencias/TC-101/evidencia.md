# TC-101 — Reinicio anual del correlativo

| Campo | Valor |
|---|---|
| Historia | HU-012 |
| Riesgo | R-05 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:47 |
| Duración | 0.21 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** el último pedido de 2026 es "BLZ-2026-000245"
- **Pasos:** 1) Rosa confirma a las 23:59:59 del 31/12/2026 hora de Lima 2) Carlos confirma a las 00:00:00 del 01/01/2027 hora de Lima
- **Resultado esperado:** 1) recibe "BLZ-2026-000246" 2) recibe "BLZ-2027-000001"

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | A las 23:59:59 del 31/12/2026 recibe "BLZ-2026-000246" | ✅ Cumple | BLZ-2026-000246 |
| 2 | A las 00:00:00 del 01/01/2027 recibe "BLZ-2027-000001" | ✅ Cumple | BLZ-2027-000001 |

## Registro de ejecución

- 🔧 *Preparación:* Último correlativo de 2026 fijado en BLZ-2026-000245
- 🔧 *Preparación:* Reloj del entorno: 31/12/2026 23:59:59 (hora de Lima)

**1. Rosa (clienta) → `POST /api/pedidos` → 201**


Petición:
```json
{
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "modalidad": "recojo",
 "distrito": "Miraflores",
 "direccion": "Av. Larco 123, dpto. 402"
}
```
Respuesta:
```json
{
 "codigo": "BLZ-2026-000246",
 "estado": "Pendiente de pago",
 "estado_codigo": "PENDIENTE_PAGO",
 "version": 1,
 "fecha": "31/12/2026 23:59",
 "modalidad": "recojo",
 "distrito": null,
 "direccion": null,
 "referencia": null,
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "subtotal": "22.00",
 "descuento": "0.00",
 "delivery": "0.00",
 "total": "22.00",
 "unidades": 1,
 "fecha_estimada": "04/01/2027",
 "observaciones": 0,
 "reembolso": "No aplica",
 "saldo_pendiente": "0.00",
 "saldo_pagado": false,
 "entregado_en": null,
 "lineas": [
  {
   "id": 1,
   "descripcion": "Taza blanca 11 oz",
   "cantidad": 1,
   "precio_base": "22.00",
   "descuento_pct": 0,
   "unitario": "22.00",
   "total": "22.00",
   "archivo_id": 1,
   "texto": "",
   "version_diseno": 1
  }
 ],
 "pagos": [],
 "eventos": [
  {
   "id": 1,
   "fecha": "31/12/2026 23:59",
   "usuario": "Rosa Díaz Quispe",
   "desde": null,
   "hacia": "Pendiente de pago",
   "accion": "Pedido confirmado",
   "comentario": null
  }
 ]
}
```
- 🔧 *Preparación:* Reloj del entorno: 01/01/2027 00:00:00 (hora de Lima)

**2. Carlos (cliente) → `POST /api/pedidos` → 201**


Petición:
```json
{
 "receptor": "Carlos Quispe",
 "celular": "987654321",
 "modalidad": "recojo",
 "distrito": "Miraflores",
 "direccion": "Av. Larco 123, dpto. 402"
}
```
Respuesta:
```json
{
 "codigo": "BLZ-2027-000001",
 "estado": "Pendiente de pago",
 "estado_codigo": "PENDIENTE_PAGO",
 "version": 1,
 "fecha": "01/01/2027 00:00",
 "modalidad": "recojo",
 "distrito": null,
 "direccion": null,
 "referencia": null,
 "receptor": "Carlos Quispe",
 "celular": "987654321",
 "subtotal": "22.00",
 "descuento": "0.00",
 "delivery": "0.00",
 "total": "22.00",
 "unidades": 1,
 "fecha_estimada": "05/01/2027",
 "observaciones": 0,
 "reembolso": "No aplica",
 "saldo_pendiente": "0.00",
 "saldo_pagado": false,
 "entregado_en": null,
 "lineas": [
  {
   "id": 2,
   "descripcion": "Taza blanca 11 oz",
   "cantidad": 1,
   "precio_base": "22.00",
   "descuento_pct": 0,
   "unitario": "22.00",
   "total": "22.00",
   "archivo_id": 2,
   "texto": "",
   "version_diseno": 1
  }
 ],
 "pagos": [],
 "eventos": [
  {
   "id": 2,
   "fecha": "01/01/2027 00:00",
   "usuario": "Carlos Quispe Ramos",
   "desde": null,
   "hacia": "Pendiente de pago",
   "accion": "Pedido confirmado",
   "comentario": null
  }
 ]
}
```
