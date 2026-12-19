# TC-088 — Fronteras de líneas y cantidades [lineas=1, accion=cambia la cantidad de 11 a 12]

| Campo | Valor |
|---|---|
| Historia | HU-011 |
| Riesgo | R-01 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:29 |
| Duración | 0.16 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** el carrito de Rosa con 1 líneas
- **Pasos:** cambia la cantidad de 11 a 12
- **Resultado esperado:** responde 200 y aplica 10 % de descuento

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | De 11 a 12 responde 200 y aplica 10 % de descuento | ✅ Cumple | 200 10 % |

## Registro de ejecución

- 🔧 *Preparación:* Carrito con 1 línea(s)

**1. Rosa (clienta) → `PATCH /api/carrito/lineas/1` → 200**


Petición:
```json
{
 "cantidad": 12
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
   "cantidad": 12,
   "precio_base": "22.00",
   "descuento_pct": 10,
   "unitario": "19.80",
   "total": "237.60",
   "archivo_id": 1,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "237.60",
 "descuento": "26.40",
 "unidades": 12
}
```
