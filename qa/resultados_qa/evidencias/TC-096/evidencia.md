# TC-096 — Fronteras de los datos de entrega [campo=nombre receptor, valor="A"]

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
- **Pasos:** Rosa confirma con nombre receptor igual a "A"
- **Resultado esperado:** responde 422 NOMBRE_INVALIDO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 422 NOMBRE_INVALIDO | ✅ Cumple | 422 NOMBRE_INVALIDO |

**Notas:** receptor de 1 caracteres

## Registro de ejecución


**1. Rosa (clienta) → `POST /api/pedidos` → 422**


Petición:
```json
{
 "receptor": "A",
 "celular": "987654321",
 "modalidad": "delivery",
 "distrito": "Miraflores",
 "direccion": "Av. Larco 123, dpto. 402"
}
```
Respuesta:
```json
{
 "codigo": "NOMBRE_INVALIDO",
 "mensaje": "El nombre de quien recibe debe tener de 2 a 100 letras.",
 "campo": "receptor"
}
```
