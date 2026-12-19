# TC-038 — Disponibilidad según stock [stock=1]

| Campo | Valor |
|---|---|
| Historia | HU-005 |
| Riesgo | R-08 (P2) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:59 |
| Duración | 0.13 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** el producto "Taza mágica" con stock 1
- **Pasos:** un visitante abre su detalle
- **Resultado esperado:** el producto se muestra como "Disponible"

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | El producto se muestra como "Disponible" | ✅ Cumple | Disponible |

## Registro de ejecución

- 🔧 *Preparación:* Stock de "Taza mágica 11 oz" fijado en 1

**1. Visitante → `GET /api/productos/4` → 200**

Respuesta:
```json
{
 "id": 4,
 "nombre": "Taza mágica",
 "categoria": "Taza mágica",
 "precio_desde": "30.00",
 "estado": "Disponible",
 "descripcion": "Taza que revela el diseño con el calor, 11 oz. Área de 20 × 9 cm.",
 "area_impresion": {
  "ancho": 800,
  "alto": 400
 },
 "variantes": [
  {
   "id": 20,
   "atributos": {
    "capacidad": "11 oz"
   },
   "precio": "30.00",
   "disponible": true,
   "stock": 1
  }
 ],
 "atributos": {
  "capacidad": [
   "11 oz"
  ]
 }
}
```
