# TC-183 — Filtro parcial por cliente y paginación

| Campo | Valor |
|---|---|
| Historia | HU-023 |
| Riesgo | R-10 (P3) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:53:13 |
| Duración | 0.17 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** 25 pedidos de "Rosa Díaz"
- **Pasos:** filtra por "ROSA"
- **Resultado esperado:** la página 1 muestra 20 pedidos y la página 2 muestra 5

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | La página 1 muestra 20 pedidos y la página 2 muestra 5 | ✅ Cumple | [20, 5] |
| 2 | Todos son de "Rosa Díaz Quispe" | ✅ Cumple | null |

## Registro de ejecución

- 🔧 *Preparación:* 25 pedido(s) sembrado(s) en EN_PRODUCCION
- 🔧 *Preparación:* 3 pedido(s) sembrado(s) en EN_PRODUCCION

**1. Administradora → `GET /api/admin/pedidos?cliente=ROSA&pagina=1` → 200**

Respuesta:
```json
{
 "pedidos": [
  {
   "codigo": "BLZ-2026-000025",
   "fecha": "19/12/2026 09:00",
   "cliente": "Rosa Díaz Quispe",
   "total": "22.00",
   "estado": "En producción"
  },
  {
   "codigo": "BLZ-2026-000024",
   "fecha": "19/12/2026 09:00",
   "cliente": "Rosa Díaz Quispe",
   "total": "22.00",
   "estado": "En producción"
  },
  {
   "codigo": "BLZ-2026-000023",
   "fecha": "19/12/2026 09:00",
   "cliente": "Rosa Díaz Quispe",
   "total": "22.00",
   "estado": "En producción"
  },
  {
   "codigo": "BLZ-2026-000022",
   "fecha": "19/12/2026 09:00",
   "cliente": "Rosa Díaz Quispe",
   "total": "22.00",
   "estado": "En producción"
  },
  {
   "codigo": "BLZ-2026-000021",
   "fecha": "19/12/2026 09:00",
   "cliente": "Rosa Díaz Quispe",
   "total": "22.00",
   "estado": "En producción"
  },
  {
   "codigo": "BLZ-2026-000020",
   "fecha": "19/12/2026 09:00",
   "cliente": "Rosa Díaz Quispe",
   "total": "22.00",
   "estado": "En producción"
  },
  {
   "codigo": "BLZ-2026-000019",
   "fecha": "19/12/2026 09:00",
   "cliente": "Rosa Díaz Quispe",
   "total": "22.00",
   "estado": "En producción"
  },
  {
   "codigo": "BLZ-2026-000018",
   "fecha": "19/12/2026 09:00",
   "cliente": "Rosa Díaz Quispe",
   "total": "22.00",
   "estado": "En producción"
  },
  {
   "codigo": "BLZ-2026-000017",
   "fecha": "19/12/2026 09:00",
   "cliente": "Rosa Díaz Quispe",
   "total": "22.00",
   "estado": "En producción"
  },
  {
   "codigo": "BLZ-2026-000016",
   "fecha": "19/12/2026 09:00",
   "cliente": "Rosa Díaz Quispe",
   "total": "22.00",
   "estado": "En producción"
  },
  {
   "codigo": "BLZ-2026-000015",
   "fecha": "19/12/2026 09:00",
   "cliente": "Rosa Díaz Quispe",
   "total": "22.00",
   "estado": "En producción"
  },
  {
   "codigo": "BLZ-2026-000014",
   "fecha": "19/12/20
… (recortado, 3187 caracteres)
```

**2. Administradora → `GET /api/admin/pedidos?cliente=ROSA&pagina=2` → 200**

Respuesta:
```json
{
 "pedidos": [
  {
   "codigo": "BLZ-2026-000005",
   "fecha": "19/12/2026 09:00",
   "cliente": "Rosa Díaz Quispe",
   "total": "22.00",
   "estado": "En producción"
  },
  {
   "codigo": "BLZ-2026-000004",
   "fecha": "19/12/2026 09:00",
   "cliente": "Rosa Díaz Quispe",
   "total": "22.00",
   "estado": "En producción"
  },
  {
   "codigo": "BLZ-2026-000003",
   "fecha": "19/12/2026 09:00",
   "cliente": "Rosa Díaz Quispe",
   "total": "22.00",
   "estado": "En producción"
  },
  {
   "codigo": "BLZ-2026-000002",
   "fecha": "19/12/2026 09:00",
   "cliente": "Rosa Díaz Quispe",
   "total": "22.00",
   "estado": "En producción"
  },
  {
   "codigo": "BLZ-2026-000001",
   "fecha": "19/12/2026 09:00",
   "cliente": "Rosa Díaz Quispe",
   "total": "22.00",
   "estado": "En producción"
  }
 ],
 "pagina": 2,
 "total": 25
}
```
