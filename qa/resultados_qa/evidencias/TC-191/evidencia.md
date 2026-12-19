# TC-191 — Flujo completo con pago total y recojo

| Campo | Valor |
|---|---|
| Historia | TRANSVERSAL |
| Riesgo | R-04 (P1) |
| Técnica | E2E |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:43 |
| Duración | 0.23 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Visitante sin cuenta; catálogo de la tabla 5.1 con stock
- **Pasos:** 1) Se registra como "Lucía Ramos" (lucia.ramos@correo.test) 2) personaliza 3 llaveros rectangulares con "iniciales.png" 3) confirma con recojo 4) registra pago total por Yape 5) la administradora valida, aprueba el diseño y avanza a Listo para entrega y Entregado
- **Resultado esperado:** Pedido "Entregado" con total S/ 24.00; 6 eventos en el historial; un correo a Lucía por cada cambio de estado (6) en el buzón de pruebas

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Pedido "Entregado" con total S/ 24.00 | ✅ Cumple | ["Entregado", "24.00"] |
| 2 | 6 eventos en el historial | ✅ Cumple | ["Pedido confirmado", "Pago registrado (total)", "Pago validado (total)", "Diseño aprobado", "Estado avanzado", "Estado avanzado"] |
| 3 | Un correo a Lucía por cada cambio de estado (6) | ✅ Cumple | ["Pendiente de pago", "Pago por validar", "Diseño en revisión", "En producción", "Listo para entrega", "Entregado"] |

## Registro de ejecución


**1. Lucía (nueva clienta) → `POST /api/registro` → 201**


Petición:
```json
{
 "nombres": "Lucía",
 "apellidos": "Ramos Vera",
 "correo": "lucia.ramos@correo.test",
 "celular": "945678123",
 "contrasena": "***",
 "consentimiento": true
}
```
Respuesta:
```json
{
 "usuario": {
  "id": 4,
  "nombres": "Lucía",
  "apellidos": "Ramos Vera",
  "correo": "lucia.ramos@correo.test",
  "rol": "cliente"
 },
 "csrf": "***"
}
```
Cookie de sesión emitida (valor oculto); atributos: HttpOnly, Secure, SameSite=lax

**2. Lucía (nueva clienta) → `POST /api/archivos` → 201**


Petición:
```json
{
 "archivo": "iniciales.png (9969 bytes)",
 "proposito": "diseno"
}
```
Respuesta:
```json
{
 "id": 1,
 "nombre": "iniciales.png",
 "tipo": "png",
 "bytes": 9969,
 "ancho": 1600,
 "alto": 1600
}
```

**3. Lucía (nueva clienta) → `POST /api/carrito/lineas` → 201**


Petición:
```json
{
 "variante_id": 24,
 "cantidad": 3,
 "archivo_id": 1
}
```
Respuesta:
```json
{
 "lineas": [
  {
   "id": 1,
   "variante_id": 24,
   "descripcion": "Llavero rectangular",
   "cantidad": 3,
   "precio_base": "8.00",
   "descuento_pct": 0,
   "unitario": "8.00",
   "total": "24.00",
   "archivo_id": 1,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "24.00",
 "descuento": "0.00",
 "unidades": 3
}
```

**4. Lucía (nueva clienta) → `POST /api/pedidos` → 201**


Petición:
```json
{
 "receptor": "Lucía Ramos",
 "celular": "945678123",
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
 "receptor": "Lucía Ramos",
 "celular": "945678123",
 "subtotal": "24.00",
 "descuento": "0.00",
 "delivery": "0.00",
 "total": "24.00",
 "unidades": 3,
 "fecha_estimada": "23/12/2026",
 "observaciones": 0,
 "reembolso": "No aplica",
 "saldo_pendiente": "0.00",
 "saldo_pagado": false,
 "entregado_en": null,
 "lineas": [
  {
   "id": 1,
   "descripcion": "Llavero rectangular",
   "cantidad": 3,
   "precio_base": "8.00",
   "descuento_pct": 0,
   "unitario": "8.00",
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
   "usuario": "Lucía Ramos Vera",
   "desde": null,
   "hacia": "Pendiente de pago",
   "accion": "Pedido confirmado",
   "comentario": null
  }
 ]
}
```

**5. Lucía (nueva clienta) → `POST /api/archivos` → 201**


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

**6. Lucía (nueva clienta) → `POST /api/pedidos/BLZ-2026-000001/pagos` → 201**


Petición:
```json
{
 "tipo": "total",
 "medio": "Yape",
 "operacion": "YP405560056",
 "comprobante_id": 2
}
```
Respuesta:
```json
{
 "id": 1,
 "tipo": "total",
 "medio": "Yape",
 "operacion": "YP405560056",
 "monto": "24.00",
 "estado": "Por validar",
 "pedido": {
  "codigo": "BLZ-2026-000001",
  "estado": "Pago por validar",
  "version": 2
 }
}
```

