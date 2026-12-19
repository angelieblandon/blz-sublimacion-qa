# TC-189 — Distrito repetido, inexistente y zona desactivada

| Campo | Valor |
|---|---|
| Historia | HU-024 |
| Riesgo | R-08 (P2) |
| Técnica | EG |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:51:02 |
| Duración | 0.22 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** 1) agrega "Miraflores" a "Zona 1" 2) agrega el distrito "Gotham" 3) desactiva "Zona 3"
- **Resultado esperado:** 1) responde 409 DISTRITO_EN_OTRA_ZONA 2) responde 422 DISTRITO_INVALIDO 3) un cliente que elige "La Molina" recibe 422 DISTRITO_SIN_COBERTURA; los pedidos confirmados con Zona 3 conservan su costo

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Agregar "Miraflores" a Zona 1 responde 409 DISTRITO_EN_OTRA_ZONA | ✅ Cumple | 409 DISTRITO_EN_OTRA_ZONA |
| 2 | Agregar "Gotham" responde 422 DISTRITO_INVALIDO | ✅ Cumple | 422 DISTRITO_INVALIDO |
| 3 | Con la Zona 3 desactivada, "La Molina" responde 422 DISTRITO_SIN_COBERTURA | ✅ Cumple | 422 DISTRITO_SIN_COBERTURA |
| 4 | El pedido BLZ-2026-000001, confirmado con Zona 3, conserva su costo S/ 20.00 | ✅ Cumple | 20.00 |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (2 Taza blanca; total S/ 64.00)

**1. Administradora → `PATCH /api/admin/zonas/1` → 409**


Petición:
```json
{
 "agregar_distritos": [
  "Miraflores"
 ]
}
```
Respuesta:
```json
{
 "codigo": "DISTRITO_EN_OTRA_ZONA",
 "mensaje": "Miraflores ya pertenece a Zona 2.",
 "campo": "distritos",
 "zona": "Zona 2"
}
```

**2. Administradora → `PATCH /api/admin/zonas/1` → 422**


Petición:
```json
{
 "agregar_distritos": [
  "Gotham"
 ]
}
```
Respuesta:
```json
{
 "codigo": "DISTRITO_INVALIDO",
 "mensaje": "\"Gotham\" no es un distrito de Lima Metropolitana.",
 "campo": "distritos"
}
```

**3. Administradora → `PATCH /api/admin/zonas/3` → 200**


Petición:
```json
{
 "activo": false
}
```
Respuesta:
```json
{
 "id": 3,
 "nombre": "Zona 3",
 "costo": "20.00",
 "activo": false,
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

**4. Rosa (clienta) → `GET /api/carrito?modalidad=delivery&distrito=La Molina` → 422**

Respuesta:
```json
{
 "codigo": "DISTRITO_SIN_COBERTURA",
 "mensaje": "No tenemos delivery a ese distrito. Puedes recoger en tienda.",
 "campo": "distrito"
}
```

**5. Rosa (clienta) → `GET /api/pedidos/BLZ-2026-000001` → 200**

Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "Pendiente de pago",
 "estado_codigo": "PENDIENTE_PAGO",
 "version": 1,
 "fecha": "19/12/2026 09:00",
 "modalidad": "delivery",
 "distrito": "La Molina",
 "direccion": "Av. Larco 123, dpto. 402",
 "referencia": "",
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "subtotal": "44.00",
 "descuento": "0.00",
 "delivery": "20.00",
 "total": "64.00",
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
