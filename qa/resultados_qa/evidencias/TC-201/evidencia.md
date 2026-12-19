# TC-201 — HTTPS en todo el tráfico (RNF-001)

| Campo | Valor |
|---|---|
| Historia | TRANSVERSAL |
| Riesgo | R-12 (P3) |
| Técnica | Inspección |
| Tipo de ejecución | NS |
| Fecha de ejecución | 19/12/2026 14:53:12 |
| Duración | 0.00 s |
| **Estado** | **BLOCKED** |

## Diseño del caso

- **Precondición:** Entorno publicado
- **Pasos:** Se accede por http://
- **Resultado esperado:** Redirección a https://

## Motivo del bloqueo

El entorno simulado corre en http://localhost sin certificado TLS; HTTPS solo se puede verificar en el entorno publicado.

