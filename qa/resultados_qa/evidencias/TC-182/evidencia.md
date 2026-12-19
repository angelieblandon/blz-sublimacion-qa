# TC-182 — Rango inválido y filtro sin resultados

| Campo | Valor |
|---|---|
| Historia | HU-023 |
| Riesgo | R-10 (P3) |
| Técnica | EG |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:53:13 |
| Duración | 0.12 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** 1) filtra del 15/12/2026 al 01/12/2026 2) filtra por el cliente "zzzz"
- **Resultado esperado:** 1) responde 422 RANGO_INVALIDO 2) ve "No hay pedidos con estos filtros"

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 422 RANGO_INVALIDO | ✅ Cumple | 422 RANGO_INVALIDO |
| 2 | Muestra "No hay pedidos con estos filtros" | ✅ Cumple | No hay pedidos con estos filtros |

## Registro de ejecución

- 🔧 *Preparación:* 2 pedido(s) sembrado(s) en EN_PRODUCCION

**1. Administradora → `GET /api/admin/pedidos?desde=15/12/2026&hasta=01/12/2026` → 422**

Respuesta:
```json
{
 "codigo": "RANGO_INVALIDO",
 "mensaje": "La fecha de inicio no puede ser posterior a la de fin.",
 "campo": "desde"
}
```

**2. Administradora → `GET /api/admin/pedidos?cliente=zzzz` → 200**

Respuesta:
```json
{
 "pedidos": [],
 "pagina": 1,
 "total": 0,
 "mensaje": "No hay pedidos con estos filtros"
}
```
