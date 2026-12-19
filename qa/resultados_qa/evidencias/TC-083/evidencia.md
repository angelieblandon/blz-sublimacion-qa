# TC-083 — Redondeo mitad hacia arriba

| Campo | Valor |
|---|---|
| Historia | HU-010 |
| Riesgo | R-01 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:28 |
| Duración | 0.17 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** un producto de prueba con precio base S/ 10.05
- **Pasos:** se cotizan 12 unidades
- **Resultado esperado:** el unitario es S/ 9.05 (10.05 × 0.90 = 9.045) y el total S/ 108.60

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Unitario S/ 9.05 (10.05 × 0.90 = 9.045 → 9.05) y total S/ 108.60 | ✅ Cumple | {"variante_id": 29, "cantidad": 12, "precio_base": "10.05", "descuento_pct": 10, "unitario": "9.05", "descuento": "12.00", "total": "108.60"} |

## Registro de ejecución

- 🔧 *Preparación:* Producto de prueba creado por la administradora: precio base S/ 10.05

**1. Visitante → `POST /api/cotizar` → 200**


Petición:
```json
{
 "variante_id": 29,
 "cantidad": 12
}
```
Respuesta:
```json
{
 "variante_id": 29,
 "cantidad": 12,
 "precio_base": "10.05",
 "descuento_pct": 10,
 "unitario": "9.05",
 "descuento": "12.00",
 "total": "108.60"
}
```
