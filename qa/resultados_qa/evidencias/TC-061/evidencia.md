# TC-061 — Fronteras del archivo y del texto [archivo=diseño.png de 1500 × 1000 px, texto=31 caracteres]

| Campo | Valor |
|---|---|
| Historia | HU-008 |
| Riesgo | R-07 (P2) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:58 |
| Duración | 0.15 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** Rosa sube "diseño.png de 1500 × 1000 px" y escribe "31 caracteres"
- **Resultado esperado:** responde 422 TEXTO_INVALIDO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 422 TEXTO_INVALIDO | ✅ Cumple | 422 TEXTO_INVALIDO |

**Notas:** Archivo: diseño.png, 5978 bytes, 1500 × 1000 px; texto de 31 caracteres (31 tras recortar)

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
 "texto": "Feliz cumpleaños querida Ana 2x"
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
