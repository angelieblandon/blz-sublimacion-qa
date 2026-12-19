# TC-102 — Delivery con costo y fecha estimada

| Campo | Valor |
|---|---|
| Historia | HU-013 |
| Riesgo | R-01 (P1) |
| Técnica | EP |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:30 |
| Duración | 0.21 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Rosa con 11 tazas blancas (subtotal S/ 242.00)
- **Pasos:** elige delivery a "San Borja" el sábado 19/12/2026
- **Resultado esperado:** el costo de delivery es S/ 15.00 y el total S/ 257.00; la fecha estimada es el miércoles 23/12/2026

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Delivery S/ 15.00 y total S/ 257.00 | ✅ Cumple | ["242.00", "15.00", "257.00"] |
| 2 | Fecha estimada: miércoles 23/12/2026 | ✅ Cumple | 23/12/2026 |

## Registro de ejecución


**1. Rosa (clienta) → `GET /api/carrito?modalidad=delivery&distrito=San Borja` → 200**

Respuesta:
```json
{
 "lineas": [
  {
   "id": 1,
   "variante_id": 19,
   "descripcion": "Taza blanca 11 oz",
   "cantidad": 11,
   "precio_base": "22.00",
   "descuento_pct": 0,
   "unitario": "22.00",
   "total": "242.00",
   "archivo_id": 1,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "242.00",
 "descuento": "0.00",
 "unidades": 11,
 "delivery": "15.00",
 "total": "257.00",
 "fecha_estimada": "23/12/2026",
 "adelanto_permitido": false,
 "adelanto": "128.50"
}
```
