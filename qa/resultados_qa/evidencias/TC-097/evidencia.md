# TC-097 — Fronteras de los datos de entrega [campo=celular, valor="98765432"]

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
- **Pasos:** Rosa confirma con celular igual a "98765432"
- **Resultado esperado:** responde 422 CELULAR_INVALIDO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 422 CELULAR_INVALIDO | ✅ Cumple | 422 CELULAR_INVALIDO |

**Notas:** celular de 8 caracteres

## Registro de ejecución


**1. Rosa (clienta) → `POST /api/pedidos` → 422**


Petición:
```json
{
 "receptor": "Rosa Díaz",
 "celular": "98765432",
 "modalidad": "delivery",
 "distrito": "Miraflores",
 "direccion": "Av. Larco 123, dpto. 402"
}
```
Respuesta:
```json
{
 "codigo": "CELULAR_INVALIDO",
 "mensaje": "El celular debe tener 9 dígitos y empezar con 9.",
 "campo": "celular"
}
```
