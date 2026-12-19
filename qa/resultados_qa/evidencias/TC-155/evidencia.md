# TC-155 — Qué se puede cambiar al corregir [cambio=la cantidad de 12 a 20]

| Campo | Valor |
|---|---|
| Historia | HU-019 |
| Riesgo | R-04 (P1) |
| Técnica | TD |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:41 |
| Duración | 0.21 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** el pedido de Rosa en "Diseño observado"
- **Pasos:** reenvía la cantidad de 12 a 20
- **Resultado esperado:** responde 422 CAMPO_NO_EDITABLE

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 422 CAMPO_NO_EDITABLE | ✅ Cumple | 422 CAMPO_NO_EDITABLE |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 237.60)
- 🔧 *Preparación:* Pago total registrado para BLZ-2026-000001 (S/ 237.60)
- 🔧 *Preparación:* Administradora validó el pago total de BLZ-2026-000001
- 🔧 *Preparación:* Administradora: observar en BLZ-2026-000001

**1. Rosa (clienta) → `POST /api/pedidos/BLZ-2026-000001/correccion` → 422**


Petición:
```json
{
 "linea_id": 1,
 "version": 4,
 "cantidad": 20
}
```
Respuesta:
```json
{
 "codigo": "CAMPO_NO_EDITABLE",
 "mensaje": "Al corregir solo puedes cambiar el archivo y el texto.",
 "campo": "cantidad"
}
```