**7. Administradora → `POST /api/admin/pagos/1/validar` → 200**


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
 "modalidad": "recojo",
 "distrito": null,
 "direccion": null,
 "referencia": null,
 "receptor": "Lucía Ramos",
 "celular": "945678123",
 "subtotal": "24.00",
 "descuento": "0.00",
 "delivery": "0.00",
 "total": "24.00",
 "unidades": 3,
 "fecha_estimada": "23/12/2026",
 "observaciones": 0,
 "reembolso": "No aplica",
 "saldo_pendiente": "0.00",
 "saldo_pagado": false,
 "entregado_en": null,
 "lineas": [
  {
   "id": 1,
   "descripcion": "Llavero rectangular",
   "cantidad": 3,
   "precio_base": "8.00",
   "descuento_pct": 0,
   "unitario": "8.00",
   "total": "24.00",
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
   "operacion": "YP405560056",
   "monto": "24.00",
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
   "usuario": "Lucía Ramos Vera",
   "desde": null,
   "hacia": "Pendiente de pago",
   "accion": "Pedido confirmado",
   "comentario": null
  },
  {
   "id": 2,
   "fecha": "19/12/2026 09:00",
   "usuario": "Lucía Ramos Vera",
   "desde": "Pendiente de pago",
   "hacia": "Pago por validar",
   "accion": "Pago registrado (total)",
   "comentario": "Yape 24.00"
  },
  {
   "id": 3,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
   "desde": "Pago por validar",
   "hacia": "Diseño en revisión",
   "accion": "Pago validado (total)",
   "comentario": "S/ 24.00"
  }
 ],
 "cliente": {
  "nombre": "Lucía Ramos Vera",
  "correo": "lucia.ramos@correo.test"
 }
}
```

**8. Administradora → `POST /api/admin/pedidos/BLZ-2026-000001/aprobar` → 200**


Petición:
```json
{
 "version": 3
}
```
Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "En producción",
 "estado_codigo": "EN_PRODUCCION",
 "version": 4,
 "fecha": "19/12/2026 09:00",
 "modalidad": "recojo",
 "distrito": null,
 "direccion": null,
 "referencia": null,
 "receptor": "Lucía Ramos",
 "celular": "945678123",
 "subtotal": "24.00",
 "descuento": "0.00",
 "delivery": "0.00",
 "total": "24.00",
 "unidades": 3,
 "fecha_estimada": "23/12/2026",
 "observaciones": 0,
 "reembolso": "No aplica",
 "saldo_pendiente": "0.00",
 "saldo_pagado": false,
 "entregado_en": null,
 "lineas": [
  {
   "id": 1,
   "descripcion": "Llavero rectangular",
   "cantidad": 3,
   "precio_base": "8.00",
   "descuento_pct": 0,
   "unitario": "8.00",
   "total": "24.00",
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
   "operacion": "YP405560056",
   "monto": "24.00",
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
   "usuario": "Lucía Ramos Vera",
   "desde": null,
   "hacia": "Pendiente de pago",
   "accion": "Pedido confirmado",
   "comentario": null
  },
  {
   "id": 2,
   "fecha": "19/12/2026 09:00",
   "usuario": "Lucía Ramos Vera",
   "desde": "Pendiente de pago",
   "hacia": "Pago por validar",
   "accion": "Pago registrado (total)",
   "comentario": "Yape 24.00"
  },
  {
   "id": 3,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
   "desde": "Pago por validar",
   "hacia": "Diseño en revisión",
   "accion": "Pago validado (total)",
   "comentario": "S/ 24.00"
  },
  {
   "id": 4,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
   "desde": "Diseño en revisión",
   "hacia": "En producc
… (recortado, 1956 caracteres)
```

**9. Administradora → `POST /api/admin/pedidos/BLZ-2026-000001/avanzar` → 200**


