# TC-149 — Rechazar el diseño de un pedido pagado

| Campo | Valor |
|---|---|
| Historia | HU-018 |
| Riesgo | R-04 (P1) |
| Técnica | EG |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:40 |
| Duración | 0.24 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** el pedido de Rosa con adelanto validado, en "Diseño en revisión"
- **Pasos:** 1) la administradora lo rechaza con "La imagen tiene marca de agua de un banco de fotos" 2) intenta aprobar un pedido en "Pendiente de pago"
- **Resultado esperado:** 1) el pedido queda "Cancelado" con reembolso "Pendiente"; el stock reservado se devuelve 2) responde 409 ESTADO_NO_PERMITE_REVISION

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | El pedido queda "Cancelado" con reembolso "Pendiente" | ✅ Cumple | ["Cancelado", "Pendiente"] |
| 2 | El stock reservado se devuelve | ✅ Cumple | 100 (inicial 100) |
| 3 | Aprobar un pedido en "Pendiente de pago" responde 409 ESTADO_NO_PERMITE_REVISION | ✅ Cumple | 409 ESTADO_NO_PERMITE_REVISION |

## Registro de ejecución


**1. Administradora → `POST /api/login` → 200**


Petición:
```json
{
 "correo": "admin@blzsublimacion.test",
 "contrasena": "***"
}
```
Respuesta:
```json
{
 "usuario": {
  "id": 3,
  "nombres": "Administradora",
  "apellidos": "BLZ",
  "correo": "admin@blzsublimacion.test",
  "rol": "administradora"
 },
 "csrf": "***"
}
```
Cookie de sesión emitida (valor oculto); atributos: HttpOnly, Secure, SameSite=lax
- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 237.60)
- 🔧 *Preparación:* Pago adelanto registrado para BLZ-2026-000001 (S/ 118.80)
- 🔧 *Preparación:* Administradora validó el pago adelanto de BLZ-2026-000001

**2. Administradora → `POST /api/admin/pedidos/BLZ-2026-000001/rechazar` → 200**


Petición:
```json
{
 "comentario": "La imagen tiene marca de agua de un banco de fotos",
 "version": 3
}
```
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
 "subtotal": "237.60",
 "descuento": "26.40",
 "delivery": "0.00",
 "total": "237.60",
 "unidades": 12,
 "fecha_estimada": "23/12/2026",
 "observaciones": 0,
 "reembolso": "Pendiente",
 "saldo_pendiente": "118.80",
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
   "operacion": "YP718260040",
   "monto": "118.80",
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
   "accion": "Pago registrado (adelanto)",
   "comentario": "Yape 118.80"
  },
  {
   "id": 3,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
   "desde": "Pago por validar",
   "hacia": "Diseño en revisión",
   "accion": "Pago validado (adelanto)",
   "comentario": "S/ 118.80"
  },
  {
   "id": 4,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
   "desde": "Diseño en revisión",
   "hacia": 
… (recortado, 2028 caracteres)
```
- 🔧 *Preparación:* Pedido BLZ-2026-000002 confirmado (1 Taza blanca; total S/ 22.00)

**3. Administradora → `POST /api/admin/pedidos/BLZ-2026-000002/aprobar` → 409**


Petición:
```json
{}
```
Respuesta:
```json
{
 "codigo": "ESTADO_NO_PERMITE_REVISION",
 "mensaje": "El diseño solo se revisa en el estado Diseño en revisión.",
 "estado_actual": "Pendiente de pago"
}
```
