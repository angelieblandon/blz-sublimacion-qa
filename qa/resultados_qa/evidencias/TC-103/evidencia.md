# TC-103 — Fronteras del delivery gratis y del plazo [subtotal=249.99, unidades=10]

| Campo | Valor |
|---|---|
| Historia | HU-013 |
| Riesgo | R-01 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:30 |
| Duración | 0.22 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** un carrito con subtotal 249.99 y 10 unidades, confirmado el sábado 19/12/2026
- **Pasos:** elige delivery a "Lince" (Zona 1)
- **Resultado esperado:** el delivery cuesta 10.00 y la fecha estimada es 23/12/2026

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Subtotal S/ 249.99 con 10 unidades | ✅ Cumple | ["249.99", 10] |
| 2 | El delivery cuesta S/ 10.00 y la fecha estimada es 23/12/2026 | ✅ Cumple | ["10.00", "23/12/2026"] |

## Registro de ejecución

- 🔧 *Preparación:* Producto de prueba creado por la administradora: precio base S/ 25.00
- 🔧 *Preparación:* Producto de prueba creado por la administradora: precio base S/ 24.99
- 🔧 *Preparación:* Carrito preparado: subtotal esperado S/ 249.99, 10 unidades

**1. Rosa (clienta) → `GET /api/carrito?modalidad=delivery&distrito=Lince` → 200**

Respuesta:
```json
{
 "lineas": [
  {
   "id": 1,
   "variante_id": 29,
   "descripcion": "Producto de prueba P2500 P2500",
   "cantidad": 9,
   "precio_base": "25.00",
   "descuento_pct": 0,
   "unitario": "25.00",
   "total": "225.00",
   "archivo_id": 1,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  },
  {
   "id": 2,
   "variante_id": 30,
   "descripcion": "Producto de prueba P2499 P2499",
   "cantidad": 1,
   "precio_base": "24.99",
   "descuento_pct": 0,
   "unitario": "24.99",
   "total": "24.99",
   "archivo_id": 2,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "249.99",
 "descuento": "0.00",
 "unidades": 10,
 "delivery": "10.00",
 "total": "259.99",
 "fecha_estimada": "23/12/2026",
 "adelanto_permitido": false,
 "adelanto": "130.00"
}
```
