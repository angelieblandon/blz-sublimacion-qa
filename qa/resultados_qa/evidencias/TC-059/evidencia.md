# TC-059 — Fronteras del archivo y del texto [archivo=diseño.pdf de 10 485 761 bytes, texto=]

| Campo | Valor |
|---|---|
| Historia | HU-008 |
| Riesgo | R-07 (P2) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:58 |
| Duración | 0.17 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** Rosa sube "diseño.pdf de 10 485 761 bytes" y escribe ""
- **Resultado esperado:** responde 422 ARCHIVO_MUY_GRANDE

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 422 ARCHIVO_MUY_GRANDE | ✅ Cumple | 422 ARCHIVO_MUY_GRANDE |

**Notas:** Archivo: diseño.pdf, 10485761 bytes; texto de 0 caracteres (0 tras recortar)

## Registro de ejecución


**1. Rosa (clienta) → `POST /api/archivos` → 422**


Petición:
```json
{
 "archivo": "diseño.pdf (10485761 bytes)",
 "proposito": "diseno"
}
```
Respuesta:
```json
{
 "codigo": "ARCHIVO_MUY_GRANDE",
 "mensaje": "El archivo supera el máximo de 10 MB.",
 "campo": "archivo"
}
```
