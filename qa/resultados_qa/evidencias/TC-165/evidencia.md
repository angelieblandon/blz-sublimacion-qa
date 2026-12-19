# TC-165 — Ver la línea de tiempo

| Campo | Valor |
|---|---|
| Historia | HU-021 |
| Riesgo | R-03 (P1) |
| Técnica | EP |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:50 |
| Duración | 0.26 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** el pedido "BLZ-2026-000001" de Rosa confirmado, pagado, observado, corregido y aprobado
- **Pasos:** Rosa abre su detalle
- **Resultado esperado:** ve los eventos en orden con fecha y hora de Lima, cada uno con su comentario; ve el pago de S/ 126.30 "Validado" y el estado actual "En producción"

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Ve los eventos en orden con fecha y hora | ✅ Cumple | ["Pedido confirmado", "Pago registrado (adelanto)", "Pago validado (adelanto)", "Diseño observado", "Diseño corregido (versión 2)", "Diseño aprobado"] |
| 2 | Cada observación muestra su comentario | ✅ Cumple | null |
| 3 | Ve el pago de S/ 126.30 "Validado" y el estado "En producción" | ✅ Cumple | ["Validado", "En producción"] |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 252.60)
- 🔧 *Preparación:* Pago adelanto registrado para BLZ-2026-000001 (S/ 126.30)
- 🔧 *Preparación:* Administradora validó el pago adelanto de BLZ-2026-000001
- 🔧 *Preparación:* Administradora: observar en BLZ-2026-000001
- 🔧 *Preparación:* Cliente corrigió el diseño de BLZ-2026-000001
- 🔧 *Preparación:* Administradora: aprobar en BLZ-2026-000001

**1. Rosa (clienta) → `GET /api/pedidos/BLZ-2026-000001` → 200**

Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "En producción",
 "estado_codigo": "EN_PRODUCCION",
 "version": 6,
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
 "observaciones": 1,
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
   "archivo_id": 3,
   "texto": "",
   "version_diseno": 2
  }
 ],
 "pagos": [
  {
   "id": 1,
   "tipo": "adelanto",
   "medio": "Yape",
   "operacion": "YP887090066",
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
  },
  {
   "id": 4,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
   "des
… (recortado, 2378 caracteres)
```
