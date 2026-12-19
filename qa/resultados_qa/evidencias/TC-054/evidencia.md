# TC-054 — Últimas unidades pedidas a la vez

| Campo | Valor |
|---|---|
| Historia | HU-007 |
| Riesgo | R-05 (P1) |
| Técnica | CONC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:45 |
| Duración | 0.24 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** el insumo "Gorra visera negra" con stock 3
- **Pasos:** Rosa y Carlos confirman al mismo tiempo pedidos de 3 gorras visera negra
- **Resultado esperado:** un pedido se crea con 201 y el otro responde 409 STOCK_INSUFICIENTE; el stock queda en 0, nunca negativo

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Un pedido se crea con 201 y el otro responde 409 STOCK_INSUFICIENTE | ✅ Cumple | [201, 409] |
| 2 | El stock queda en 0, nunca negativo | ✅ Cumple | 0 |

## Registro de ejecución

- 🔧 *Preparación:* Stock de "Gorra visera negra" fijado en 3

**1. Rosa (clienta) → `POST /api/pedidos` → 201**


Petición:
```json
{
 "receptor": "Cliente",
 "celular": "987654321",
 "modalidad": "recojo"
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
 "modalidad": "recojo",
 "distrito": null,
 "direccion": null,
 "referencia": null,
 "receptor": "Cliente",
 "celular": "987654321",
 "subtotal": "84.00",
 "descuento": "0.00",
 "delivery": "0.00",
 "total": "84.00",
 "unidades": 3,
 "fecha_estimada": "23/12/2026",
 "observaciones": 0,
 "reembolso": "No aplica",
 "saldo_pendiente": "0.00",
 "saldo_pagado": false,
 "entregado_en": null,
 "lineas": [
  {
   "id": 1,
   "descripcion": "Gorra visera negra",
   "cantidad": 3,
   "precio_base": "28.00",
   "descuento_pct": 0,
   "unitario": "28.00",
   "total": "84.00",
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

**2. Carlos (cliente) → `POST /api/pedidos` → 409**


Petición:
```json
{
 "receptor": "Cliente",
 "celular": "987654321",
 "modalidad": "recojo"
}
```
Respuesta:
```json
{
 "codigo": "STOCK_INSUFICIENTE",
 "mensaje": "No hay stock suficiente de Gorra visera negra.",
 "linea": "Gorra visera negra"
}
```
