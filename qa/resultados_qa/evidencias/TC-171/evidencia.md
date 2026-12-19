# TC-171 — Correo al validar un pago

| Campo | Valor |
|---|---|
| Historia | HU-022 |
| Riesgo | R-09 (P3) |
| Técnica | EP |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:51:02 |
| Duración | 0.21 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** la administradora valida el pago del pedido "BLZ-2026-000001"
- **Resultado esperado:** Rosa recibe un correo con asunto "Tu pedido BLZ-2026-000001 ahora está: Diseño en revisión"; el cuerpo tiene el código, el estado, la fecha estimada y un enlace, sin el comprobante

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Rosa recibe el correo "Tu pedido BLZ-2026-000001 ahora está: Diseño en revisión" | ✅ Cumple | Tu pedido BLZ-2026-000001 ahora está: Diseño en revisión |
| 2 | El cuerpo tiene código, estado, fecha estimada y enlace | ✅ Cumple | Pedido: BLZ-2026-000001 Estado: Diseño en revisión. Fecha estimada de entrega: 23/12/2026 Ver pedido: /pedido.html?codigo=BLZ-2026-000001 |
| 3 | El correo no incluye el comprobante ni datos del pago | ✅ Cumple | null |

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
   "operacion": "YP171160069",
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
- 🔧 *Preparación:* Administradora validó el pago adelanto de BLZ-2026-000001
