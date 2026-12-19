# TC-055 — Subir diseño y texto válidos

| Campo | Valor |
|---|---|
| Historia | HU-008 |
| Riesgo | R-07 (P2) |
| Técnica | EP |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:57 |
| Duración | 0.17 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Rosa personaliza una taza blanca
- **Pasos:** sube "logo_cumple.png" de 2 MB y 2000 × 1500 px y escribe "Feliz cumple, Ana"
- **Resultado esperado:** responde 201 con el diseño asociado a la personalización

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | La carga responde 201 (PNG de 2000 × 1500 px, 2 000 000 bytes) | ✅ Cumple | 201 |
| 2 | La personalización con el texto "Feliz cumple, Ana" responde 201 | ✅ Cumple | 201 |
| 3 | El diseño y el texto quedan asociados a la línea | ✅ Cumple | Feliz cumple, Ana |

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

**2. Rosa (clienta) → `POST /api/archivos` → 201**


Petición:
```json
{
 "archivo": "logo_cumple.png (2000000 bytes)",
 "proposito": "diseno"
}
```
Respuesta:
```json
{
 "id": 1,
 "nombre": "logo_cumple.png",
 "tipo": "png",
 "bytes": 2000000,
 "ancho": 2000,
 "alto": 1500
}
```

**3. Rosa (clienta) → `POST /api/carrito/lineas` → 201**


Petición:
```json
{
 "variante_id": 19,
 "cantidad": 1,
 "archivo_id": 1,
 "texto": "Feliz cumple, Ana"
}
```
Respuesta:
```json
{
 "lineas": [
  {
   "id": 1,
   "variante_id": 19,
   "descripcion": "Taza blanca 11 oz",
   "cantidad": 1,
   "precio_base": "22.00",
   "descuento_pct": 0,
   "unitario": "22.00",
   "total": "22.00",
   "archivo_id": 1,
   "texto": "Feliz cumple, Ana",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "22.00",
 "descuento": "0.00",
 "unidades": 1
}
```
