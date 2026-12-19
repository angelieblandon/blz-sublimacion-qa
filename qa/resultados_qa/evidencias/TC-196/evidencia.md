# TC-196 — Petición sin protección CSRF

| Campo | Valor |
|---|---|
| Historia | TRANSVERSAL |
| Riesgo | R-03 (P1) |
| Técnica | SEC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:53 |
| Duración | 0.16 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Rosa con sesión iniciada
- **Pasos:** Se envía la confirmación de pedido desde otro origen, sin el token anti-CSRF
- **Resultado esperado:** 403 CSRF_INVALIDO; no se crea el pedido

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 403 CSRF_INVALIDO | ✅ Cumple | 403 CSRF_INVALIDO |
| 2 | No se crea el pedido | ✅ Cumple | 0 |

## Registro de ejecución


**1. Rosa (clienta) → `POST /api/pedidos` → 403**

Cabeceras: `Origin: https://sitio-malicioso.test`, `X-CSRF-Token: (omitido)`

Petición:
```json
{
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "modalidad": "recojo"
}
```
Respuesta:
```json
{
 "codigo": "CSRF_INVALIDO",
 "mensaje": "Solicitud no válida. Recarga la página e inténtalo de nuevo."
}
```

**2. Rosa (clienta) → `GET /api/pedidos` → 200**

Respuesta:
```json
{
 "pedidos": [],
 "pagina": 1,
 "total": 0,
 "mensaje": "Aún no tienes pedidos"
}
```
