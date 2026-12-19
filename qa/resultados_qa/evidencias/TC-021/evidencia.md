# TC-021 — Sesiones en dos dispositivos

| Campo | Valor |
|---|---|
| Historia | HU-002 |
| Riesgo | R-06 (P2) |
| Técnica | CONC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:56 |
| Duración | 0.15 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** la clienta tiene sesión en el celular y en la computadora
- **Pasos:** cierra sesión en el celular
- **Resultado esperado:** la sesión del celular responde 401 NO_AUTENTICADO; la sesión de la computadora sigue respondiendo 200

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | La sesión del celular responde 401 NO_AUTENTICADO | ✅ Cumple | 401 |
| 2 | La sesión de la computadora sigue respondiendo 200 | ✅ Cumple | 200 |

## Registro de ejecución


**1. Rosa en el celular → `POST /api/login` → 200**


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

**2. Rosa en la computadora → `POST /api/login` → 200**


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

**3. Rosa en el celular → `POST /api/logout` → 200**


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

**4. Rosa en el celular → `GET /api/pedidos` → 401**

Respuesta:
```json
{
 "codigo": "NO_AUTENTICADO",
 "mensaje": "Inicia sesión para continuar."
}
```

**5. Rosa en la computadora → `GET /api/pedidos` → 200**

Respuesta:
```json
{
 "pedidos": [],
 "pagina": 1,
 "total": 0,
 "mensaje": "Aún no tienes pedidos"
}
```
