# TC-011 — Doble envío y rol manipulado

| Campo | Valor |
|---|---|
| Historia | HU-001 |
| Riesgo | R-06 (P2) |
| Técnica | CONC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:55 |
| Duración | 0.15 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** un visitante que envía dos veces seguidas el mismo registro, con el campo "rol" igual a "administradora"
- **Pasos:** el servidor procesa ambas peticiones
- **Resultado esperado:** la primera responde 201 y la segunda 409 CORREO_REGISTRADO; existe una sola cuenta, con el rol "cliente"

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Una petición responde 201 y la otra 409 CORREO_REGISTRADO | ✅ Cumple | [201, 409] |
| 2 | La cuenta tiene el rol "cliente" (el campo rol enviado se ignoró) | ✅ Cumple | cliente |
| 3 | La cuenta no entra al panel (403) | ✅ Cumple | 403 |

## Registro de ejecución


**1. Visitante → `POST /api/registro` → 201**


Petición:
```json
{
 "nombres": "Lucía",
 "apellidos": "Ramos Vera",
 "correo": "lucia.ramos@correo.test",
 "celular": "945678123",
 "contrasena": "***",
 "consentimiento": true,
 "rol": "administradora"
}
```
Respuesta:
```json
{
 "usuario": {
  "id": 4,
  "nombres": "Lucía",
  "apellidos": "Ramos Vera",
  "correo": "lucia.ramos@correo.test",
  "rol": "cliente"
 },
 "csrf": "***"
}
```
Cookie de sesión emitida (valor oculto); atributos: HttpOnly, Secure, SameSite=lax

**2. Visitante → `POST /api/registro` → 409**


Petición:
```json
{
 "nombres": "Lucía",
 "apellidos": "Ramos Vera",
 "correo": "lucia.ramos@correo.test",
 "celular": "945678123",
 "contrasena": "***",
 "consentimiento": true,
 "rol": "administradora"
}
```
Respuesta:
```json
{
 "codigo": "CORREO_REGISTRADO",
 "mensaje": "Ese correo ya tiene una cuenta. Inicia sesión o recupera tu contraseña.",
 "campo": "correo"
}
```

**3. Visitante → `GET /api/sesion` → 200**

Respuesta:
```json
{
 "usuario": {
  "id": 4,
  "nombres": "Lucía",
  "apellidos": "Ramos Vera",
  "correo": "lucia.ramos@correo.test",
  "rol": "cliente"
 },
 "csrf": "***"
}
```

**4. Visitante → `GET /api/admin/pedidos` → 403**

Respuesta:
```json
{
 "codigo": "SIN_PERMISO",
 "mensaje": "No tienes permiso para esta operación."
}
```
