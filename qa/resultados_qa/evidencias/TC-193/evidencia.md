# TC-193 — Flujo con pago rechazado y cancelación automática

| Campo | Valor |
|---|---|
| Historia | TRANSVERSAL |
| Riesgo | R-05 (P1) |
| Técnica | E2E |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:47 |
| Duración | 0.31 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Rosa con sesión; reloj controlable
- **Pasos:** 1) Confirma 5 polos blancos M 2) paga 3) la administradora rechaza con "Comprobante ilegible" 4) pasan 48 h sin nuevo pago
- **Resultado esperado:** Pedido "Cancelado" por el sistema; reembolso "No aplica"; stock de polo blanco M devuelto

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Pedido "Cancelado" por el sistema | ✅ Cumple | ["Cancelado", "Sistema"] |
| 2 | Reembolso "No aplica" (el único pago fue rechazado) | ✅ Cumple | No aplica |
| 3 | El stock del polo blanco M se devuelve | ✅ Cumple | 100 (inicial 100) |

## Registro de ejecución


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
 "variante_id": 2,
 "cantidad": 5,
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
   "variante_id": 2,
   "descripcion": "Polo blanco M",
   "cantidad": 5,
   "precio_base": "35.00",
   "descuento_pct": 0,
   "unitario": "35.00",
   "total": "175.00",
   "archivo_id": 1,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "175.00",
 "descuento": "0.00",
 "unidades": 5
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
 "subtotal": "175.00",
 "descuento": "0.00",
 "delivery": "0.00",
 "total": "175.00",
 "unidades": 5,
 "fecha_estimada": "23/12/2026",
 "observaciones": 0,
 "reembolso": "No aplica",
 "saldo_pendiente": "0.00",
 "saldo_pagado": false,
 "entregado_en": null,
 "lineas": [
  {
   "id": 1,
   "descripcion": "Polo blanco M",
   "cantidad": 5,
   "precio_base": "35.00",
   "descuento_pct": 0,
   "unitario": "35.00",
   "total": "175.00",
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
- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (5 Polo; total S/ 175.00)

**4. Rosa (clienta) → `POST /api/archivos` → 201**


Petición:
```json
{
 "archivo": "yape.jpg (8228 bytes)",
 "proposito": "comprobante"
}
```
Respuesta:
```json
{
 "id": 2,
 "nombre": "yape.jpg",
 "tipo": "jpg",
 "bytes": 8228,
 "ancho": 600,
 "alto": 800
}
```

**5. Rosa (clienta) → `POST /api/pedidos/BLZ-2026-000001/pagos` → 201**


Petición:
```json
{
 "tipo": "total",
 "medio": "Yape",
 "operacion": "YP131780058",
 "comprobante_id": 2
}
```
Respuesta:
```json
{
 "id": 1,
 "tipo": "total",
 "medio": "Yape",
 "operacion": "YP131780058",
 "monto": "175.00",
 "estado": "Por validar",
 "pedido": {
  "codigo": "BLZ-2026-000001",
  "estado": "Pago por validar",
  "version": 2
 }
}
```
- 🔧 *Preparación:* Pago total registrado para BLZ-2026-000001 (S/ 175.00)

**6. Administradora → `POST /api/admin/pagos/1/rechazar` → 200**


Petición:
```json
{
 "motivo": "Comprobante ilegible",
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
 "modalidad": "recojo",
 "distrito": null,
 "direccion": null,
 "referencia": null,
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "subtotal": "175.00",
 "descuento": "0.00",
 "delivery": "0.00",
 "total": "175.00",
 "unidades": 5,
 "fecha_estimada": "23/12/2026",
 "observaciones": 0,
 "reembolso": "No aplica",
 "saldo_pendiente": "0.00",
 "saldo_pagado": false,
 "entregado_en": null,
 "lineas": [
  {
   "id": 1,
   "descripcion": "Polo blanco M",
   "cantidad": 5,
   "precio_base": "35.00",
   "descuento_pct": 0,
   "unitario": "35.00",
   "total": "175.00",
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
   "operacion": "YP131780058",
   "monto": "175.00",
   "estado": "Rechazado",
   "motivo_rechazo": "Comprobante ilegible",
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
   "comentario": "Yape 175.00"
  },
  {
   "id": 3,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
   "desde": "Pago por validar",
   "hacia": "Pendiente de pago",
   "accion": "Pago rechazado",
   "comentario": "Comprobante ilegible"
  }
 ],
 "cliente": {
  "nombre": "Rosa Díaz Quispe",
  "correo": "rosa.diaz@correo.test"
 }
}
```
- 🔧 *Preparación:* Reloj avanzado 48 h sin un nuevo pago

**7. Rosa (clienta) → `GET /api/pedidos/BLZ-2026-000001` → 200**

Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "Cancelado",
 "estado_codigo": "CANCELADO",
 "version": 4,
 "fecha": "19/12/2026 09:00",
 "modalidad": "recojo",
 "distrito": null,
 "direccion": null,
 "referencia": null,
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "subtotal": "175.00",
 "descuento": "0.00",
 "delivery": "0.00",
 "total": "175.00",
 "unidades": 5,
 "fecha_estimada": "23/12/2026",
 "observaciones": 0,
 "reembolso": "No aplica",
 "saldo_pendiente": "0.00",
 "saldo_pagado": false,
 "entregado_en": null,
 "lineas": [
  {
   "id": 1,
   "descripcion": "Polo blanco M",
   "cantidad": 5,
   "precio_base": "35.00",
   "descuento_pct": 0,
   "unitario": "35.00",
   "total": "175.00",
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
   "operacion": "YP131780058",
   "monto": "175.00",
   "estado": "Rechazado",
   "motivo_rechazo": "Comprobante ilegible",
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
   "comentario": "Yape 175.00"
  },
  {
   "id": 3,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
   "desde": "Pago por validar",
   "hacia": "Pendiente de pago",
   "accion": "Pago rechazado",
   "comentario": "Comprobante ilegible"
  },
  {
   "id": 4,
   "fecha": "21/12/2026 09:00",
   "usuario": "Sistema",
   "desde": "Pendiente de pago",
   "hacia": "Canc
… (recortado, 1899 caracteres)
```
