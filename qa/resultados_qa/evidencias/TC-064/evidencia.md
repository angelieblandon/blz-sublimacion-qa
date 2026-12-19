# TC-064 — Archivos maliciosos o inválidos

| Campo | Valor |
|---|---|
| Historia | HU-008 |
| Riesgo | R-07 (P2) |
| Técnica | SEC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:59 |
| Duración | 0.14 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** 1) Rosa sube "foto.png" que en realidad es un ejecutable 2) sube "vacio.jpg" de 0 bytes 3) sube "arte.gif"
- **Resultado esperado:** 1) responde 422 FORMATO_NO_PERMITIDO 2) responde 422 ARCHIVO_INVALIDO 3) responde 422 FORMATO_NO_PERMITIDO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | foto.png: 422 FORMATO_NO_PERMITIDO | ✅ Cumple | 422 FORMATO_NO_PERMITIDO |
| 2 | vacio.jpg: 422 ARCHIVO_INVALIDO | ✅ Cumple | 422 ARCHIVO_INVALIDO |
| 3 | arte.gif: 422 FORMATO_NO_PERMITIDO | ✅ Cumple | 422 FORMATO_NO_PERMITIDO |

## Registro de ejecución


**1. Rosa (clienta) → `POST /api/archivos` → 422**


Petición:
```json
{
 "archivo": "foto.png (214 bytes)",
 "proposito": "diseno"
}
```
Respuesta:
```json
{
 "codigo": "FORMATO_NO_PERMITIDO",
 "mensaje": "Solo se aceptan archivos PNG, JPG o PDF.",
 "campo": "archivo"
}
```

**2. Rosa (clienta) → `POST /api/archivos` → 422**


Petición:
```json
{
 "archivo": "vacio.jpg (0 bytes)",
 "proposito": "diseno"
}
```
Respuesta:
```json
{
 "codigo": "ARCHIVO_INVALIDO",
 "mensaje": "El archivo está vacío o dañado.",
 "campo": "archivo"
}
```

**3. Rosa (clienta) → `POST /api/archivos` → 422**


Petición:
```json
{
 "archivo": "arte.gif (43 bytes)",
 "proposito": "diseno"
}
```
Respuesta:
```json
{
 "codigo": "FORMATO_NO_PERMITIDO",
 "mensaje": "Solo se aceptan archivos PNG, JPG o PDF.",
 "campo": "archivo"
}
```
