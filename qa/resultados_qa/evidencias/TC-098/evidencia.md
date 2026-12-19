# TC-098 — Fronteras de los datos de entrega [campo=distrito, valor="Ancón"]

| Campo | Valor |
|---|---|
| Historia | HU-012 |
| Riesgo | R-05 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:46 |
| Duración | 0.16 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** Rosa confirma con distrito igual a "Ancón"
- **Resultado esperado:** responde 422 DISTRITO_SIN_COBERTURA

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 422 DISTRITO_SIN_COBERTURA | ✅ Cumple | 422 DISTRITO_SIN_COBERTURA |

**Notas:** distrito de 5 caracteres

## Registro de ejecución


**1. Rosa (clienta) → `POST /api/pedidos` → 422**


Petición:
```json
{
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "modalidad": "delivery",
 "distrito": "Ancón",
 "direccion": "Av. Larco 123, dpto. 402"
}
```
Respuesta:
```json
{
 "codigo": "DISTRITO_SIN_COBERTURA",
 "mensaje": "No tenemos delivery a ese distrito. Puedes recoger en tienda.",
 "campo": "distrito"
}
```
