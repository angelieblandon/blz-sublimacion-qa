# TC-135 — Pagar y validar el saldo

| Campo | Valor |
|---|---|
| Historia | HU-017 |
| Riesgo | R-02 (P1) |
| Técnica | EP |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:34 |
| Duración | 0.22 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** el pedido de 51 platos con total S/ 1 083.75 y adelanto validado de S/ 541.88, en "En producción"
- **Pasos:** 1) Rosa registra el saldo con "Plin", operación "PL99001122" y "plin.png" 2) la administradora valida el saldo
- **Resultado esperado:** 1) responde 201 con un pago tipo "saldo" de S/ 541.87 en "Por validar"; el pedido sigue en "En producción" 2) el pedido muestra "Saldo pagado"

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Precondición: total S/ 1 083.75 | ✅ Cumple | 1083.75 |
| 2 | Responde 201 con un pago tipo "saldo" de S/ 541.87 en "Por validar" | ✅ Cumple | 201 541.87 |
| 3 | El pedido sigue en "En producción" | ✅ Cumple | En producción |
| 4 | El pedido muestra "Saldo pagado" | ✅ Cumple | true |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (51 Plato; total S/ 1083.75)
- 🔧 *Preparación:* Pago adelanto registrado para BLZ-2026-000001 (S/ 541.88)
- 🔧 *Preparación:* Administradora validó el pago adelanto de BLZ-2026-000001
- 🔧 *Preparación:* Administradora: aprobar en BLZ-2026-000001

**1. Rosa (clienta) → `POST /api/archivos` → 201**


Petición:
```json
{
 "archivo": "plin.png (4544 bytes)",
 "proposito": "comprobante"
}
```
Respuesta:
```json
{
 "id": 3,
 "nombre": "plin.png",
 "tipo": "png",
 "bytes": 4544,
 "ancho": 800,
 "alto": 1200
}
```

**2. Rosa (clienta) → `POST /api/pedidos/BLZ-2026-000001/pagos` → 201**


Petición:
```json
{
 "tipo": "saldo",
 "medio": "Plin",
 "operacion": "PL99001122",
 "comprobante_id": 3
}
```
Respuesta:
```json
{
 "id": 2,
 "tipo": "saldo",
 "medio": "Plin",
 "operacion": "PL99001122",
 "monto": "541.87",
 "estado": "Por validar",
 "pedido": {
  "codigo": "BLZ-2026-000001",
  "estado": "En producción",
  "version": 5
 }
}
```

**3. Administradora → `POST /api/admin/pagos/2/validar` → 200**


Petición:
```json
{
 "version": 5
}
```
Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "En producción",
 "estado_codigo": "EN_PRODUCCION",
 "version": 6,
 "fecha": "19/12/2026 09:00",
 "modalidad": "recojo",
 "distrito": null,
 "direccion": null,
 "referencia": null,
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "subtotal": "1083.75",
 "descuento": "191.25",
 "delivery": "0.00",
 "total": "1083.75",
 "unidades": 51,
 "fecha_estimada": "25/12/2026",
 "observaciones": 0,
 "reembolso": "No aplica",
 "saldo_pendiente": "0.00",
 "saldo_pagado": true,
 "entregado_en": null,
 "lineas": [
  {
   "id": 1,
   "descripcion": "Plato 20 cm",
   "cantidad": 51,
   "precio_base": "25.00",
   "descuento_pct": 15,
   "unitario": "21.25",
   "total": "1083.75",
   "archivo_id": 1,
   "texto": "",
   "version_diseno": 1
  }
 ],
 "pagos": [
  {
   "id": 1,
   "tipo": "adelanto",
   "medio": "Yape",
   "operacion": "YP141770009",
   "monto": "541.88",
   "estado": "Validado",
   "motivo_rechazo": null,
   "comprobante_id": 2,
   "fecha": "19/12/2026 09:00"
  },
  {
   "id": 2,
   "tipo": "saldo",
   "medio": "Plin",
   "operacion": "PL99001122",
   "monto": "541.87",
   "estado": "Validado",
   "motivo_rechazo": null,
   "comprobante_id": 3,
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
   "accion": "Pago registrado (adelanto)",
   "comentario": "Yape 541.88"
  },
  {
   "id": 3,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
   "desde": "Pago por validar",
   "hacia": 
… (recortado, 2600 caracteres)
```
- 🔧 *Preparación:* Administradora validó el pago saldo de BLZ-2026-000001

**4. Rosa (clienta) → `GET /api/pedidos/BLZ-2026-000001` → 200**

Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "En producción",
 "estado_codigo": "EN_PRODUCCION",
 "version": 6,
 "fecha": "19/12/2026 09:00",
 "modalidad": "recojo",
 "distrito": null,
 "direccion": null,
 "referencia": null,
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "subtotal": "1083.75",
 "descuento": "191.25",
 "delivery": "0.00",
 "total": "1083.75",
 "unidades": 51,
 "fecha_estimada": "25/12/2026",
 "observaciones": 0,
 "reembolso": "No aplica",
 "saldo_pendiente": "0.00",
 "saldo_pagado": true,
 "entregado_en": null,
 "lineas": [
  {
   "id": 1,
   "descripcion": "Plato 20 cm",
   "cantidad": 51,
   "precio_base": "25.00",
   "descuento_pct": 15,
   "unitario": "21.25",
   "total": "1083.75",
   "archivo_id": 1,
   "texto": "",
   "version_diseno": 1
  }
 ],
 "pagos": [
  {
   "id": 1,
   "tipo": "adelanto",
   "medio": "Yape",
   "operacion": "YP141770009",
   "monto": "541.88",
   "estado": "Validado",
   "motivo_rechazo": null,
   "comprobante_id": 2,
   "fecha": "19/12/2026 09:00"
  },
  {
   "id": 2,
   "tipo": "saldo",
   "medio": "Plin",
   "operacion": "PL99001122",
   "monto": "541.87",
   "estado": "Validado",
   "motivo_rechazo": null,
   "comprobante_id": 3,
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
   "accion": "Pago registrado (adelanto)",
   "comentario": "Yape 541.88"
  },
  {
   "id": 3,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
   "desde": "Pago por validar",
   "hacia": 
… (recortado, 2514 caracteres)
```
