# TC-040 — El stock se acaba mientras el cliente mira

| Campo | Valor |
|---|---|
| Historia | HU-005 |
| Riesgo | R-08 (P2) |
| Técnica | CONC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:51:00 |
| Duración | 0.25 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Rosa abrió el detalle del polo blanco M cuando tenía stock 1; otro cliente confirmó el último polo blanco M
- **Pasos:** Rosa agrega el polo blanco M al carrito
- **Resultado esperado:** responde 409 STOCK_INSUFICIENTE

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Rosa ve el polo blanco M disponible con stock 1 | ✅ Cumple | 1 |
| 2 | Al agregar, Rosa recibe 409 STOCK_INSUFICIENTE | ✅ Cumple | 409 STOCK_INSUFICIENTE |

## Registro de ejecución

- 🔧 *Preparación:* Stock de "Polo blanco M" fijado en 1

**1. Rosa (clienta) → `GET /api/productos/1` → 200**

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
   "stock": 1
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
    "color": "gris
… (recortado, 2634 caracteres)
```
- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (1 Polo; total S/ 35.00)

**2. Rosa (clienta) → `POST /api/archivos` → 201**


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
 "id": 2,
 "nombre": "diseno.png",
 "tipo": "png",
 "bytes": 7502,
 "ancho": 1600,
 "alto": 1200
}
```

**3. Rosa (clienta) → `POST /api/carrito/lineas` → 409**


Petición:
```json
{
 "variante_id": 2,
 "cantidad": 1,
 "archivo_id": 2,
 "texto": ""
}
```
Respuesta:
```json
{
 "codigo": "STOCK_INSUFICIENTE",
 "mensaje": "No hay stock suficiente de Polo blanco M.",
 "linea": "Polo blanco M",
 "disponible": 0
}
```
