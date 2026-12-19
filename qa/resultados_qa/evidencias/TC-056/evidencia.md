# TC-056 — Fronteras del archivo y del texto [archivo=diseño.png de 1499 × 1000 px, texto=]

| Campo | Valor |
|---|---|
| Historia | HU-008 |
| Riesgo | R-07 (P2) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:58 |
| Duración | 0.14 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** Rosa sube "diseño.png de 1499 × 1000 px" y escribe ""
- **Resultado esperado:** responde 422 RESOLUCION_INSUFICIENTE

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 422 RESOLUCION_INSUFICIENTE | ✅ Cumple | 422 RESOLUCION_INSUFICIENTE |

**Notas:** Archivo: diseño.png, 5979 bytes, 1499 × 1000 px; texto de 0 caracteres (0 tras recortar)

## Registro de ejecución


**1. Rosa (clienta) → `POST /api/archivos` → 422**


Petición:
```json
{
 "archivo": "diseño.png (5979 bytes)",
 "proposito": "diseno"
}
```
Respuesta:
```json
{
 "codigo": "RESOLUCION_INSUFICIENTE",
 "mensaje": "La imagen debe medir al menos 1500 px en su lado mayor.",
 "campo": "archivo"
}
```
