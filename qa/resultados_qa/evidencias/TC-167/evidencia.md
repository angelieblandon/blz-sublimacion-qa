# TC-167 — Paginación de "Mis pedidos" [total=10, pagina=1]

| Campo | Valor |
|---|---|
| Historia | HU-021 |
| Riesgo | R-03 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:51 |
| Duración | 0.15 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Rosa tiene 10 pedidos
- **Pasos:** abre la página 1
- **Resultado esperado:** ve 10 pedidos

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | La página 1 muestra 10 pedidos | ✅ Cumple | 10 |

## Registro de ejecución

- 🔧 *Preparación:* 10 pedidos sembrados para Rosa

**1. Rosa (clienta) → `GET /api/pedidos?pagina=1` → 200**

Respuesta:
```json
{
 "pedidos": [
  {
   "codigo": "BLZ-2026-000010",
   "fecha": "19/12/2026 09:00",
   "total": "22.00",
   "estado": "En producción"
  },
  {
   "codigo": "BLZ-2026-000009",
   "fecha": "19/12/2026 09:00",
   "total": "22.00",
   "estado": "En producción"
  },
  {
   "codigo": "BLZ-2026-000008",
   "fecha": "19/12/2026 09:00",
   "total": "22.00",
   "estado": "En producción"
  },
  {
   "codigo": "BLZ-2026-000007",
   "fecha": "19/12/2026 09:00",
   "total": "22.00",
   "estado": "En producción"
  },
  {
   "codigo": "BLZ-2026-000006",
   "fecha": "19/12/2026 09:00",
   "total": "22.00",
   "estado": "En producción"
  },
  {
   "codigo": "BLZ-2026-000005",
   "fecha": "19/12/2026 09:00",
   "total": "22.00",
   "estado": "En producción"
  },
  {
   "codigo": "BLZ-2026-000004",
   "fecha": "19/12/2026 09:00",
   "total": "22.00",
   "estado": "En producción"
  },
  {
   "codigo": "BLZ-2026-000003",
   "fecha": "19/12/2026 09:00",
   "total": "22.00",
   "estado": "En producción"
  },
  {
   "codigo": "BLZ-2026-000002",
   "fecha": "19/12/2026 09:00",
   "total": "22.00",
   "estado": "En producción"
  },
  {
   "codigo": "BLZ-2026-000001",
   "fecha": "19/12/2026 09:00",
   "total": "22.00",
   "estado": "En producción"
  }
 ],
 "pagina": 1,
 "total": 10
}
```
