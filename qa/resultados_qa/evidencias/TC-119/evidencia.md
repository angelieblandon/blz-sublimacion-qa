# TC-119 — Fronteras del pago [unidades=11, tipo=adelanto, operacion=YP845123, bytes=300000]

| Campo | Valor |
|---|---|
| Historia | HU-015 |
| Riesgo | R-02 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:31 |
| Duración | 0.17 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** un pedido de Rosa en "Pendiente de pago" con 11 unidades
- **Pasos:** registra un pago adelanto con operación "YP845123" y comprobante de 300000 bytes
- **Resultado esperado:** responde 422 ADELANTO_NO_PERMITIDO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 422 ADELANTO_NO_PERMITIDO | ✅ Cumple | 422 ADELANTO_NO_PERMITIDO |

**Notas:** Operación de 8 caracteres; comprobante de 300000 bytes

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (11 Taza blanca; total S/ 242.00)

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
 "tipo": "adelanto",
 "medio": "Yape",
 "operacion": "YP845123",
 "comprobante_id": 2
}
```
Respuesta:
```json
{
 "codigo": "ADELANTO_NO_PERMITIDO",
 "mensaje": "El adelanto solo aplica a pedidos de 12 unidades o más.",
 "campo": "tipo"
}
```
