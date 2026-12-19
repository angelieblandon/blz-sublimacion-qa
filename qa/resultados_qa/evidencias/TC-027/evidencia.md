# TC-027 — Cada rol accede a lo suyo

| Campo | Valor |
|---|---|
| Historia | HU-004 |
| Riesgo | R-03 (P1) |
| Técnica | EP |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:47 |
| Duración | 0.25 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** la clienta Rosa con el pedido "BLZ-2026-000001"
- **Pasos:** 1) consulta su pedido 2) la administradora consulta el panel de pedidos
- **Resultado esperado:** 1) responde 200 2) responde 200

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Rosa consulta su pedido BLZ-2026-000001: 200 | ✅ Cumple | 200 |
| 2 | La administradora consulta el panel: 200 | ✅ Cumple | 200 |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (2 Taza blanca; total S/ 44.00)
- 🔧 *Preparación:* Pago total registrado para BLZ-2026-000001 (S/ 44.00)

**1. Rosa (clienta) → `GET /api/pedidos/BLZ-2026-000001` → 200**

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
   "operacion": "YP189080059",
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

**2. Administradora → `GET /api/admin/pedidos` → 200**

Respuesta:
```json
{
 "pedidos": [
  {
   "codigo": "BLZ-2026-000001",
   "fecha": "19/12/2026 09:00",
   "cliente": "Rosa Díaz Quispe",
   "total": "44.00",
   "estado": "Pago por validar"
  }
 ],
 "pagina": 1,
 "total": 1
}
```
