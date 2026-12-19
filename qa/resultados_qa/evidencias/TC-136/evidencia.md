# TC-136 — Estados en los que se acepta el saldo [estado=Pago por validar]

| Campo | Valor |
|---|---|
| Historia | HU-017 |
| Riesgo | R-02 (P1) |
| Técnica | TE |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:35 |
| Duración | 0.20 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** un pedido con adelanto validado en "Pago por validar"
- **Pasos:** Rosa registra el saldo
- **Resultado esperado:** responde 409 ESTADO_NO_PERMITE_PAGO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 409 ESTADO_NO_PERMITE_PAGO | ✅ Cumple | 409 ESTADO_NO_PERMITE_PAGO |

**Notas:** En "Pago por validar" el adelanto está registrado pero todavía no validado

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 237.60)
- 🔧 *Preparación:* Pago adelanto registrado para BLZ-2026-000001 (S/ 118.80)

**1. Rosa (clienta) → `POST /api/pedidos/BLZ-2026-000001/pagos` → 409**


Petición:
```json
{
 "tipo": "saldo",
 "medio": "Plin",
 "operacion": "PL480150011",
 "comprobante_id": 3
}
```
Respuesta:
```json
{
 "codigo": "ESTADO_NO_PERMITE_PAGO",
 "mensaje": "Este pedido no admite un pago en su estado actual.",
 "estado_actual": "Pago por validar"
}
```
