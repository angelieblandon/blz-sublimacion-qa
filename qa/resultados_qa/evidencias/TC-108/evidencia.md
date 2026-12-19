# TC-108 — Cambios de distrito y de costo antes de confirmar

| Campo | Valor |
|---|---|
| Historia | HU-013 |
| Riesgo | R-01 (P1) |
| Técnica | CONC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:31 |
| Duración | 0.24 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Rosa eligió "Lince" y luego "Santiago de Surco" con subtotal S/ 100.00; la administradora cambió la Zona 3 a S/ 22.00 antes de la confirmación
- **Pasos:** Rosa confirma
- **Resultado esperado:** el pedido guarda delivery S/ 22.00, el del distrito y costo vigentes al confirmar; un cambio posterior de la Zona 3 no altera ese pedido

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | El pedido guarda delivery S/ 22.00 (distrito y costo vigentes al confirmar) | ✅ Cumple | 22.00 |
| 2 | Un cambio posterior de la Zona 3 no altera el pedido | ✅ Cumple | 22.00 |

## Registro de ejecución


**1. Rosa (clienta) → `GET /api/carrito?modalidad=delivery&distrito=Lince` → 200**

Respuesta:
```json
{
 "lineas": [
  {
   "id": 1,
   "variante_id": 21,
   "descripcion": "Plato 20 cm",
   "cantidad": 4,
   "precio_base": "25.00",
   "descuento_pct": 0,
   "unitario": "25.00",
   "total": "100.00",
   "archivo_id": 1,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "100.00",
 "descuento": "0.00",
 "unidades": 4,
 "delivery": "10.00",
 "total": "110.00",
 "fecha_estimada": "23/12/2026",
 "adelanto_permitido": false,
 "adelanto": "55.00"
}
```

**2. Rosa (clienta) → `GET /api/carrito?modalidad=delivery&distrito=Santiago de Surco` → 200**

Respuesta:
```json
{
 "lineas": [
  {
   "id": 1,
   "variante_id": 21,
   "descripcion": "Plato 20 cm",
   "cantidad": 4,
   "precio_base": "25.00",
   "descuento_pct": 0,
   "unitario": "25.00",
   "total": "100.00",
   "archivo_id": 1,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "100.00",
 "descuento": "0.00",
 "unidades": 4,
 "delivery": "20.00",
 "total": "120.00",
 "fecha_estimada": "23/12/2026",
 "adelanto_permitido": false,
 "adelanto": "60.00"
}
```
- 🔧 *Preparación:* Rosa eligió Lince (S/ 10.00) y luego Santiago de Surco (S/ 20.00); subtotal S/ 100.00

**3. Administradora → `PATCH /api/admin/zonas/3` → 200**


Petición:
```json
{
 "costo": "22.00"
}
```
Respuesta:
```json
{
 "id": 3,
 "nombre": "Zona 3",
 "costo": "22.00",
 "activo": true,
 "distritos": [
  "Ate",
  "Chorrillos",
  "Comas",
  "Independencia",
  "La Molina",
  "Los Olivos",
  "Rímac",
  "San Juan de Lurigancho",
  "San Martín de Porres",
  "Santiago de Surco"
 ]
}
```

**4. Rosa (clienta) → `POST /api/pedidos` → 201**


Petición:
```json
{
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "modalidad": "delivery",
 "distrito": "Santiago de Surco",
 "direccion": "Av. Larco 123, dpto. 402"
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
 "distrito": "Santiago de Surco",
 "direccion": "Av. Larco 123, dpto. 402",
 "referencia": "",
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "subtotal": "100.00",
 "descuento": "0.00",
 "delivery": "22.00",
 "total": "122.00",
 "unidades": 4,
 "fecha_estimada": "23/12/2026",
 "observaciones": 0,
 "reembolso": "No aplica",
 "saldo_pendiente": "0.00",
 "saldo_pagado": false,
 "entregado_en": null,
 "lineas": [
  {
   "id": 1,
   "descripcion": "Plato 20 cm",
   "cantidad": 4,
   "precio_base": "25.00",
   "descuento_pct": 0,
   "unitario": "25.00",
   "total": "100.00",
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

**5. Administradora → `PATCH /api/admin/zonas/3` → 200**


Petición:
```json
{
 "costo": "25.00"
}
```
Respuesta:
```json
{
 "id": 3,
 "nombre": "Zona 3",
 "costo": "25.00",
 "activo": true,
 "distritos": [
  "Ate",
  "Chorrillos",
  "Comas",
  "Independencia",
  "La Molina",
  "Los Olivos",
  "Rímac",
  "San Juan de Lurigancho",
  "San Martín de Porres",
  "Santiago de Surco"
 ]
}
```

**6. Rosa (clienta) → `GET /api/pedidos/BLZ-2026-000001` → 200**

Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "Pendiente de pago",
 "estado_codigo": "PENDIENTE_PAGO",
 "version": 1,
 "fecha": "19/12/2026 09:00",
 "modalidad": "delivery",
 "distrito": "Santiago de Surco",
 "direccion": "Av. Larco 123, dpto. 402",
 "referencia": "",
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "subtotal": "100.00",
 "descuento": "0.00",
 "delivery": "22.00",
 "total": "122.00",
 "unidades": 4,
 "fecha_estimada": "23/12/2026",
 "observaciones": 0,
 "reembolso": "No aplica",
 "saldo_pendiente": "0.00",
 "saldo_pagado": false,
 "entregado_en": null,
 "lineas": [
  {
   "id": 1,
   "descripcion": "Plato 20 cm",
   "cantidad": 4,
   "precio_base": "25.00",
   "descuento_pct": 0,
   "unitario": "25.00",
   "total": "100.00",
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
