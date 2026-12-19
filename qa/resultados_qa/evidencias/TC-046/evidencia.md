# TC-046 — Fronteras del precio [precio=12.345]

| Campo | Valor |
|---|---|
| Historia | HU-006 |
| Riesgo | R-08 (P2) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:51:01 |
| Duración | 0.14 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** la administradora guarda una variante con precio 12.345
- **Resultado esperado:** responde 422 PRECIO_INVALIDO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 422 PRECIO_INVALIDO | ✅ Cumple | 422 PRECIO_INVALIDO |

## Registro de ejecución


**1. Administradora → `PATCH /api/admin/variantes/19` → 422**


Petición:
```json
{
 "precio": "12.345"
}
```
Respuesta:
```json
{
 "codigo": "PRECIO_INVALIDO",
 "mensaje": "Ingresa un monto de 0.01 a 9999.99 con hasta 2 decimales.",
 "campo": "precio"
}
```
