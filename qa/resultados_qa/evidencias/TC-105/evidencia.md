# TC-105 — Fronteras del delivery gratis y del plazo [subtotal=1543.50, unidades=49]

| Campo | Valor |
|---|---|
| Historia | HU-013 |
| Riesgo | R-01 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:30 |
| Duración | 0.19 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** un carrito con subtotal 1543.50 y 49 unidades, confirmado el sábado 19/12/2026
- **Pasos:** elige delivery a "Lince" (Zona 1)
- **Resultado esperado:** el delivery cuesta 0.00 y la fecha estimada es 23/12/2026

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Subtotal S/ 1543.50 con 49 unidades | ✅ Cumple | ["1543.50", 49] |
| 2 | El delivery cuesta S/ 0.00 y la fecha estimada es 23/12/2026 | ✅ Cumple | ["0.00", "23/12/2026"] |

## Registro de ejecución

- 🔧 *Preparación:* Carrito preparado: subtotal esperado S/ 1543.50, 49 unidades

**1. Rosa (clienta) → `GET /api/carrito?modalidad=delivery&distrito=Lince` → 200**

Respuesta:
```json
{
 "lineas": [
  {
   "id": 1,
   "variante_id": 2,
   "descripcion": "Polo blanco M",
   "cantidad": 49,
   "precio_base": "35.00",
   "descuento_pct": 10,
   "unitario": "31.50",
   "total": "1543.50",
   "archivo_id": 1,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "1543.50",
 "descuento": "171.50",
 "unidades": 49,
 "delivery": "0.00",
 "total": "1543.50",
 "fecha_estimada": "23/12/2026",
 "adelanto_permitido": true,
 "adelanto": "771.75"
}
```
