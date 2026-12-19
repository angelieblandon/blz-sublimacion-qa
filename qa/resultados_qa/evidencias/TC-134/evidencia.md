# TC-134 — Doble clic en "Validar"

| Campo | Valor |
|---|---|
| Historia | HU-016 |
| Riesgo | R-02 (P1) |
| Técnica | CONC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:34 |
| Duración | 0.27 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** la administradora envía dos veces la validación del mismo pago con version 2
- **Resultado esperado:** la primera responde 200 y la segunda 409 ESTADO_CAMBIO; se registra un solo evento y se envía un solo correo

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | La primera responde 200 y la segunda 409 ESTADO_CAMBIO | ✅ Cumple | [200, 409] |
| 2 | Se registra un solo evento y se envía un solo correo | ✅ Cumple | eventos 1; correos 1 |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 252.60)
- 🔧 *Preparación:* Pago adelanto registrado para BLZ-2026-000001 (S/ 126.30)

**1. Administradora → `POST /api/admin/pagos/1/validar` → 200**


Petición:
```json
{
 "version": 2
}
```
Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "Diseño en revisión",
 "estado_codigo": "DISENO_EN_REVISION",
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
 "saldo_pendiente": "126.30",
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
   "operacion": "YP116950008",
   "monto": "126.30",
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
   "accion": "Pago registrado (adelanto)",
   "comentario": "Yape 126.30"
  },
  {
   "id": 3,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
   "desde": "Pago por validar",
   "hacia": "Diseño en revisión",
   "accion": "Pago validado (adelanto)",
   "comentario": "S/ 126.30"
  }
 ],
 "cliente": {
  "nombre": "Rosa Díaz Quispe",
  "correo": "rosa.diaz@corre
… (recortado, 1812 caracteres)
```

**2. Administradora → `POST /api/admin/pagos/1/validar` → 409**


Petición:
```json
{
 "version": 2
}
```
Respuesta:
```json
{
 "codigo": "ESTADO_CAMBIO",
 "mensaje": "El pedido cambió. Recarga para ver su estado actual.",
 "estado_actual": "Diseño en revisión",
 "version_actual": 3
}
```
