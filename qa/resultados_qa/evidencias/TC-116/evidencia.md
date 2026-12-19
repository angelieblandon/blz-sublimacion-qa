# TC-116 — Pedido ajeno y motivo faltante

| Campo | Valor |
|---|---|
| Historia | HU-014 |
| Riesgo | R-04 (P1) |
| Técnica | SEC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:38 |
| Duración | 0.18 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** 1) Carlos intenta cancelar el pedido "BLZ-2026-000001" de Rosa 2) Rosa cancela con el motivo "Otro" y el texto "No sé"
- **Resultado esperado:** 1) responde 404 NO_ENCONTRADO 2) responde 422 MOTIVO_INVALIDO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Carlos recibe 404 NO_ENCONTRADO | ✅ Cumple | 404 |
| 2 | Rosa con "Otro" y el texto "No sé" recibe 422 MOTIVO_INVALIDO | ✅ Cumple | 422 MOTIVO_INVALIDO |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (2 Taza blanca; total S/ 44.00)

**1. Carlos (cliente) → `POST /api/pedidos/BLZ-2026-000001/cancelar` → 404**


Petición:
```json
{
 "motivo": "Ya no lo necesito"
}
```
Respuesta:
```json
{
 "codigo": "NO_ENCONTRADO",
 "mensaje": "Pedido no encontrado."
}
```

**2. Rosa (clienta) → `POST /api/pedidos/BLZ-2026-000001/cancelar` → 422**


Petición:
```json
{
 "motivo": "Otro",
 "texto": "No sé"
}
```
Respuesta:
```json
{
 "codigo": "MOTIVO_INVALIDO",
 "mensaje": "Cuéntanos el motivo en 10 a 200 caracteres.",
 "campo": "texto"
}
```
