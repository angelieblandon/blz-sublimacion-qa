# TC-194 — XSS almacenado en el nombre del cliente

| Campo | Valor |
|---|---|
| Historia | TRANSVERSAL |
| Riesgo | R-06 (P2) |
| Técnica | SEC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:57 |
| Duración | 0.10 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Visitante sin cuenta
- **Pasos:** Se registra con nombres "<img src=x onerror=alert(1)>"
- **Resultado esperado:** 422 NOMBRE_INVALIDO; nada se ejecuta en el panel de la administradora

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 422 NOMBRE_INVALIDO; el texto no se guarda | ✅ Cumple | 422 NOMBRE_INVALIDO |

## Registro de ejecución


**1. Visitante → `POST /api/registro` → 422**


Petición:
```json
{
 "nombres": "<img src=x onerror=alert(1)>",
 "apellidos": "Prueba",
 "correo": "xss@correo.test",
 "celular": "987654321",
 "contrasena": "***",
 "consentimiento": true
}
```
Respuesta:
```json
{
 "codigo": "NOMBRE_INVALIDO",
 "mensaje": "Los nombres deben tener de 2 a 50 letras.",
 "campo": "nombres"
}
```
