# TC-128 — Validar un adelanto

| Campo | Valor |
|---|---|
| Historia | HU-016 |
| Riesgo | R-02 (P1) |
| Técnica | EP |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:33 |
| Duración | 0.22 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** el pago de S/ 126.30 del pedido "BLZ-2026-000001" en "Por validar"
- **Pasos:** la administradora lo valida
- **Resultado esperado:** el pago queda "Validado" y el pedido pasa a "Diseño en revisión"; Rosa recibe un correo con el nuevo estado

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | El pago de S/ 126.30 queda "Validado" | ✅ Cumple | Validado |
| 2 | El pedido pasa a "Diseño en revisión" | ✅ Cumple | Diseño en revisión |
| 3 | Rosa recibe un correo con el nuevo estado | ✅ Cumple | Tu pedido BLZ-2026-000001 ahora está: Diseño en revisión |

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
- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 252.60)
- 🔧 *Preparación:* Pago adelanto registrado para BLZ-2026-000001 (S/ 126.30)

**2. Administradora → `POST /api/admin/pagos/1/validar` → 200**


Petición:
```json
{
 "version": 2
}
```
Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "Diseño en revisión",
 "estado_codigo": "DISENO_EN_REVISION",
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
 "saldo_pendiente": "126.30",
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
   "operacion": "YP200190002",
   "monto": "126.30",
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
   "comentario": "Yape 126.30"
  },
  {
   "id": 3,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
   "desde": "Pago por validar",
   "hacia": "Diseño en revisión",
   "accion": "Pago validado (adelanto)",
   "comentario": "S/ 126.30"
  }
 ],
 "cliente": {
  "nombre": "Rosa Díaz Quispe",
  "correo": "rosa.diaz@corre
… (recortado, 1812 caracteres)
```
