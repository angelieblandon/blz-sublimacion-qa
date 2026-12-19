# TC-139 — Estados en los que se acepta el saldo [estado=Entregado]

| Campo | Valor |
|---|---|
| Historia | HU-017 |
| Riesgo | R-02 (P1) |
| Técnica | TE |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:35 |
| Duración | 0.25 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** un pedido con adelanto validado en "Entregado"
- **Pasos:** Rosa registra el saldo
- **Resultado esperado:** responde 409 ESTADO_NO_PERMITE_PAGO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 409 ESTADO_NO_PERMITE_PAGO | ✅ Cumple | 409 ESTADO_NO_PERMITE_PAGO |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 237.60)
- 🔧 *Preparación:* Pago adelanto registrado para BLZ-2026-000001 (S/ 118.80)
- 🔧 *Preparación:* Administradora validó el pago adelanto de BLZ-2026-000001
- 🔧 *Preparación:* Administradora: aprobar en BLZ-2026-000001
- 🔧 *Preparación:* Administradora: avanzar en BLZ-2026-000001
- 🔧 *Preparación:* Pago saldo registrado para BLZ-2026-000001 (S/ 118.80)
- 🔧 *Preparación:* Administradora validó el pago saldo de BLZ-2026-000001
- 🔧 *Preparación:* Administradora: avanzar en BLZ-2026-000001

**1. Rosa (clienta) → `POST /api/pedidos/BLZ-2026-000001/pagos` → 409**


Petición:
```json
{
 "tipo": "saldo",
 "medio": "Plin",
 "operacion": "PL723950018",
 "comprobante_id": 4
}
```
Respuesta:
```json
{
 "codigo": "ESTADO_NO_PERMITE_PAGO",
 "mensaje": "Este pedido no admite un pago en su estado actual.",
 "estado_actual": "Entregado"
}
```
