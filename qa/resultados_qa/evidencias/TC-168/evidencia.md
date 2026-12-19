# TC-168 — Paginación de "Mis pedidos" [total=11, pagina=2]

| Campo | Valor |
|---|---|
| Historia | HU-021 |
| Riesgo | R-03 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:51 |
| Duración | 0.19 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Rosa tiene 11 pedidos
- **Pasos:** abre la página 2
- **Resultado esperado:** ve 1 pedidos

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | La página 2 muestra 1 pedidos | ✅ Cumple | 1 |

## Registro de ejecución

- 🔧 *Preparación:* 11 pedidos sembrados para Rosa

**1. Rosa (clienta) → `GET /api/pedidos?pagina=2` → 200**

Respuesta:
```json
{
 "pedidos": [
  {
   "codigo": "BLZ-2026-000001",
   "fecha": "19/12/2026 09:00",
   "total": "22.00",
   "estado": "En producción"
  }
 ],
 "pagina": 2,
 "total": 11
}
```
