# TC-085 — Fronteras de líneas y cantidades [lineas=9, accion=agrega una línea nueva]

| Campo | Valor |
|---|---|
| Historia | HU-011 |
| Riesgo | R-01 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:28 |
| Duración | 0.36 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** el carrito de Rosa con 9 líneas
- **Pasos:** agrega una línea nueva
- **Resultado esperado:** responde 201

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Agregar una línea nueva responde 201 | ✅ Cumple | 201  |

## Registro de ejecución

- 🔧 *Preparación:* Carrito con 9 línea(s)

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
 "id": 10,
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
 "variante_id": 25,
 "cantidad": 1,
 "archivo_id": 10,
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
   "cantidad": 1,
   "precio_base": "22.00",
   "descuento_pct": 0,
   "unitario": "22.00",
   "total": "22.00",
   "archivo_id": 1,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  },
  {
   "id": 2,
   "variante_id": 19,
   "descripcion": "Taza blanca 11 oz",
   "cantidad": 1,
   "precio_base": "22.00",
   "descuento_pct": 0,
   "unitario": "22.00",
   "total": "22.00",
   "archivo_id": 2,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  },
  {
   "id": 3,
   "variante_id": 19,
   "descripcion": "Taza blanca 11 oz",
   "cantidad": 1,
   "precio_base": "22.00",
   "descuento_pct": 0,
   "unitario": "22.00",
   "total": "22.00",
   "archivo_id": 3,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  },
  {
   "id": 4,
   "variante_id": 19,
   "descripcion": "Taza blanca 11 oz",
   "cantidad": 1,
   "precio_base": "22.00",
   "descuento_pct": 0,
   "unitario": "22.00",
   "total": "22.00",
   "archivo_id": 4,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  },
  {
   "id": 5,
   "variante_id": 19,
   "descripcion": "Taza blanca 11 oz",
   "cantidad": 1,
   "precio_base": "22.00",
   "descuento_pct": 0,
   "unitario": "22.00",
   "total": "22.00",
   "archivo_id": 5,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  },
  {
   "id": 6,
   "variante_id": 19,
   "descripcion": "Taza blanca 11 oz",
   "cantidad": 1,
   "precio_base": "22.00",
   "descuento_pct": 0,
   "unitario": "22.00",
   "total": "22.00",
   "archivo_id": 6,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  },
  {
   "id": 7,
   "variante_id": 19,
   "descripcion": "Taza blanca 11 oz",
   "cantidad": 1,
   "precio
… (recortado, 2878 caracteres)
```
