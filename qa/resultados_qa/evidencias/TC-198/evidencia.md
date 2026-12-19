# TC-198 — Historial inalterable (RNF-014)

| Campo | Valor |
|---|---|
| Historia | TRANSVERSAL |
| Riesgo | R-04 (P1) |
| Técnica | SEC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:43 |
| Duración | 0.21 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Pedido con 3 eventos
- **Pasos:** La administradora intenta editar y borrar un evento por API
- **Resultado esperado:** 405 en ambos casos; el historial no cambia

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Editar y borrar un evento responden 405 | ✅ Cumple | [405, 405] |
| 2 | El historial no cambia | ✅ Cumple | Pedido confirmado |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 237.60)
- 🔧 *Preparación:* Pago total registrado para BLZ-2026-000001 (S/ 237.60)
- 🔧 *Preparación:* Administradora validó el pago total de BLZ-2026-000001

**1. Administradora → `PUT /api/admin/eventos/1` → 405**


Petición:
```json
{
 "accion": "Editado"
}
```
Respuesta:
```json
{
 "detail": "Method Not Allowed"
}
```

**2. Administradora → `DELETE /api/admin/eventos/1` → 405**

Respuesta:
```json
{
 "detail": "Method Not Allowed"
}
```

**3. Administradora → `GET /api/admin/eventos/1` → 200**

Respuesta:
```json
{
 "id": 1,
 "pedido_id": 1,
 "fecha": "2026-12-19T14:00:00+00:00",
 "usuario": "Rosa Díaz Quispe",
 "desde": null,
 "hacia": "PENDIENTE_PAGO",
 "accion": "Pedido confirmado",
 "comentario": null
}
```
