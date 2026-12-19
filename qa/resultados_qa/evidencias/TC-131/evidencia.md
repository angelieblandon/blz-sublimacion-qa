# TC-131 — Fronteras del motivo de rechazo [largo=300]

| Campo | Valor |
|---|---|
| Historia | HU-016 |
| Riesgo | R-02 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:33 |
| Duración | 0.20 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** la administradora rechaza el pago con un motivo de 300 caracteres
- **Resultado esperado:** responde 200

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 200 | ✅ Cumple | 200 BLZ-2026-000001 |

**Notas:** Motivo de 300 caracteres

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 252.60)
- 🔧 *Preparación:* Pago adelanto registrado para BLZ-2026-000001 (S/ 126.30)

**1. Administradora → `POST /api/admin/pagos/1/rechazar` → 200**


Petición:
```json
{
 "motivo": "Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coi",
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
   "operacion": "YP720660005",
   "monto": "126.30",
   "estado": "Rechazado",
   "motivo_rechazo": "Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coi",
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
  
… (recortado, 2384 caracteres)
```
