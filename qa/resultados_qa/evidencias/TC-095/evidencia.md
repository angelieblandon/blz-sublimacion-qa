# TC-095 — Fronteras de los datos de entrega [campo=dirección, valor=201 caracteres]

| Campo | Valor |
|---|---|
| Historia | HU-012 |
| Riesgo | R-05 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:46 |
| Duración | 0.17 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** Rosa confirma con dirección igual a 201 caracteres
- **Resultado esperado:** responde 422 DIRECCION_INVALIDA

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 422 DIRECCION_INVALIDA | ✅ Cumple | 422 DIRECCION_INVALIDA |

**Notas:** direccion de 201 caracteres

## Registro de ejecución


**1. Rosa (clienta) → `POST /api/pedidos` → 422**


Petición:
```json
{
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "modalidad": "delivery",
 "distrito": "Miraflores",
 "direccion": "Av. xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
}
```
Respuesta:
```json
{
 "codigo": "DIRECCION_INVALIDA",
 "mensaje": "La dirección debe tener de 5 a 200 caracteres.",
 "campo": "direccion"
}
```
