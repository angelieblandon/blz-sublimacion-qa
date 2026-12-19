# TC-123 — Fronteras del pago [unidades=12, tipo=total, operacion=YP8451230000000000000, bytes=300000]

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
- **Pasos:** registra un pago total con operación "YP8451230000000000000" y comprobante de 300000 bytes
- **Resultado esperado:** responde 422 OPERACION_INVALIDA

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 422 OPERACION_INVALIDA | ✅ Cumple | 422 OPERACION_INVALIDA |

**Notas:** Operación de 21 caracteres; comprobante de 300000 bytes

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 237.60)

**1. Rosa (clienta) → `POST /api/archivos` → 201**


Petición:
```json
{
 "archivo": "yape.jpg (300000 bytes)",
 "proposito": "comprobante"
}
```
Respuesta:
```json
{
 "id": 2,
 "nombre": "yape.jpg",
 "tipo": "jpg",
 "bytes": 300000,
 "ancho": 600,
 "alto": 800
}
```

**2. Rosa (clienta) → `POST /api/pedidos/BLZ-2026-000001/pagos` → 422**


Petición:
```json
{
 "tipo": "total",
 "medio": "Yape",
 "operacion": "YP8451230000000000000",
 "comprobante_id": 2
}
```
Respuesta:
```json
{
 "codigo": "OPERACION_INVALIDA",
 "mensaje": "El número de operación debe tener de 6 a 20 letras o números.",
 "campo": "operacion"
}
```
