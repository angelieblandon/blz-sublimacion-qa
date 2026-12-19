# TC-036 — Ver catálogo y detalle

| Campo | Valor |
|---|---|
| Historia | HU-005 |
| Riesgo | R-08 (P2) |
| Técnica | EP |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:59 |
| Duración | 0.11 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** el catálogo de la tabla 5.1 con stock en todas las variantes
- **Pasos:** 1) un visitante abre el catálogo 2) abre el detalle del polo
- **Resultado esperado:** 1) ve los 9 productos activos, cada uno con foto, nombre y precio "Desde"; la tarjeta del tomatodo muestra "Desde S/ 32.00" 2) ve tallas S, M, L, XL, colores blanco, gris claro, celeste y rosado, el área de impresión y S/ 35.00

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | El catálogo muestra 9 productos activos | ✅ Cumple | 9 |
| 2 | Cada tarjeta tiene nombre y precio "Desde" | ✅ Cumple | ["Polo", "Gorra", "Taza blanca", "Taza mágica", "Plato", "Tomatodo", "Llavero", "Bolsa de tela", "Lámina de metal"] |
| 3 | El tomatodo muestra "Desde S/ 32.00" | ✅ Cumple | 32.00 |
| 4 | El polo tiene tallas S, M, L, XL | ✅ Cumple | ["S", "M", "L", "XL"] |
| 5 | El polo tiene colores blanco, gris claro, celeste y rosado | ✅ Cumple | ["blanco", "gris claro", "celeste", "rosado"] |
| 6 | El detalle muestra área de impresión y precio S/ 35.00 | ✅ Cumple | {"ancho": 400, "alto": 480} |

## Registro de ejecución


**1. Visitante → `GET /api/productos` → 200**

Respuesta:
```json
{
 "productos": [
  {
   "id": 1,
   "nombre": "Polo",
   "categoria": "Polo",
   "precio_desde": "35.00",
   "estado": "Disponible"
  },
  {
   "id": 2,
   "nombre": "Gorra",
   "categoria": "Gorra",
   "precio_desde": "28.00",
   "estado": "Disponible"
  },
  {
   "id": 3,
   "nombre": "Taza blanca",
   "categoria": "Taza blanca",
   "precio_desde": "22.00",
   "estado": "Disponible"
  },
  {
   "id": 4,
   "nombre": "Taza mágica",
   "categoria": "Taza mágica",
   "precio_desde": "30.00",
   "estado": "Disponible"
  },
  {
   "id": 5,
   "nombre": "Plato",
   "categoria": "Plato",
   "precio_desde": "25.00",
   "estado": "Disponible"
  },
  {
   "id": 6,
   "nombre": "Tomatodo",
   "categoria": "Tomatodo",
   "precio_desde": "32.00",
   "estado": "Disponible"
  },
  {
   "id": 7,
   "nombre": "Llavero",
   "categoria": "Llavero",
   "precio_desde": "8.00",
   "estado": "Disponible"
  },
  {
   "id": 8,
   "nombre": "Bolsa de tela",
   "categoria": "Bolsa de tela",
   "precio_desde": "18.00",
   "estado": "Disponible"
  },
  {
   "id": 9,
   "nombre": "Lámina de metal",
   "categoria": "Lámina de metal",
   "precio_desde": "25.00",
   "estado": "Disponible"
  }
 ],
 "total": 9,
 "pagina": 1
}
```

**2. Visitante → `GET /api/productos/1` → 200**

Respuesta:
```json
{
 "id": 1,
 "nombre": "Polo",
 "categoria": "Polo",
 "precio_desde": "35.00",
 "estado": "Disponible",
 "descripcion": "Polo de poliéster para sublimación. Área de impresión frontal de 25 × 30 cm.",
 "area_impresion": {
  "ancho": 400,
  "alto": 480
 },
 "variantes": [
  {
   "id": 3,
   "atributos": {
    "color": "blanco",
    "talla": "L"
   },
   "precio": "35.00",
   "disponible": true,
   "stock": 100
  },
  {
   "id": 2,
   "atributos": {
    "color": "blanco",
    "talla": "M"
   },
   "precio": "35.00",
   "disponible": true,
   "stock": 100
  },
  {
   "id": 1,
   "atributos": {
    "color": "blanco",
    "talla": "S"
   },
   "precio": "35.00",
   "disponible": true,
   "stock": 100
  },
  {
   "id": 4,
   "atributos": {
    "color": "blanco",
    "talla": "XL"
   },
   "precio": "35.00",
   "disponible": true,
   "stock": 100
  },
  {
   "id": 10,
   "atributos": {
    "color": "celeste",
    "talla": "M"
   },
   "precio": "35.00",
   "disponible": true,
   "stock": 100
  },
  {
   "id": 9,
   "atributos": {
    "color": "celeste",
    "talla": "S"
   },
   "precio": "35.00",
   "disponible": true,
   "stock": 100
  },
  {
   "id": 11,
   "atributos": {
    "color": "celeste",
    "talla": "XL"
   },
   "precio": "35.00",
   "disponible": true,
   "stock": 100
  },
  {
   "id": 7,
   "atributos": {
    "color": "gris claro",
    "talla": "L"
   },
   "precio": "35.00",
   "disponible": true,
   "stock": 100
  },
  {
   "id": 6,
   "atributos": {
    "color": "gris claro",
    "talla": "M"
   },
   "precio": "35.00",
   "disponible": true,
   "stock": 100
  },
  {
   "id": 5,
   "atributos": {
    "color": "gris claro",
    "talla": "S"
   },
   "precio": "35.00",
   "disponible": true,
   "stock": 100
  },
  {
   "id": 8,
   "atributos": {
    "color": "gr
… (recortado, 2636 caracteres)
```
