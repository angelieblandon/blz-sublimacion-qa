# TC-001 — Registro exitoso

| Campo | Valor |
|---|---|
| Historia | HU-001 |
| Riesgo | R-06 (P2) |
| Técnica | EP |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:53 |
| Duración | 0.19 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** un visitante sin cuenta
- **Pasos:** se registra con nombres "Rosa", apellidos "Díaz Quispe", correo "rosa.diaz@correo.test", celular "987654321", contraseña "Blz2026clave" y acepta el tratamiento de datos
- **Resultado esperado:** el sistema responde 201; la cuenta queda activa con el rol "cliente"; la sesión queda iniciada

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 201 | ✅ Cumple | 201 |
| 2 | La cuenta queda con el rol "cliente" | ✅ Cumple | {"id": 2, "nombres": "Rosa", "apellidos": "Díaz Quispe", "correo": "rosa.diaz@correo.test", "rol": "cliente"} |
| 3 | La sesión queda iniciada (GET /api/sesion = 200 con su correo) | ✅ Cumple | 200 |

## Registro de ejecución

- 🔧 *Preparación:* Base reiniciada sin clientes (solo la cuenta de la administradora)

**1. Visitante → `POST /api/registro` → 201**


Petición:
```json
{
 "nombres": "Rosa",
 "apellidos": "Díaz Quispe",
 "correo": "rosa.diaz@correo.test",
 "celular": "987654321",
 "contrasena": "***",
 "consentimiento": true
}
```
Respuesta:
```json
{
 "usuario": {
  "id": 2,
  "nombres": "Rosa",
  "apellidos": "Díaz Quispe",
  "correo": "rosa.diaz@correo.test",
  "rol": "cliente"
 },
 "csrf": "***"
}
```
Cookie de sesión emitida (valor oculto); atributos: HttpOnly, Secure, SameSite=lax

**2. Visitante → `GET /api/sesion` → 200**

Respuesta:
```json
{
 "usuario": {
  "id": 2,
  "nombres": "Rosa",
  "apellidos": "Díaz Quispe",
  "correo": "rosa.diaz@correo.test",
  "rol": "cliente"
 },
 "csrf": "***"
}
```