Petición:
```json
{
 "hacia": "Listo para entrega",
 "version": 4
}
```
Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "Listo para entrega",
 "estado_codigo": "LISTO_ENTREGA",
 "version": 5,
 "fecha": "19/12/2026 09:00",
 "modalidad": "recojo",
 "distrito": null,
 "direccion": null,
 "referencia": null,
 "receptor": "Lucía Ramos",
 "celular": "945678123",
 "subtotal": "24.00",
 "descuento": "0.00",
 "delivery": "0.00",
 "total": "24.00",
 "unidades": 3,
 "fecha_estimada": "23/12/2026",
 "observaciones": 0,
 "reembolso": "No aplica",
 "saldo_pendiente": "0.00",
 "saldo_pagado": false,
 "entregado_en": null,
 "lineas": [
  {
   "id": 1,
   "descripcion": "Llavero rectangular",
   "cantidad": 3,
   "precio_base": "8.00",
   "descuento_pct": 0,
   "unitario": "8.00",
   "total": "24.00",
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
   "operacion": "YP405560056",
   "monto": "24.00",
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
   "usuario": "Lucía Ramos Vera",
   "desde": null,
   "hacia": "Pendiente de pago",
   "accion": "Pedido confirmado",
   "comentario": null
  },
  {
   "id": 2,
   "fecha": "19/12/2026 09:00",
   "usuario": "Lucía Ramos Vera",
   "desde": "Pendiente de pago",
   "hacia": "Pago por validar",
   "accion": "Pago registrado (total)",
   "comentario": "Yape 24.00"
  },
  {
   "id": 3,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
   "desde": "Pago por validar",
   "hacia": "Diseño en revisión",
   "accion": "Pago validado (total)",
   "comentario": "S/ 24.00"
  },
  {
   "id": 4,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
   "desde": "Diseño en revisión",
   "hacia": "En pr
… (recortado, 2163 caracteres)
```

**10. Administradora → `POST /api/admin/pedidos/BLZ-2026-000001/avanzar` → 200**


Petición:
```json
{
 "hacia": "Entregado",
 "version": 5
}
```
Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "Entregado",
 "estado_codigo": "ENTREGADO",
 "version": 6,
 "fecha": "19/12/2026 09:00",
 "modalidad": "recojo",
 "distrito": null,
 "direccion": null,
 "referencia": null,
 "receptor": "Lucía Ramos",
 "celular": "945678123",
 "subtotal": "24.00",
 "descuento": "0.00",
 "delivery": "0.00",
 "total": "24.00",
 "unidades": 3,
 "fecha_estimada": "23/12/2026",
 "observaciones": 0,
 "reembolso": "No aplica",
 "saldo_pendiente": "0.00",
 "saldo_pagado": false,
 "entregado_en": "19/12/2026 09:00",
 "lineas": [
  {
   "id": 1,
   "descripcion": "Llavero rectangular",
   "cantidad": 3,
   "precio_base": "8.00",
   "descuento_pct": 0,
   "unitario": "8.00",
   "total": "24.00",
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
   "operacion": "YP405560056",
   "monto": "24.00",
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
   "usuario": "Lucía Ramos Vera",
   "desde": null,
   "hacia": "Pendiente de pago",
   "accion": "Pedido confirmado",
   "comentario": null
  },
  {
   "id": 2,
   "fecha": "19/12/2026 09:00",
   "usuario": "Lucía Ramos Vera",
   "desde": "Pendiente de pago",
   "hacia": "Pago por validar",
   "accion": "Pago registrado (total)",
   "comentario": "Yape 24.00"
  },
  {
   "id": 3,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
   "desde": "Pago por validar",
   "hacia": "Diseño en revisión",
   "accion": "Pago validado (total)",
   "comentario": "S/ 24.00"
  },
  {
   "id": 4,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
   "desde": "Diseño en revisión",
   "hacia": "En p
… (recortado, 2362 caracteres)
```

**11. Lucía (nueva clienta) → `GET /api/pedidos/BLZ-2026-000001` → 200**

Respuesta:
```json
{
 "codigo": "BLZ-2026-000001",
 "estado": "Entregado",
 "estado_codigo": "ENTREGADO",
 "version": 6,
 "fecha": "19/12/2026 09:00",
 "modalidad": "recojo",
 "distrito": null,
 "direccion": null,
 "referencia": null,
 "receptor": "Lucía Ramos",
 "celular": "945678123",
 "subtotal": "24.00",
 "descuento": "0.00",
 "delivery": "0.00",
 "total": "24.00",
 "unidades": 3,
 "fecha_estimada": "23/12/2026",
 "observaciones": 0,
 "reembolso": "No aplica",
 "saldo_pendiente": "0.00",
 "saldo_pagado": false,
 "entregado_en": "19/12/2026 09:00",
 "lineas": [
  {
   "id": 1,
   "descripcion": "Llavero rectangular",
   "cantidad": 3,
   "precio_base": "8.00",
   "descuento_pct": 0,
   "unitario": "8.00",
   "total": "24.00",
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
   "operacion": "YP405560056",
   "monto": "24.00",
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
   "usuario": "Lucía Ramos Vera",
   "desde": null,
   "hacia": "Pendiente de pago",
   "accion": "Pedido confirmado",
   "comentario": null
  },
  {
   "id": 2,
   "fecha": "19/12/2026 09:00",
   "usuario": "Lucía Ramos Vera",
   "desde": "Pendiente de pago",
   "hacia": "Pago por validar",
   "accion": "Pago registrado (total)",
   "comentario": "Yape 24.00"
  },
  {
   "id": 3,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
   "desde": "Pago por validar",
   "hacia": "Diseño en revisión",
   "accion": "Pago validado (total)",
   "comentario": "S/ 24.00"
  },
  {
   "id": 4,
   "fecha": "19/12/2026 09:00",
   "usuario": "Administradora",
   "desde": "Diseño en revisión",
   "hacia": "En p
… (recortado, 2274 caracteres)
```
