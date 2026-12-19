# TC-133 — Rechazo y cliente que intenta validar

| Campo | Valor |
|---|---|
| Historia | HU-016 |
| Riesgo | R-02 (P1) |
| Técnica | SEC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:34 |
| Duración | 0.23 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** 1) la administradora rechaza el pago con "Monto no coincide con el comprobante" 2) Rosa envía la petición de validar su propio pago
- **Resultado esperado:** 1) el pago queda "Rechazado" y el pedido vuelve a "Pendiente de pago" 2) responde 403 SIN_PERMISO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | El pago queda "Rechazado" y el pedido vuelve a "Pendiente de pago" | ✅ Cumple | ["Rechazado", "Pendiente de pago"] |
| 2 | Rosa intenta validar su propio pago: 403 SIN_PERMISO | ✅ Cumple | 403 SIN_PERMISO |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 252.60)
- 🔧 *Preparación:* Pago adelanto registrado para BLZ-2026-000001 (S/ 126.30)

**1. Administradora → `POST /api/admin/pagos/1/rechazar` → 200**


Petición:
```json
{
 "motivo": "Monto no coincide con el comprobante",
 "version": 2
}
```
Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "Pendiente de pago",
 "estado_codigo": "PENDIENTE_PAGO",
 "version": 3,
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
 "pagos": [
  {
   "id": 1,
   "tipo": "adelanto",
   "medio": "Yape",
   "operacion": "YP457910007",
   "monto": "126.30",
   "estado": "Rechazado",
   "motivo_rechazo": "Monto no coincide con el comprobante",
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
   "accion": "Pago registrado (adelanto)",
   "comentario": "Yape 126.30"
  },
  {
   "id": 3,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
   "desde": "Pago por validar",
   "hacia": "Pendiente de pago",
   "accion": "Pago rechazado",
   "comentario": "Monto no coincide con el comprobante"
  }
 ],
 "cliente": {
  "nombre": "Ros
… (recortado, 1856 caracteres)
```

**2. Rosa (clienta) → `POST /api/admin/pagos/1/validar` → 403**


Petición:
```json
{}
```
Respuesta:
```json
{
 "codigo": "SIN_PERMISO",
 "mensaje": "No tienes permiso para esta operación."
}
```
