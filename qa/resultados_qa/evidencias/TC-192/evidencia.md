# TC-192 — Flujo con adelanto, observación, corrección, saldo y delivery

| Campo | Valor |
|---|---|
| Historia | TRANSVERSAL |
| Riesgo | R-02 (P1) |
| Técnica | E2E |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:36 |
| Duración | 0.28 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Rosa con sesión; stock suficiente
- **Pasos:** 1) Pide 12 tazas blancas con delivery a Miraflores 2) paga adelanto S/ 126.30 3) la administradora valida y observa el diseño 4) Rosa corrige 5) la administradora aprueba y avanza a Listo para entrega 6) Rosa paga el saldo S/ 126.30 7) la administradora lo valida y entrega
- **Resultado esperado:** Pedido "Entregado"; dos pagos validados que suman S/ 252.60; diseño en versión 2; historial completo

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Pedido "Entregado" | ✅ Cumple | Entregado |
| 2 | Dos pagos validados que suman S/ 252.60 | ✅ Cumple | ["126.30", "126.30"] |
| 3 | Diseño en versión 2 e historial completo | ✅ Cumple | 2; 10 eventos |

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

**2. Administradora → `POST /api/login` → 200**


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

**3. Rosa (clienta) → `POST /api/archivos` → 201**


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

**4. Rosa (clienta) → `POST /api/carrito/lineas` → 201**


Petición:
```json
{
 "variante_id": 19,
 "cantidad": 12,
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
   "cantidad": 12,
   "precio_base": "22.00",
   "descuento_pct": 10,
   "unitario": "19.80",
   "total": "237.60",
   "archivo_id": 1,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "237.60",
 "descuento": "26.40",
 "unidades": 12
}
```

**5. Rosa (clienta) → `POST /api/pedidos` → 201**


Petición:
```json
{
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "modalidad": "delivery",
 "distrito": "Miraflores",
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
 "saldo_pendiente": "0.00",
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
- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 252.60)

**6. Rosa (clienta) → `POST /api/archivos` → 201**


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

**7. Rosa (clienta) → `POST /api/pedidos/BLZ-2026-000001/pagos` → 201**


Petición:
```json
{
 "tipo": "adelanto",
 "medio": "Yape",
 "operacion": "YP318900025",
 "comprobante_id": 2
}
```
Respuesta:
```json
{
 "id": 1,
 "tipo": "adelanto",
 "medio": "Yape",
 "operacion": "YP318900025",
 "monto": "126.30",
 "estado": "Por validar",
 "pedido": {
  "codigo": "BLZ-2026-000001",
  "estado": "Pago por validar",
  "version": 2
 }
}
```
- 🔧 *Preparación:* Pago adelanto registrado para BLZ-2026-000001 (S/ 126.30)

**8. Administradora → `POST /api/admin/pagos/1/validar` → 200**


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
   "operacion": "YP318900025",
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
- 🔧 *Preparación:* Administradora validó el pago adelanto de BLZ-2026-000001

**9. Administradora → `POST /api/admin/pedidos/BLZ-2026-000001/observar` → 200**


Petición:
```json
{
 "version": 3,
 "comentario": "El logo se ve pixelado; sube otra versión"
}
```
Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "Diseño observado",
 "estado_codigo": "DISENO_OBSERVADO",
 "version": 4,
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
 "observaciones": 1,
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
   "operacion": "YP318900025",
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
  },
  {
   "id": 4,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
 
… (recortado, 2053 caracteres)
```
- 🔧 *Preparación:* Administradora: observar en BLZ-2026-000001

**10. Rosa (clienta) → `POST /api/archivos` → 201**


Petición:
```json
{
 "archivo": "logo_hd.png (20869 bytes)",
 "proposito": "diseno"
}
```
Respuesta:
```json
{
 "id": 3,
 "nombre": "logo_hd.png",
 "tipo": "png",
 "bytes": 20869,
 "ancho": 3000,
 "alto": 2000
}
```

**11. Rosa (clienta) → `POST /api/pedidos/BLZ-2026-000001/correccion` → 200**


