# TC-141 — Entrega y validación del saldo al mismo tiempo

| Campo | Valor |
|---|---|
| Historia | HU-017 |
| Riesgo | R-02 (P1) |
| Técnica | CONC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:36 |
| Duración | 0.22 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** un pedido en "Listo para entrega" con saldo "Por validar"
- **Pasos:** la administradora valida el saldo y, en otra pestaña, avanza a "Entregado" con la version anterior
- **Resultado esperado:** la validación responde 200; el avance responde 409 ESTADO_CAMBIO; tras recargar puede avanzar a "Entregado"

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | La validación responde 200 | ✅ Cumple | 200 |
| 2 | El avance con la version anterior responde 409 ESTADO_CAMBIO | ✅ Cumple | 409 ESTADO_CAMBIO |
| 3 | Tras recargar, puede avanzar a "Entregado" | ✅ Cumple | Entregado |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 237.60)
- 🔧 *Preparación:* Pago adelanto registrado para BLZ-2026-000001 (S/ 118.80)
- 🔧 *Preparación:* Administradora validó el pago adelanto de BLZ-2026-000001
- 🔧 *Preparación:* Administradora: aprobar en BLZ-2026-000001
- 🔧 *Preparación:* Administradora: avanzar en BLZ-2026-000001
- 🔧 *Preparación:* Pago saldo registrado para BLZ-2026-000001 (S/ 118.80)
- 🔧 *Preparación:* Pedido BLZ-2026-000001 en "Listo para entrega", saldo por validar, version 6

**1. Administradora → `POST /api/admin/pagos/2/validar` → 200**


Petición:
```json
{
 "version": 6
}
```
Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "Listo para entrega",
 "estado_codigo": "LISTO_ENTREGA",
 "version": 7,
 "fecha": "19/12/2026 09:00",
 "modalidad": "recojo",
 "distrito": null,
 "direccion": null,
 "referencia": null,
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "subtotal": "237.60",
 "descuento": "26.40",
 "delivery": "0.00",
 "total": "237.60",
 "unidades": 12,
 "fecha_estimada": "23/12/2026",
 "observaciones": 0,
 "reembolso": "No aplica",
 "saldo_pendiente": "0.00",
 "saldo_pagado": true,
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
   "operacion": "YP915160023",
   "monto": "118.80",
   "estado": "Validado",
   "motivo_rechazo": null,
   "comprobante_id": 2,
   "fecha": "19/12/2026 09:00"
  },
  {
   "id": 2,
   "tipo": "saldo",
   "medio": "Yape",
   "operacion": "YP866150024",
   "monto": "118.80",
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
   "comentario": "Yape 118.80"
  },
  {
   "id": 3,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
   "desde": "Pago por validar",
   "
… (recortado, 2830 caracteres)
```

**2. Administradora → `POST /api/admin/pedidos/BLZ-2026-000001/avanzar` → 409**


Petición:
```json
{
 "hacia": "Entregado",
 "version": 6
}
```
Respuesta:
```json
{
 "codigo": "ESTADO_CAMBIO",
 "mensaje": "El pedido cambió. Recarga para ver su estado actual.",
 "estado_actual": "Listo para entrega",
 "version_actual": 7
}
```

**3. Administradora → `POST /api/admin/pedidos/BLZ-2026-000001/avanzar` → 200**


Petición:
```json
{
 "hacia": "Entregado",
 "version": 7
}
```
Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "Entregado",
 "estado_codigo": "ENTREGADO",
 "version": 8,
 "fecha": "19/12/2026 09:00",
 "modalidad": "recojo",
 "distrito": null,
 "direccion": null,
 "referencia": null,
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "subtotal": "237.60",
 "descuento": "26.40",
 "delivery": "0.00",
 "total": "237.60",
 "unidades": 12,
 "fecha_estimada": "23/12/2026",
 "observaciones": 0,
 "reembolso": "No aplica",
 "saldo_pendiente": "0.00",
 "saldo_pagado": true,
 "entregado_en": "19/12/2026 09:00",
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
   "operacion": "YP915160023",
   "monto": "118.80",
   "estado": "Validado",
   "motivo_rechazo": null,
   "comprobante_id": 2,
   "fecha": "19/12/2026 09:00"
  },
  {
   "id": 2,
   "tipo": "saldo",
   "medio": "Yape",
   "operacion": "YP866150024",
   "monto": "118.80",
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
   "comentario": "Yape 118.80"
  },
  {
   "id": 3,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
   "desde": "Pago por validar",
   
… (recortado, 3029 caracteres)
```
