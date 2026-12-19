# TC-050 — Fronteras de la alerta de stock mínimo [inicial=21, cantidad=11]

| Campo | Valor |
|---|---|
| Historia | HU-007 |
| Riesgo | R-05 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:44 |
| Duración | 0.19 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** el insumo "Taza blanca 11 oz" con stock 21 y mínimo 10
- **Pasos:** se confirma un pedido de 11 tazas blancas
- **Resultado esperado:** el stock queda en 10 y no se emite alerta

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | El stock queda en 10 | ✅ Cumple | 10 |
| 2 | No se emite una alerta nueva | ✅ Cumple | alertas nuevas: 0; total: 0 |

## Registro de ejecución

- 🔧 *Preparación:* Stock de "Taza blanca 11 oz" fijado en 21 (mínimo 10)
- 🔧 *Preparación:* Alertas registradas antes del pedido: 0

**1. Rosa (clienta) → `POST /api/archivos` → 201**


Petición:
```json
{
 "archivo": "diseno.png (7502 bytes)",
 "proposito": "diseno"
}
```
Respuesta:
```json
{
 "id": 1,
 "nombre": "diseno.png",
 "tipo": "png",
 "bytes": 7502,
 "ancho": 1600,
 "alto": 1200
}
```

**2. Rosa (clienta) → `POST /api/carrito/lineas` → 201**


Petición:
```json
{
 "variante_id": 19,
 "cantidad": 11,
 "archivo_id": 1,
 "texto": ""
}
```
Respuesta:
```json
{
 "lineas": [
  {
   "id": 1,
   "variante_id": 19,
   "descripcion": "Taza blanca 11 oz",
   "cantidad": 11,
   "precio_base": "22.00",
   "descuento_pct": 0,
   "unitario": "22.00",
   "total": "242.00",
   "archivo_id": 1,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "242.00",
 "descuento": "0.00",
 "unidades": 11
}
```

**3. Rosa (clienta) → `POST /api/pedidos` → 201**


Petición:
```json
{
 "receptor": "Rosa Díaz",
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
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "subtotal": "242.00",
 "descuento": "0.00",
 "delivery": "0.00",
 "total": "242.00",
 "unidades": 11,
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
   "cantidad": 11,
   "precio_base": "22.00",
   "descuento_pct": 0,
   "unitario": "22.00",
   "total": "242.00",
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
- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (11 Taza blanca; total S/ 242.00)

**4. Administradora → `GET /api/admin/alertas` → 200**

Respuesta:
```json
{
 "alertas": []
}
```
