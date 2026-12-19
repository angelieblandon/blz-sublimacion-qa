# TC-169 — Pedido ajeno y comentario con HTML

| Campo | Valor |
|---|---|
| Historia | HU-021 |
| Riesgo | R-03 (P1) |
| Técnica | SEC |
| Tipo de ejecución | UI |
| Fecha de ejecución | 19/12/2026 14:50:51 |
| Duración | 1.59 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** un comentario de observación "<script>alert(1)</script> revisa el logo"
- **Pasos:** 1) Carlos abre "BLZ-2026-000001" 2) Rosa abre el detalle
- **Resultado esperado:** 1) responde 404 NO_ENCONTRADO 2) el comentario se muestra como texto y no se ejecuta ningún script

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Carlos abre BLZ-2026-000001: 404 NO_ENCONTRADO | ✅ Cumple | 404 |
| 2 | El comentario se muestra como texto | ✅ Cumple | ["Yape 237.60", "S/ 237.60", "<script>alert(1)</script> revisa el logo"] |
| 3 | No se ejecuta ningún script | ✅ Cumple | etiquetas script: 0; diálogos: 0 |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 237.60)
- 🔧 *Preparación:* Pago total registrado para BLZ-2026-000001 (S/ 237.60)
- 🔧 *Preparación:* Administradora validó el pago total de BLZ-2026-000001
- 🔧 *Preparación:* Administradora: observar en BLZ-2026-000001

**1. Carlos (cliente) → `POST /api/login` → 200**


Petición:
```json
{
 "correo": "carlos.quispe@correo.test",
 "contrasena": "***"
}
```
Respuesta:
```json
{
 "usuario": {
  "id": 2,
  "nombres": "Carlos",
  "apellidos": "Quispe Ramos",
  "correo": "carlos.quispe@correo.test",
  "rol": "cliente"
 },
 "csrf": "***"
}
```
Cookie de sesión emitida (valor oculto); atributos: HttpOnly, Secure, SameSite=lax

**2. Carlos (cliente) → `GET /api/pedidos/BLZ-2026-000001` → 404**

Respuesta:
```json
{
 "codigo": "NO_ENCONTRADO",
 "mensaje": "Pedido no encontrado."
}
```

## Capturas

![historial_con_html.png](historial_con_html.png)
