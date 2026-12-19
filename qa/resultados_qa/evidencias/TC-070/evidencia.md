# TC-070 — Diseño en PDF y texto con HTML

| Campo | Valor |
|---|---|
| Historia | HU-009 |
| Riesgo | R-11 (P3) |
| Técnica | SEC |
| Tipo de ejecución | UI |
| Fecha de ejecución | 19/12/2026 14:53:16 |
| Duración | 1.53 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** 1) Rosa sube "arte.pdf" 2) escribe "<b>Hola</b>"
- **Resultado esperado:** 1) se muestra el aviso "La vista previa no está disponible para PDF" 2) la respuesta es 422 TEXTO_INVALIDO y no se interpreta ninguna etiqueta

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Se muestra el aviso "La vista previa no está disponible para PDF" | ✅ Cumple | 📄 La vista previa no está disponible para PDF |
| 2 | La respuesta es 422 TEXTO_INVALIDO | ✅ Cumple | El texto admite hasta 30 caracteres: letras, números, espacios y . , ! ? - & ' (422 TEXTO_INVALIDO) |
| 3 | No se interpreta ninguna etiqueta (el texto se muestra literal) | ✅ Cumple | elementos hijos: 0 |

## Registro de ejecución


## Capturas

![pdf_y_texto_html.png](pdf_y_texto_html.png)
