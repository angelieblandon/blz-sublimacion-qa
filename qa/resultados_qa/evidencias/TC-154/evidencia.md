# TC-154 — Qué se puede cambiar al corregir [cambio=un archivo de 1499 px en su lado mayor]

| Campo | Valor |
|---|---|
| Historia | HU-019 |
| Riesgo | R-04 (P1) |
| Técnica | TD |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:41 |
| Duración | 0.22 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** el pedido de Rosa en "Diseño observado"
- **Pasos:** reenvía un archivo de 1499 px en su lado mayor
- **Resultado esperado:** responde 422 RESOLUCION_INSUFICIENTE

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 422 RESOLUCION_INSUFICIENTE | ✅ Cumple | 422 RESOLUCION_INSUFICIENTE |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 237.60)
- 🔧 *Preparación:* Pago total registrado para BLZ-2026-000001 (S/ 237.60)
- 🔧 *Preparación:* Administradora validó el pago total de BLZ-2026-000001
- 🔧 *Preparación:* Administradora: observar en BLZ-2026-000001

**1. Rosa (clienta) → `POST /api/archivos` → 422**


Petición:
```json
{
 "archivo": "diseño_1499.png (5979 bytes)",
 "proposito": "diseno"
}
```
Respuesta:
```json
{
 "codigo": "RESOLUCION_INSUFICIENTE",
 "mensaje": "La imagen debe medir al menos 1500 px en su lado mayor.",
 "campo": "archivo"
}
```
