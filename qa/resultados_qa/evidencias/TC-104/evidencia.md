# TC-104 — Fronteras del delivery gratis y del plazo [subtotal=250.00, unidades=10]

| Campo | Valor |
|---|---|
| Historia | HU-013 |
| Riesgo | R-01 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:30 |
| Duración | 0.17 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** un carrito con subtotal 250.00 y 10 unidades, confirmado el sábado 19/12/2026
- **Pasos:** elige delivery a "Lince" (Zona 1)
- **Resultado esperado:** el delivery cuesta 0.00 y la fecha estimada es 23/12/2026

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Subtotal S/ 250.00 con 10 unidades | ✅ Cumple | ["250.00", 10] |
| 2 | El delivery cuesta S/ 0.00 y la fecha estimada es 23/12/2026 | ✅ Cumple | ["0.00", "23/12/2026"] |

## Registro de ejecución

- 🔧 *Preparación:* Producto de prueba creado por la administradora: precio base S/ 25.00
- 🔧 *Preparación:* Carrito preparado: subtotal esperado S/ 250.00, 10 unidades

**1. Rosa (clienta) → `GET /api/carrito?modalidad=delivery&distrito=Lince` → 200**

Respuesta:
```json
{
 "lineas": [
  {
   "id": 1,
   "variante_id": 29,
   "descripcion": "Producto de prueba P2500 P2500",
   "cantidad": 10,
   "precio_base": "25.00",
   "descuento_pct": 0,
   "unitario": "25.00",
   "total": "250.00",
   "archivo_id": 1,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "250.00",
 "descuento": "0.00",
 "unidades": 10,
 "delivery": "0.00",
 "total": "250.00",
 "fecha_estimada": "23/12/2026",
 "adelanto_permitido": false,
 "adelanto": "125.00"
}
```
