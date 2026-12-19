# TC-063 — Fronteras del archivo y del texto [archivo=diseño.png de 1500 × 1000 px, texto="Ana 🎉"]

| Campo | Valor |
|---|---|
| Historia | HU-008 |
| Riesgo | R-07 (P2) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:59 |
| Duración | 0.17 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** Rosa sube "diseño.png de 1500 × 1000 px" y escribe ""Ana 🎉""
- **Resultado esperado:** responde 422 TEXTO_INVALIDO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 422 TEXTO_INVALIDO | ✅ Cumple | 422 TEXTO_INVALIDO |

**Notas:** Archivo: diseño.png, 5978 bytes, 1500 × 1000 px; texto de 5 caracteres (5 tras recortar)

## Registro de ejecución


**1. Rosa (clienta) → `POST /api/archivos` → 201**


Petición:
```json
{
 "archivo": "diseño.png (5978 bytes)",
 "proposito": "diseno"
}
```
Respuesta:
```json
{
 "id": 1,
 "nombre": "diseño.png",
 "tipo": "png",
 "bytes": 5978,
 "ancho": 1500,
 "alto": 1000
}
```

**2. Rosa (clienta) → `POST /api/carrito/lineas` → 422**


Petición:
```json
{
 "variante_id": 19,
 "cantidad": 1,
 "archivo_id": 1,
 "texto": "Ana 🎉"
}
```
Respuesta:
```json
{
 "codigo": "TEXTO_INVALIDO",
 "mensaje": "El texto admite hasta 30 caracteres: letras, números, espacios y . , ! ? - & '",
 "campo": "texto"
}
```
