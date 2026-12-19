# TC-132 — Fronteras del motivo de rechazo [largo=301]

| Campo | Valor |
|---|---|
| Historia | HU-016 |
| Riesgo | R-02 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:34 |
| Duración | 0.21 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** la administradora rechaza el pago con un motivo de 301 caracteres
- **Resultado esperado:** responde 422 MOTIVO_INVALIDO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 422 MOTIVO_INVALIDO | ✅ Cumple | 422 MOTIVO_INVALIDO |

**Notas:** Motivo de 301 caracteres

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 252.60)
- 🔧 *Preparación:* Pago adelanto registrado para BLZ-2026-000001 (S/ 126.30)

**1. Administradora → `POST /api/admin/pagos/1/rechazar` → 422**


Petición:
```json
{
 "motivo": "Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coincide Monto no coin",
 "version": 2
}
```
Respuesta:
```json
{
 "codigo": "MOTIVO_INVALIDO",
 "mensaje": "El motivo debe tener de 10 a 300 caracteres.",
 "campo": "motivo"
}
```
