# TC-089 — Línea que deja de estar disponible

| Campo | Valor |
|---|---|
| Historia | HU-011 |
| Riesgo | R-01 (P1) |
| Técnica | EG |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:29 |
| Duración | 0.19 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Rosa tiene 2 láminas A4 en el carrito
- **Pasos:** la administradora desactiva la lámina A4
- **Resultado esperado:** la línea se ve "No disponible" y no suma al total; Rosa puede quitarla

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | La línea se ve "No disponible" | ✅ Cumple | No disponible |
| 2 | No suma al total (subtotal S/ 0.00) | ✅ Cumple | 0.00 |
| 3 | Rosa puede quitarla (200 y carrito vacío) | ✅ Cumple | 200 |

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
 "variante_id": 28,
 "cantidad": 2,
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
   "variante_id": 28,
   "descripcion": "Lámina de metal A4",
   "cantidad": 2,
   "precio_base": "40.00",
   "descuento_pct": 0,
   "unitario": "40.00",
   "total": "80.00",
   "archivo_id": 1,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "80.00",
 "descuento": "0.00",
 "unidades": 2
}
```

**3. Administradora → `PATCH /api/admin/variantes/28` → 200**


Petición:
```json
{
 "activo": false
}
```
Respuesta:
```json
{
 "id": 28,
 "precio": "40.00",
 "activo": false
}
```

**4. Rosa (clienta) → `GET /api/carrito` → 200**

Respuesta:
```json
{
 "lineas": [
  {
   "id": 1,
   "variante_id": 28,
   "descripcion": "Lámina de metal A4",
   "cantidad": 2,
   "precio_base": "40.00",
   "descuento_pct": 0,
   "unitario": "40.00",
   "total": "80.00",
   "archivo_id": 1,
   "texto": "",
   "disponible": false,
   "estado": "No disponible"
  }
 ],
 "subtotal": "0.00",
 "descuento": "0.00",
 "unidades": 0
}
```

**5. Rosa (clienta) → `DELETE /api/carrito/lineas/1` → 200**

Respuesta:
```json
{
 "lineas": [],
 "subtotal": "0.00",
 "descuento": "0.00",
 "unidades": 0,
 "mensaje": "Tu carrito está vacío"
}
```
