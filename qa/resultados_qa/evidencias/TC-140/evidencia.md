# TC-140 — Entrega sin saldo y pedido pagado al 100 %

| Campo | Valor |
|---|---|
| Historia | HU-017 |
| Riesgo | R-02 (P1) |
| Técnica | EG |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:35 |
| Duración | 0.26 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** un pedido con adelanto validado y saldo "Por validar", en "Listo para entrega"; un pedido pagado al 100 %
- **Pasos:** 1) la administradora lo avanza a "Entregado" 2) Rosa intenta registrar un saldo
- **Resultado esperado:** 1) responde 409 SALDO_PENDIENTE 2) responde 409 SIN_SALDO_PENDIENTE

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Con el saldo "Por validar", avanzar a "Entregado" responde 409 SALDO_PENDIENTE | ✅ Cumple | 409 SALDO_PENDIENTE |
| 2 | En un pedido pagado al 100 %, registrar un saldo responde 409 SIN_SALDO_PENDIENTE | ✅ Cumple | 409 SIN_SALDO_PENDIENTE |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 237.60)
- 🔧 *Preparación:* Pago adelanto registrado para BLZ-2026-000001 (S/ 118.80)
- 🔧 *Preparación:* Administradora validó el pago adelanto de BLZ-2026-000001
- 🔧 *Preparación:* Administradora: aprobar en BLZ-2026-000001
- 🔧 *Preparación:* Administradora: avanzar en BLZ-2026-000001
- 🔧 *Preparación:* Pago saldo registrado para BLZ-2026-000001 (S/ 118.80)

**1. Administradora → `POST /api/admin/pedidos/BLZ-2026-000001/avanzar` → 409**


Petición:
```json
{
 "hacia": "Entregado",
 "version": 6
}
```
Respuesta:
```json
{
 "codigo": "SALDO_PENDIENTE",
 "mensaje": "No se puede entregar: falta validar el saldo."
}
```
- 🔧 *Preparación:* Pedido BLZ-2026-000002 confirmado (12 Taza blanca; total S/ 237.60)
- 🔧 *Preparación:* Pago total registrado para BLZ-2026-000002 (S/ 237.60)
- 🔧 *Preparación:* Administradora validó el pago total de BLZ-2026-000002
- 🔧 *Preparación:* Administradora: aprobar en BLZ-2026-000002

**2. Rosa (clienta) → `POST /api/pedidos/BLZ-2026-000002/pagos` → 409**


Petición:
```json
{
 "tipo": "saldo",
 "medio": "Plin",
 "operacion": "PL122580022",
 "comprobante_id": 6
}
```
Respuesta:
```json
{
 "codigo": "SIN_SALDO_PENDIENTE",
 "mensaje": "Este pedido no tiene saldo pendiente."
}
```
