# TC-053 — Pedido sin pago que se cancela solo

| Campo | Valor |
|---|---|
| Historia | HU-007 |
| Riesgo | R-05 (P1) |
| Técnica | TE |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:46:51 |
| Duración | 0.22 s |
| **Estado** | **FAILED** |

## Diseño del caso

- **Precondición:** el pedido "BLZ-2026-000010" entró a Pendiente de pago a las 09:00 del 19/12/2026 con 5 polos blancos M
- **Pasos:** son las 09:00 del 21/12/2026
- **Resultado esperado:** el pedido pasa a Cancelado por el sistema; el stock del "Polo blanco M" aumenta en 5

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|

**Error durante la ejecución:**

```text
Traceback (most recent call last):
  File "/home/claude/blz-sublimacion-qa/qa/pruebas/ejecutar.py", line 127, in main
    f(ctx, **params)
    ~^^^^^^^^^^^^^^^
  File "/home/claude/blz-sublimacion-qa/qa/pruebas/casos_cuentas_catalogo.py", line 409, in cancelacion_automatica
    ctx.ev.ver('A las 08:59:59 del 21/12 sigue en "Pendiente de pago"', a['estado'] == 'Pendiente de pago', a['estado'])
                                                                        ~^^^^^^^^^^
KeyError: 'estado'

```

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
- 🔧 *Preparación:* Reloj del entorno: 21/12/2026 08:59:59 (hora de Lima)

**4. Rosa (clienta) → `GET /api/pedidos/BLZ-2026-000001` → 401**

Respuesta:
```json
{
 "codigo": "NO_AUTENTICADO",
 "mensaje": "Inicia sesión para continuar."
}
```
