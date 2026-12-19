# TC-152 — Qué se puede cambiar al corregir [cambio=sin cambiar archivo ni texto]

| Campo | Valor |
|---|---|
| Historia | HU-019 |
| Riesgo | R-04 (P1) |
| Técnica | TD |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:40 |
| Duración | 0.22 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** el pedido de Rosa en "Diseño observado"
- **Pasos:** reenvía sin cambiar archivo ni texto
- **Resultado esperado:** responde 422 SIN_CAMBIOS

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 422 SIN_CAMBIOS | ✅ Cumple | 422 SIN_CAMBIOS |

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
 "version": 4
}
```
Respuesta:
```json
{
 "codigo": "SIN_CAMBIOS",
 "mensaje": "Cambia el archivo o el texto antes de reenviar."
}
```
