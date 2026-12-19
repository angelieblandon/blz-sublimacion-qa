# TC-080 — Fronteras de la cantidad y del descuento (polo de S/ 35.00) [cantidad=201]

| Campo | Valor |
|---|---|
| Historia | HU-010 |
| Riesgo | R-01 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:27 |
| Duración | 0.14 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** se cotizan 201 polos
- **Resultado esperado:** responde 422 CANTIDAD_FUERA_DE_RANGO con unitario — y total —

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 422 CANTIDAD_FUERA_DE_RANGO | ✅ Cumple | 422 CANTIDAD_FUERA_DE_RANGO |

## Registro de ejecución


**1. Visitante → `POST /api/cotizar` → 422**


Petición:
```json
{
 "variante_id": 2,
 "cantidad": 201
}
```
Respuesta:
```json
{
 "codigo": "CANTIDAD_FUERA_DE_RANGO",
 "mensaje": "La cantidad debe ser un número entero de 1 a 200. Para más de 200 unidades, escríbenos.",
 "campo": "cantidad"
}
```
