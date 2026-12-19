# TC-090 — Dos pestañas editan el carrito

| Campo | Valor |
|---|---|
| Historia | HU-011 |
| Riesgo | R-01 (P1) |
| Técnica | CONC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:29 |
| Duración | 0.18 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Rosa abre su carrito en dos pestañas
- **Pasos:** en una cambia las tazas a 15 y en la otra a 20
- **Resultado esperado:** el carrito queda con 20 tazas, la última edición; al recargar ambas pestañas muestran 20

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | El carrito queda con 20 tazas, la última edición | ✅ Cumple | 20 |

## Registro de ejecución


**1. Rosa — pestaña 1 → `PATCH /api/carrito/lineas/1` → 200**


Petición:
```json
{
 "cantidad": 15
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
   "cantidad": 15,
   "precio_base": "22.00",
   "descuento_pct": 10,
   "unitario": "19.80",
   "total": "297.00",
   "archivo_id": 1,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "297.00",
 "descuento": "33.00",
 "unidades": 15
}
```

**2. Rosa — pestaña 2 → `PATCH /api/carrito/lineas/1` → 200**


Petición:
```json
{
 "cantidad": 20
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
   "cantidad": 20,
   "precio_base": "22.00",
   "descuento_pct": 10,
   "unitario": "19.80",
   "total": "396.00",
   "archivo_id": 1,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "396.00",
 "descuento": "44.00",
 "unidades": 20
}
```

**3. Rosa — recarga → `GET /api/carrito` → 200**

Respuesta:
```json
{
 "lineas": [
  {
   "id": 1,
   "variante_id": 19,
   "descripcion": "Taza blanca 11 oz",
   "cantidad": 20,
   "precio_base": "22.00",
   "descuento_pct": 10,
   "unitario": "19.80",
   "total": "396.00",
   "archivo_id": 1,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "396.00",
 "descuento": "44.00",
 "unidades": 20
}
```