Petición:
```json
{
 "linea_id": 1,
 "archivo_id": 3,
 "version": 4
}
```
Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "Diseño en revisión",
 "estado_codigo": "DISENO_EN_REVISION",
 "version": 5,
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
 "observaciones": 1,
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
   "archivo_id": 3,
   "texto": "",
   "version_diseno": 2
  }
 ],
 "pagos": [
  {
   "id": 1,
   "tipo": "adelanto",
   "medio": "Yape",
   "operacion": "YP318900025",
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
  },
  {
   "id": 4,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora
… (recortado, 2191 caracteres)
```
- 🔧 *Preparación:* Cliente corrigió el diseño de BLZ-2026-000001

**12. Administradora → `POST /api/admin/pedidos/BLZ-2026-000001/aprobar` → 200**


Petición:
```json
{
 "version": 5
}
```
Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "En producción",
 "estado_codigo": "EN_PRODUCCION",
 "version": 6,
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
 "observaciones": 1,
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
   "archivo_id": 3,
   "texto": "",
   "version_diseno": 2
  }
 ],
 "pagos": [
  {
   "id": 1,
   "tipo": "adelanto",
   "medio": "Yape",
   "operacion": "YP318900025",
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
  },
  {
   "id": 4,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
   "des
… (recortado, 2469 caracteres)
```
- 🔧 *Preparación:* Administradora: aprobar en BLZ-2026-000001

**13. Administradora → `POST /api/admin/pedidos/BLZ-2026-000001/avanzar` → 200**


Petición:
```json
{
 "version": 6,
 "hacia": "Listo para entrega"
}
```
Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "Listo para entrega",
 "estado_codigo": "LISTO_ENTREGA",
 "version": 7,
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
 "observaciones": 1,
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
   "archivo_id": 3,
   "texto": "",
   "version_diseno": 2
  }
 ],
 "pagos": [
  {
   "id": 1,
   "tipo": "adelanto",
   "medio": "Yape",
   "operacion": "YP318900025",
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
  },
  {
   "id": 4,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
  
… (recortado, 2676 caracteres)
```
- 🔧 *Preparación:* Administradora: avanzar en BLZ-2026-000001

**14. Rosa (clienta) → `POST /api/archivos` → 201**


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
 "id": 4,
 "nombre": "yape.jpg",
 "tipo": "jpg",
 "bytes": 8228,
 "ancho": 600,
 "alto": 800
}
```

**15. Rosa (clienta) → `POST /api/pedidos/BLZ-2026-000001/pagos` → 201**


Petición:
```json
{
 "tipo": "saldo",
 "medio": "Yape",
 "operacion": "YP875530026",
 "comprobante_id": 4
}
```
Respuesta:
```json
{
 "id": 2,
 "tipo": "saldo",
 "medio": "Yape",
 "operacion": "YP875530026",
 "monto": "126.30",
 "estado": "Por validar",
 "pedido": {
  "codigo": "BLZ-2026-000001",
  "estado": "Listo para entrega",
  "version": 8
 }
}
```
- 🔧 *Preparación:* Pago saldo registrado para BLZ-2026-000001 (S/ 126.30)

**16. Administradora → `POST /api/admin/pagos/2/validar` → 200**


Petición:
```json
{
 "version": 8
}
```
Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "Listo para entrega",
 "estado_codigo": "LISTO_ENTREGA",
 "version": 9,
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
 "observaciones": 1,
 "reembolso": "No aplica",
 "saldo_pendiente": "0.00",
 "saldo_pagado": true,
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
   "archivo_id": 3,
   "texto": "",
   "version_diseno": 2
  }
 ],
 "pagos": [
  {
   "id": 1,
   "tipo": "adelanto",
   "medio": "Yape",
   "operacion": "YP318900025",
   "monto": "126.30",
   "estado": "Validado",
   "motivo_rechazo": null,
   "comprobante_id": 2,
   "fecha": "19/12/2026 09:00"
  },
  {
   "id": 2,
   "tipo": "saldo",
   "medio": "Yape",
   "operacion": "YP875530026",
   "monto": "126.30",
   "estado": "Validado",
   "motivo_rechazo": null,
   "comprobante_id": 4,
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
   "d
… (recortado, 3326 caracteres)
```
- 🔧 *Preparación:* Administradora validó el pago saldo de BLZ-2026-000001

**17. Administradora → `POST /api/admin/pedidos/BLZ-2026-000001/avanzar` → 200**


Petición:
```json
{
 "version": 9,
 "hacia": "Entregado"
}
```
Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "Entregado",
 "estado_codigo": "ENTREGADO",
 "version": 10,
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
 "observaciones": 1,
 "reembolso": "No aplica",
 "saldo_pendiente": "0.00",
 "saldo_pagado": true,
 "entregado_en": "19/12/2026 09:00",
 "lineas": [
  {
   "id": 1,
   "descripcion": "Taza blanca 11 oz",
   "cantidad": 12,
   "precio_base": "22.00",
   "descuento_pct": 10,
   "unitario": "19.80",
   "total": "237.60",
   "archivo_id": 3,
   "texto": "",
   "version_diseno": 2
  }
 ],
 "pagos": [
  {
   "id": 1,
   "tipo": "adelanto",
   "medio": "Yape",
   "operacion": "YP318900025",
   "monto": "126.30",
   "estado": "Validado",
   "motivo_rechazo": null,
   "comprobante_id": 2,
   "fecha": "19/12/2026 09:00"
  },
  {
   "id": 2,
   "tipo": "saldo",
   "medio": "Yape",
   "operacion": "YP875530026",
   "monto": "126.30",
   "estado": "Validado",
   "motivo_rechazo": null,
   "comprobante_id": 4,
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
   
… (recortado, 3527 caracteres)
```
- 🔧 *Preparación:* Administradora: avanzar en BLZ-2026-000001

**18. Rosa (clienta) → `GET /api/pedidos/BLZ-2026-000001` → 200**

Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "Entregado",
 "estado_codigo": "ENTREGADO",
 "version": 10,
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
 "observaciones": 1,
 "reembolso": "No aplica",
 "saldo_pendiente": "0.00",
 "saldo_pagado": true,
 "entregado_en": "19/12/2026 09:00",
 "lineas": [
  {
   "id": 1,
   "descripcion": "Taza blanca 11 oz",
   "cantidad": 12,
   "precio_base": "22.00",
   "descuento_pct": 10,
   "unitario": "19.80",
   "total": "237.60",
   "archivo_id": 3,
   "texto": "",
   "version_diseno": 2
  }
 ],
 "pagos": [
  {
   "id": 1,
   "tipo": "adelanto",
   "medio": "Yape",
   "operacion": "YP318900025",
   "monto": "126.30",
   "estado": "Validado",
   "motivo_rechazo": null,
   "comprobante_id": 2,
   "fecha": "19/12/2026 09:00"
  },
  {
   "id": 2,
   "tipo": "saldo",
   "medio": "Yape",
   "operacion": "YP875530026",
   "monto": "126.30",
   "estado": "Validado",
   "motivo_rechazo": null,
   "comprobante_id": 4,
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
   
… (recortado, 3441 caracteres)
```
