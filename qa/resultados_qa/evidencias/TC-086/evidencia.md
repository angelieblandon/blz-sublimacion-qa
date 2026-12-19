# TC-086 — Fronteras de líneas y cantidades [lineas=10, accion=agrega una línea nueva]

| Campo | Valor |
|---|---|
| Historia | HU-011 |
| Riesgo | R-01 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:28 |
| Duración | 0.34 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** el carrito de Rosa con 10 líneas
- **Pasos:** agrega una línea nueva
- **Resultado esperado:** responde 422 CARRITO_LLENO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Agregar una línea nueva responde 422 CARRITO_LLENO | ✅ Cumple | 422 CARRITO_LLENO |

## Registro de ejecución

- 🔧 *Preparación:* Carrito con 10 línea(s)

**1. Rosa (clienta) → `POST /api/archivos` → 201**


Petición:
```json
{
 "archivo": "diseno.png (7502 bytes)",
 "proposito": "diseno"
}
```
Respuesta:
```json
{
 "id": 11,
 "nombre": "diseno.png",
 "tipo": "png",
 "bytes": 7502,
 "ancho": 1600,
 "alto": 1200
}
```

**2. Rosa (clienta) → `POST /api/carrito/lineas` → 422**


Petición:
```json
{
 "variante_id": 25,
 "cantidad": 1,
 "archivo_id": 11,
 "texto": ""
}
```
Respuesta:
```json
{
 "codigo": "CARRITO_LLENO",
 "mensaje": "El carrito admite como máximo 10 líneas."
}
```
