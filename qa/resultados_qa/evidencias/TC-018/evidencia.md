# TC-018 — Fronteras del bloqueo y de la inactividad [accion=inicia sesión y hace una petición a los 29:59 min sin actividad]

| Campo | Valor |
|---|---|
| Historia | HU-002 |
| Riesgo | R-06 (P2) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:56 |
| Duración | 0.12 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** la clienta "rosa.diaz@correo.test"
- **Pasos:** inicia sesión y hace una petición a los 29:59 min sin actividad
- **Resultado esperado:** responde 200

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | La petición responde 200 | ✅ Cumple | 200  |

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
- 🔧 *Preparación:* Reloj avanzado 29:59 min sin actividad

**2. Rosa (clienta) → `GET /api/pedidos` → 200**

Respuesta:
```json
{
 "pedidos": [],
 "pagina": 1,
 "total": 0,
 "mensaje": "Aún no tienes pedidos"
}
```
