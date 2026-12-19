# TC-022 — Recuperación exitosa

| Campo | Valor |
|---|---|
| Historia | HU-003 |
| Riesgo | R-06 (P2) |
| Técnica | EP |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:56 |
| Duración | 0.17 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** la clienta "rosa.diaz@correo.test" con sesión abierta en la computadora
- **Pasos:** pide recuperar su contraseña y usa el enlace recibido para definir "Nueva2026clave"
- **Resultado esperado:** el sistema responde 200; puede iniciar sesión con "Nueva2026clave"; la sesión de la computadora responde 401 NO_AUTENTICADO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 200 | ✅ Cumple | 200 |
| 2 | Inicia sesión con "Nueva2026clave" | ✅ Cumple | 200 |
| 3 | La sesión de la computadora responde 401 NO_AUTENTICADO | ✅ Cumple | 401 |

## Registro de ejecución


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
- 🔧 *Preparación:* Enlace de recuperación leído del buzón de pruebas (token enmascarado en la evidencia)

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

**3. Visitante → `POST /api/login` → 200**


Petición:
```json
{
 "correo": "rosa.diaz@correo.test",
 "contrasena": "***"
}
```
Respuesta:
```json
{
 "usuario": {
  "id": 1,
  "nombres": "Rosa",
  "apellidos": "Díaz Quispe",
  "correo": "rosa.diaz@correo.test",
  "rol": "cliente"
 },
 "csrf": "***"
}
```
Cookie de sesión emitida (valor oculto); atributos: HttpOnly, Secure, SameSite=lax

**4. Rosa en la computadora → `GET /api/pedidos` → 401**

Respuesta:
```json
{
 "codigo": "NO_AUTENTICADO",
 "mensaje": "Inicia sesión para continuar."
}
```
