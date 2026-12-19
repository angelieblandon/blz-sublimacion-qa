# TC-118 — Pagar el adelanto con Yape

| Campo | Valor |
|---|---|
| Historia | HU-015 |
| Riesgo | R-02 (P1) |
| Técnica | EP |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:31 |
| Duración | 0.19 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** el pedido "BLZ-2026-000001" de Rosa con 12 tazas, total S/ 252.60, en "Pendiente de pago"
- **Pasos:** elige adelanto, medio "Yape", operación "YP84512309" y sube "yape.jpg" de 300 KB
- **Resultado esperado:** responde 201 con un pago de S/ 126.30 tipo "adelanto" en estado "Por validar"; el pedido pasa a "Pago por validar"

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 201 con un pago de S/ 126.30 tipo "adelanto" en "Por validar" | ✅ Cumple | 201 126.30 Por validar |
| 2 | El pedido pasa a "Pago por validar" | ✅ Cumple | Pago por validar |

## Registro de ejecución


**1. Rosa (clienta) → `POST /api/login` → 200**


Petición:
```json
{
 "correo": "rosa.diaz@correo.test",
 "contrasena": "***"
}
```
Respuesta:
```json
{
 "usuario": {
  "id": 1,
  "nombres": "Rosa",
  "apellidos": "Díaz Quispe",
  "correo": "rosa.diaz@correo.test",
  "rol": "cliente"
 },
 "csrf": "***"
}
```
Cookie de sesión emitida (valor oculto); atributos: HttpOnly, Secure, SameSite=lax
- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 252.60)

**2. Rosa (clienta) → `POST /api/archivos` → 201**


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

**3. Rosa (clienta) → `POST /api/pedidos/BLZ-2026-000001/pagos` → 201**


Petición:
```json
{
 "tipo": "adelanto",
 "medio": "Yape",
 "operacion": "YP84512309",
 "comprobante_id": 2
}
```
Respuesta:
```json
{
 "id": 1,
 "tipo": "adelanto",
 "medio": "Yape",
 "operacion": "YP84512309",
 "monto": "126.30",
 "estado": "Por validar",
 "pedido": {
  "codigo": "BLZ-2026-000001",
  "estado": "Pago por validar",
  "version": 2
 }
}
```
