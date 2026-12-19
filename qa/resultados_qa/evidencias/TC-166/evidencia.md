# TC-166 — Paginación de "Mis pedidos" [total=0, pagina=1]

| Campo | Valor |
|---|---|
| Historia | HU-021 |
| Riesgo | R-03 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:51 |
| Duración | 0.14 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Rosa tiene 0 pedidos
- **Pasos:** abre la página 1
- **Resultado esperado:** ve 0, con "Aún no tienes pedidos" pedidos

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | La página 1 muestra 0 pedidos | ✅ Cumple | 0 |
| 2 | Muestra "Aún no tienes pedidos" | ✅ Cumple | Aún no tienes pedidos |

## Registro de ejecución


**1. Rosa (clienta) → `GET /api/pedidos?pagina=1` → 200**

Respuesta:
```json
{
 "pedidos": [],
 "pagina": 1,
 "total": 0,
 "mensaje": "Aún no tienes pedidos"
}
```
