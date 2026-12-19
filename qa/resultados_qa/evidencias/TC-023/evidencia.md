# TC-023 — Vigencia del enlace [hora=10:29:59]

| Campo | Valor |
|---|---|
| Historia | HU-003 |
| Riesgo | R-06 (P2) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:57 |
| Duración | 0.14 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** un enlace de recuperación emitido a las 10:00:00
- **Pasos:** se usa a las 10:29:59
- **Resultado esperado:** el sistema responde 200

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 200 | ✅ Cumple | 200  |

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
- 🔧 *Preparación:* Reloj del entorno: 19/12/2026 10:29:59 (hora de Lima)

**2. Visitante → `POST /api/restablecer` → 200**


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
 "mensaje": "Tu contraseña se actualizó. Ya puedes iniciar sesión."
}
```
