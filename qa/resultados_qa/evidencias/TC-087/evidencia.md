# TC-087 — Fronteras de líneas y cantidades [lineas=1, accion=cambia la cantidad de la línea a 0]

| Campo | Valor |
|---|---|
| Historia | HU-011 |
| Riesgo | R-01 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:29 |
| Duración | 0.17 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** el carrito de Rosa con 1 líneas
- **Pasos:** cambia la cantidad de la línea a 0
- **Resultado esperado:** responde 422 CANTIDAD_FUERA_DE_RANGO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Cambiar la cantidad a 0 responde 422 CANTIDAD_FUERA_DE_RANGO | ✅ Cumple | 422 CANTIDAD_FUERA_DE_RANGO |

## Registro de ejecución

- 🔧 *Preparación:* Carrito con 1 línea(s)

**1. Rosa (clienta) → `PATCH /api/carrito/lineas/1` → 422**


Petición:
```json
{
 "cantidad": 0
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
