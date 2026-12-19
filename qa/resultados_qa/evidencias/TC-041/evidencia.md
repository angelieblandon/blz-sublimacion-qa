# TC-041 — Crear variante y cambiar precio

| Campo | Valor |
|---|---|
| Historia | HU-006 |
| Riesgo | R-08 (P2) |
| Técnica | EP |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:51:00 |
| Duración | 0.19 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** la administradora en el panel de catálogo
- **Pasos:** 1) crea la variante "Polo — celeste — L" con precio 35.00 e insumo "Polo celeste L" 2) cambia el precio de "Taza blanca 11 oz" a 24.00
- **Resultado esperado:** 1) responde 201 2) el catálogo muestra S/ 24.00; el pedido "BLZ-2026-000001", confirmado antes a S/ 22.00, conserva S/ 22.00

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Crear "Polo — celeste — L" responde 201 | ✅ Cumple | 201 |
| 2 | El catálogo muestra la taza blanca a S/ 24.00 | ✅ Cumple | 24.00 |
| 3 | El pedido BLZ-2026-000001 conserva S/ 22.00 | ✅ Cumple | 22.00 |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (1 Taza blanca; total S/ 22.00)

**1. Administradora → `POST /api/admin/variantes` → 201**


Petición:
```json
{
 "producto_id": 1,
 "atributos": {
  "color": "celeste",
  "talla": "L"
 },
 "precio": "35.00",
 "insumo_id": 29
}
```
Respuesta:
```json
{
 "id": 29,
 "atributos": {
  "color": "celeste",
  "talla": "L"
 },
 "precio": "35.00"
}
```

**2. Administradora → `PATCH /api/admin/variantes/19` → 200**


Petición:
```json
{
 "precio": "24.00"
}
```
Respuesta:
```json
{
 "id": 19,
 "precio": "24.00",
 "activo": true
}
```

**3. Visitante → `GET /api/productos/3` → 200**

Respuesta:
```json
{
 "id": 3,
 "nombre": "Taza blanca",
 "categoria": "Taza blanca",
 "precio_desde": "24.00",
 "estado": "Disponible",
 "descripcion": "Taza de cerámica con recubrimiento para sublimar, 11 oz. Área de 20 × 9 cm.",
 "area_impresion": {
  "ancho": 800,
  "alto": 400
 },
 "variantes": [
  {
   "id": 19,
   "atributos": {
    "capacidad": "11 oz"
   },
   "precio": "24.00",
   "disponible": true,
   "stock": 99
  }
 ],
 "atributos": {
  "capacidad": [
   "11 oz"
  ]
 }
}
```

**4. Rosa (clienta) → `GET /api/pedidos/BLZ-2026-000001` → 200**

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
 "subtotal": "22.00",
 "descuento": "0.00",
 "delivery": "0.00",
 "total": "22.00",
 "unidades": 1,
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
   "cantidad": 1,
   "precio_base": "22.00",
   "descuento_pct": 0,
   "unitario": "22.00",
   "total": "22.00",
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
