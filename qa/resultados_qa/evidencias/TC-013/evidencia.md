# TC-013 — Inicio y cierre exitosos

| Campo | Valor |
|---|---|
| Historia | HU-002 |
| Riesgo | R-06 (P2) |
| Técnica | EP |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:55 |
| Duración | 0.12 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** la clienta "rosa.diaz@correo.test" con contraseña "Blz2026clave"
- **Pasos:** 1) inicia sesión con esos datos 2) cierra sesión
- **Resultado esperado:** 1) el sistema responde 200 y crea una cookie HttpOnly, Secure y SameSite 2) su siguiente petición a "Mis pedidos" responde 401 NO_AUTENTICADO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 200 | ✅ Cumple | 200 |
| 2 | La cookie de sesión es HttpOnly, Secure y SameSite | ✅ Cumple | sesion=SqDUVraB31U_cebDxZeyDxgXjsYca2iZNzKwNFpYvMk; HttpOnly; Path=/; SameSite=lax; Secure |
| 3 | Tras cerrar sesión, "Mis pedidos" responde 401 NO_AUTENTICADO | ✅ Cumple | 401 NO_AUTENTICADO |

## Registro de ejecución


**1. Rosa (clienta) → `POST /api/login` → 200**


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

**2. Rosa (clienta) → `POST /api/logout` → 200**


Petición:
```json
{}
```
Respuesta:
```json
{
 "mensaje": "Sesión cerrada"
}
```
Cookie de sesión emitida (valor oculto); atributos: SameSite=lax

**3. Rosa (clienta) → `GET /api/pedidos` → 401**

Respuesta:
```json
{
 "codigo": "NO_AUTENTICADO",
 "mensaje": "Inicia sesión para continuar."
}
```
