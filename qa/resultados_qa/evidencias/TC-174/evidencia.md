# TC-174 — Reintentos del proveedor de correo [fallos=4]

| Campo | Valor |
|---|---|
| Historia | HU-022 |
| Riesgo | R-09 (P3) |
| Técnica | EG |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:51:03 |
| Duración | 0.21 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** el proveedor de correo falla 4 veces seguidas
- **Pasos:** se envía el aviso de un cambio de estado
- **Resultado esperado:** el envío queda registrado como fallido tras 3 reintentos

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | El envío queda FALLIDO tras 4 intento(s) | ✅ Cumple | FALLIDO — intento 1: proveedor no disponible; siguiente reintento en 1 s \| intento 2: proveedor no disponible; siguiente reintento en 2 s \| intento 3: proveedor no disponible; siguiente reintento en 4 s \| intento 4: proveedor no disponible |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 237.60)
- 🔧 *Preparación:* Pago total registrado para BLZ-2026-000001 (S/ 237.60)
- 🔧 *Preparación:* Administradora validó el pago total de BLZ-2026-000001
- 🔧 *Preparación:* Proveedor de correo configurado para fallar 4 veces seguidas

**1. Administradora → `POST /api/admin/pedidos/BLZ-2026-000001/aprobar` → 200**


Petición:
```json
{
 "version": 3
}
```
Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "En producción",
 "estado_codigo": "EN_PRODUCCION",
 "version": 4,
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
   "tipo": "total",
   "medio": "Yape",
   "operacion": "YP495450072",
   "monto": "237.60",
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
   "accion": "Pago registrado (total)",
   "comentario": "Yape 237.60"
  },
  {
   "id": 3,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
   "desde": "Pago por validar",
   "hacia": "Diseño en revisión",
   "accion": "Pago validado (total)",
   "comentario": "S/ 237.60"
  },
  {
   "id": 4,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
   "desde": "Diseño en revisión",
   "hacia": "En
… (recortado, 1962 caracteres)
```
- 🔧 *Preparación:* Administradora: aprobar en BLZ-2026-000001
