# TC-197 — Contraseñas guardadas con hash (RNF-002)

| Campo | Valor |
|---|---|
| Historia | TRANSVERSAL |
| Riesgo | R-06 (P2) |
| Técnica | SEC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:57 |
| Duración | 0.11 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Cuenta de Rosa creada con "Blz2026clave"
- **Pasos:** Se consulta el registro de Rosa en la base de datos
- **Resultado esperado:** El campo de contraseña no contiene "Blz2026clave"; contiene un hash con sal

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | El campo no contiene "Blz2026clave" | ✅ Cumple | null |
| 2 | Contiene un hash con sal (PBKDF2-SHA256) | ✅ Cumple | pbkdf2_sha256 |

**Notas:** Valor guardado: pbkdf2_sha256$dce2b668… (111 caracteres)

## Registro de ejecución

- 🔧 *Preparación:* Consulta del registro de Rosa en la base de datos (entorno de prueba)
