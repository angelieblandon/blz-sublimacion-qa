# TC-137 — Estados en los que se acepta el saldo [estado=Diseño en revisión]

| Campo | Valor |
|---|---|
| Historia | HU-017 |
| Riesgo | R-02 (P1) |
| Técnica | TE |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:35 |
| Duración | 0.21 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** un pedido con adelanto validado en "Diseño en revisión"
- **Pasos:** Rosa registra el saldo
- **Resultado esperado:** responde 201

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 201 | ✅ Cumple | 201  |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 237.60)
- 🔧 *Preparación:* Pago adelanto registrado para BLZ-2026-000001 (S/ 118.80)
- 🔧 *Preparación:* Administradora validó el pago adelanto de BLZ-2026-000001

**1. Rosa (clienta) → `POST /api/pedidos/BLZ-2026-000001/pagos` → 201**


Petición:
```json
{
 "tipo": "saldo",
 "medio": "Plin",
 "operacion": "PL159260013",
 "comprobante_id": 3
}
```
Respuesta:
```json
{
 "id": 2,
 "tipo": "saldo",
 "medio": "Plin",
 "operacion": "PL159260013",
 "monto": "118.80",
 "estado": "Por validar",
 "pedido": {
  "codigo": "BLZ-2026-000001",
  "estado": "Diseño en revisión",
  "version": 4
 }
}
```
