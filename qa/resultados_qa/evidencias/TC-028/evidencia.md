# TC-028 — Respuestas por rol y por dueño del recurso [quien=un visitante sin sesión, recurso="Mis pedidos"]

| Campo | Valor |
|---|---|
| Historia | HU-004 |
| Riesgo | R-03 (P1) |
| Técnica | TD |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:47 |
| Duración | 0.20 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** un visitante sin sesión
- **Pasos:** pide "Mis pedidos"
- **Resultado esperado:** responde 401 NO_AUTENTICADO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 401 NO_AUTENTICADO | ✅ Cumple | 401 NO_AUTENTICADO |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (2 Taza blanca; total S/ 44.00)
- 🔧 *Preparación:* Pago total registrado para BLZ-2026-000001 (S/ 44.00)

**1. Visitante → `GET /api/pedidos` → 401**

Respuesta:
```json
{
 "codigo": "NO_AUTENTICADO",
 "mensaje": "Inicia sesión para continuar."
}
```
