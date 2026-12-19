# TC-125 — Fronteras del pago [unidades=12, tipo=total, operacion=YP845123, bytes=5242881]

| Campo | Valor |
|---|---|
| Historia | HU-015 |
| Riesgo | R-02 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:32 |
| Duración | 0.18 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** un pedido de Rosa en "Pendiente de pago" con 12 unidades
- **Pasos:** registra un pago total con operación "YP845123" y comprobante de 5242881 bytes
- **Resultado esperado:** responde 422 ARCHIVO_MUY_GRANDE

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 422 ARCHIVO_MUY_GRANDE | ✅ Cumple | 422 ARCHIVO_MUY_GRANDE |

**Notas:** Operación de 8 caracteres; comprobante de 5242881 bytes

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 237.60)

**1. Rosa (clienta) → `POST /api/archivos` → 422**


Petición:
```json
{
 "archivo": "comprobante.pdf (5242881 bytes)",
 "proposito": "comprobante"
}
```
Respuesta:
```json
{
 "codigo": "ARCHIVO_MUY_GRANDE",
 "mensaje": "El archivo supera el máximo de 5 MB.",
 "campo": "archivo"
}
```
