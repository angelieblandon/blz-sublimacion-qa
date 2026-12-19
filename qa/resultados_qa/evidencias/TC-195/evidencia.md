# TC-195 — Inyección SQL en el filtro de cliente del panel

| Campo | Valor |
|---|---|
| Historia | TRANSVERSAL |
| Riesgo | R-03 (P1) |
| Técnica | SEC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:53 |
| Duración | 0.15 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Administradora con sesión; 8 pedidos
- **Pasos:** Filtra por cliente "' OR '1'='1"
- **Resultado esperado:** 200 con 0 resultados y "No hay pedidos con estos filtros"; no se devuelven todos los pedidos ni hay error 500

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 200 con 0 resultados y "No hay pedidos con estos filtros" | ✅ Cumple | 200 total=0 |

## Registro de ejecución

- 🔧 *Preparación:* 8 pedido(s) sembrado(s) en EN_PRODUCCION

**1. Administradora → `GET /api/admin/pedidos?cliente=' OR '1'='1` → 200**

Respuesta:
```json
{
 "pedidos": [],
 "pagina": 1,
 "total": 0,
 "mensaje": "No hay pedidos con estos filtros"
}
```
