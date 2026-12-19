# TC-107 — Distrito sin cobertura y recojo en tienda

| Campo | Valor |
|---|---|
| Historia | HU-013 |
| Riesgo | R-01 (P1) |
| Técnica | EG |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:30 |
| Duración | 0.20 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** 1) Rosa elige delivery a "Pachacámac" 2) elige recojo en tienda
- **Resultado esperado:** 1) responde 422 DISTRITO_SIN_COBERTURA 2) el costo de envío es S/ 0.00

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Pachacámac responde 422 DISTRITO_SIN_COBERTURA | ✅ Cumple | 422 DISTRITO_SIN_COBERTURA |
| 2 | Con recojo en tienda el envío es S/ 0.00 | ✅ Cumple | 0.00 |

## Registro de ejecución


**1. Rosa (clienta) → `GET /api/carrito?modalidad=delivery&distrito=Pachacámac` → 422**

Respuesta:
```json
{
 "codigo": "DISTRITO_SIN_COBERTURA",
 "mensaje": "No tenemos delivery a ese distrito. Puedes recoger en tienda.",
 "campo": "distrito"
}
```

**2. Rosa (clienta) → `GET /api/carrito?modalidad=recojo` → 200**

Respuesta:
```json
{
 "lineas": [
  {
   "id": 1,
   "variante_id": 19,
   "descripcion": "Taza blanca 11 oz",
   "cantidad": 2,
   "precio_base": "22.00",
   "descuento_pct": 0,
   "unitario": "22.00",
   "total": "44.00",
   "archivo_id": 1,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "44.00",
 "descuento": "0.00",
 "unidades": 2,
 "delivery": "0.00",
 "total": "44.00",
 "fecha_estimada": "23/12/2026",
 "adelanto_permitido": false,
 "adelanto": "22.00"
}
```
