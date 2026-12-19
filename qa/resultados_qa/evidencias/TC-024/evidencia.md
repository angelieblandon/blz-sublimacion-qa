# TC-024 — Vigencia del enlace [hora=10:30:00]

| Campo | Valor |
|---|---|
| Historia | HU-003 |
| Riesgo | R-06 (P2) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:57 |
| Duración | 0.13 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** un enlace de recuperación emitido a las 10:00:00
- **Pasos:** se usa a las 10:30:00
- **Resultado esperado:** el sistema responde 410 ENLACE_VENCIDO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 410 ENLACE_VENCIDO | ✅ Cumple | 410 ENLACE_VENCIDO |

## Registro de ejecución

- 🔧 *Preparación:* Reloj fijado a las 10:00:00 (emisión del enlace)

**1. Visitante → `POST /api/recuperar` → 200**


Petición:
```json
{
 "correo": "rosa.diaz@correo.test"
}
```
Respuesta:
```json
{
 "mensaje": "Si el correo está registrado, te enviamos un enlace. Revisa tu bandeja"
}
```
- 🔧 *Preparación:* Reloj del entorno: 19/12/2026 10:30:00 (hora de Lima)

**2. Visitante → `POST /api/restablecer` → 410**


Petición:
```json
{
 "token": "***",
 "contrasena": "***"
}
```
Respuesta:
```json
{
 "codigo": "ENLACE_VENCIDO",
 "mensaje": "El enlace venció o ya fue usado. Pide uno nuevo."
}
```
