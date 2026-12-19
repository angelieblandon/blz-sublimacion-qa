# TC-094 — Fronteras de los datos de entrega [campo=dirección, valor=200 caracteres]

| Campo | Valor |
|---|---|
| Historia | HU-012 |
| Riesgo | R-05 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:45 |
| Duración | 0.18 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** Rosa confirma con dirección igual a 200 caracteres
- **Resultado esperado:** responde 201

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 201 | ✅ Cumple | 201 BLZ-2026-000001 |

**Notas:** direccion de 200 caracteres

## Registro de ejecución


**1. Rosa (clienta) → `POST /api/pedidos` → 201**


Petición:
```json
{
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "modalidad": "delivery",
 "distrito": "Miraflores",
 "direccion": "Av. xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
}
```
Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "Pendiente de pago",
 "estado_codigo": "PENDIENTE_PAGO",
 "version": 1,
 "fecha": "19/12/2026 09:00",
 "modalidad": "delivery",
 "distrito": "Miraflores",
 "direccion": "Av. xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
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
 "pagos": [],
 "eventos": [
  {
   "id": 1,
   "fecha": "19/12/2026 09:00",
   "usuario": "Rosa Díaz Quispe",
   "desde": null,
   "hacia": "Pendiente de pago",
   "accion": "Pedido confirmado",
   "comentario": null
  }
 ]
}
```
