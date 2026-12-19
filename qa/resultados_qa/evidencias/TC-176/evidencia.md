# TC-176 — Evento procesado dos veces

| Campo | Valor |
|---|---|
| Historia | HU-022 |
| Riesgo | R-09 (P3) |
| Técnica | CONC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:51:03 |
| Duración | 0.20 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** el aviso "pago validado" del pedido "BLZ-2026-000001" se procesa dos veces
- **Resultado esperado:** Rosa recibe un solo correo

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Rosa recibe un solo correo | ✅ Cumple | 1 |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 252.60)
- 🔧 *Preparación:* Pago adelanto registrado para BLZ-2026-000001 (S/ 126.30)
- 🔧 *Preparación:* Administradora validó el pago adelanto de BLZ-2026-000001
- 🔧 *Preparación:* Aviso del evento 3 ("pago validado") reprocesado
- 🔧 *Preparación:* Aviso del evento 3 ("pago validado") reprocesado
