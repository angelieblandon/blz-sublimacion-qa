# TC-147 — Fronteras del comentario y de las observaciones [previas=2, largo=50]

| Campo | Valor |
|---|---|
| Historia | HU-018 |
| Riesgo | R-04 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:39 |
| Duración | 0.30 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** el pedido en "Diseño en revisión" con 2 observaciones anteriores
- **Pasos:** la administradora lo observa con un comentario de 50 caracteres
- **Resultado esperado:** responde 200 (3.ª observación)

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 200 | ✅ Cumple | 200 BLZ-2026-000001 |

**Notas:** Comentario de 50 caracteres

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 237.60)
- 🔧 *Preparación:* Pago total registrado para BLZ-2026-000001 (S/ 237.60)
- 🔧 *Preparación:* Administradora validó el pago total de BLZ-2026-000001
- 🔧 *Preparación:* Administradora: observar en BLZ-2026-000001
- 🔧 *Preparación:* Cliente corrigió el diseño de BLZ-2026-000001
- 🔧 *Preparación:* Administradora: observar en BLZ-2026-000001
- 🔧 *Preparación:* Cliente corrigió el diseño de BLZ-2026-000001
- 🔧 *Preparación:* El pedido tiene 2 observaciones anteriores

**1. Administradora → `POST /api/admin/pedidos/BLZ-2026-000001/observar` → 200**


Petición:
```json
{
 "comentario": "El logo se ve pixelado El logo se ve pixelado El l",
 "version": 7
}
```
Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "Diseño observado",
 "estado_codigo": "DISENO_OBSERVADO",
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
 "observaciones": 3,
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
   "archivo_id": 4,
   "texto": "",
   "version_diseno": 3
  }
 ],
 "pagos": [
  {
   "id": 1,
   "tipo": "total",
   "medio": "Yape",
   "operacion": "YP388110038",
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
   "hacia
… (recortado, 2930 caracteres)
```
