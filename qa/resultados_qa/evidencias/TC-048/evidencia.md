# TC-048 — Cambio de precio mientras un cliente confirma

| Campo | Valor |
|---|---|
| Historia | HU-006 |
| Riesgo | R-08 (P2) |
| Técnica | CONC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:51:01 |
| Duración | 0.19 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Rosa tiene en su carrito 1 taza blanca a S/ 22.00
- **Pasos:** la administradora cambia el precio a 24.00 y luego Rosa confirma
- **Resultado esperado:** el pedido se crea con el precio vigente al confirmar, S/ 24.00; la pantalla de confirmación mostró el precio actualizado antes de confirmar

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | El carrito muestra la taza a S/ 22.00 | ✅ Cumple | 22.00 |
| 2 | Antes de confirmar, la pantalla muestra el precio actualizado S/ 24.00 | ✅ Cumple | 24.00 |
| 3 | El pedido se crea con S/ 24.00 | ✅ Cumple | 24.00 |

## Registro de ejecución


**1. Rosa (clienta) → `POST /api/login` → 200**


Petición:
```json
{
 "correo": "rosa.diaz@correo.test",
 "contrasena": "***"
}
```
Respuesta:
```json
{
 "usuario": {
  "id": 1,
  "nombres": "Rosa",
  "apellidos": "Díaz Quispe",
  "correo": "rosa.diaz@correo.test",
  "rol": "cliente"
 },
 "csrf": "***"
}
```
Cookie de sesión emitida (valor oculto); atributos: HttpOnly, Secure, SameSite=lax

**2. Rosa (clienta) → `GET /api/carrito` → 200**

Respuesta:
```json
{
 "lineas": [
  {
   "id": 1,
   "variante_id": 19,
   "descripcion": "Taza blanca 11 oz",
   "cantidad": 1,
   "precio_base": "22.00",
   "descuento_pct": 0,
   "unitario": "22.00",
   "total": "22.00",
   "archivo_id": 1,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "22.00",
 "descuento": "0.00",
 "unidades": 1
}
```

**3. Administradora → `PATCH /api/admin/variantes/19` → 200**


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

**4. Rosa (clienta) → `GET /api/carrito` → 200**

Respuesta:
```json
{
 "lineas": [
  {
   "id": 1,
   "variante_id": 19,
   "descripcion": "Taza blanca 11 oz",
   "cantidad": 1,
   "precio_base": "24.00",
   "descuento_pct": 0,
   "unitario": "24.00",
   "total": "24.00",
   "archivo_id": 1,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "24.00",
 "descuento": "0.00",
 "unidades": 1
}
```

**5. Rosa (clienta) → `POST /api/pedidos` → 201**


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
 "subtotal": "24.00",
 "descuento": "0.00",
 "delivery": "0.00",
 "total": "24.00",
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
   "precio_base": "24.00",
   "descuento_pct": 0,
   "unitario": "24.00",
   "total": "24.00",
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
