# TC-106 — Fronteras del delivery gratis y del plazo [subtotal=1487.50, unidades=50]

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

- **Precondición:** un carrito con subtotal 1487.50 y 50 unidades, confirmado el sábado 19/12/2026
- **Pasos:** elige delivery a "Lince" (Zona 1)
- **Resultado esperado:** el delivery cuesta 0.00 y la fecha estimada es 25/12/2026 (feriado, ver D-23)

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Subtotal S/ 1487.50 con 50 unidades | ✅ Cumple | ["1487.50", 50] |
| 2 | El delivery cuesta S/ 0.00 y la fecha estimada es 25/12/2026 | ✅ Cumple | ["0.00", "25/12/2026"] |

## Registro de ejecución

- 🔧 *Preparación:* Carrito preparado: subtotal esperado S/ 1487.50, 50 unidades

**1. Rosa (clienta) → `GET /api/carrito?modalidad=delivery&distrito=Lince` → 200**

Respuesta:
```json
{
 "lineas": [
  {
   "id": 1,
   "variante_id": 2,
   "descripcion": "Polo blanco M",
   "cantidad": 50,
   "precio_base": "35.00",
   "descuento_pct": 15,
   "unitario": "29.75",
   "total": "1487.50",
   "archivo_id": 1,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "1487.50",
 "descuento": "262.50",
 "unidades": 50,
 "delivery": "0.00",
 "total": "1487.50",
 "fecha_estimada": "25/12/2026",
 "adelanto_permitido": true,
 "adelanto": "743.75"
}
```
