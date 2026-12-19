# TC-047 — Variante no sublimable o repetida

| Campo | Valor |
|---|---|
| Historia | HU-006 |
| Riesgo | R-08 (P2) |
| Técnica | EG |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:51:01 |
| Duración | 0.14 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** 1) la administradora crea "Polo — negro — M" 2) crea por segunda vez "Polo — blanco — M"
- **Resultado esperado:** 1) responde 422 VARIANTE_NO_SUBLIMABLE 2) responde 409 VARIANTE_DUPLICADA

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | "Polo — negro — M" responde 422 VARIANTE_NO_SUBLIMABLE | ✅ Cumple | 422 VARIANTE_NO_SUBLIMABLE |
| 2 | "Polo — blanco — M" por segunda vez responde 409 VARIANTE_DUPLICADA | ✅ Cumple | 409 VARIANTE_DUPLICADA |

## Registro de ejecución


**1. Administradora → `POST /api/admin/variantes` → 422**


Petición:
```json
{
 "producto_id": 1,
 "atributos": {
  "color": "negro",
  "talla": "M"
 },
 "precio": "35.00",
 "insumo_id": 2
}
```
Respuesta:
```json
{
 "codigo": "VARIANTE_NO_SUBLIMABLE",
 "mensaje": "Esa combinación no es apta para sublimación.",
 "campo": "atributos",
 "permitidos": {
  "color": [
   "blanco",
   "gris claro",
   "celeste",
   "rosado"
  ],
  "talla": [
   "S",
   "M",
   "L",
   "XL"
  ]
 }
}
```

**2. Administradora → `POST /api/admin/variantes` → 409**


Petición:
```json
{
 "producto_id": 1,
 "atributos": {
  "color": "blanco",
  "talla": "M"
 },
 "precio": "35.00",
 "insumo_id": 2
}
```
Respuesta:
```json
{
 "codigo": "VARIANTE_DUPLICADA",
 "mensaje": "Esa variante ya existe en el producto.",
 "campo": "atributos"
}
```
