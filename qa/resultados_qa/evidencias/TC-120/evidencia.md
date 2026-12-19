# TC-120 — Fronteras del pago [unidades=12, tipo=adelanto, operacion=YP845123, bytes=300000]

| Campo | Valor |
|---|---|
| Historia | HU-015 |
| Riesgo | R-02 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:31 |
| Duración | 0.16 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** un pedido de Rosa en "Pendiente de pago" con 12 unidades
- **Pasos:** registra un pago adelanto con operación "YP845123" y comprobante de 300000 bytes
- **Resultado esperado:** responde 201

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 201 | ✅ Cumple | 201  |

**Notas:** Operación de 8 caracteres; comprobante de 300000 bytes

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

**2. Rosa (clienta) → `POST /api/pedidos/BLZ-2026-000001/pagos` → 201**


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
 "id": 1,
 "tipo": "adelanto",
 "medio": "Yape",
 "operacion": "YP845123",
 "monto": "118.80",
 "estado": "Por validar",
 "pedido": {
  "codigo": "BLZ-2026-000001",
  "estado": "Pago por validar",
  "version": 2
 }
}
```
