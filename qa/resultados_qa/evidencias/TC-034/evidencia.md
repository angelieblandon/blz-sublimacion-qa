# TC-034 — Enlace de archivo vencido o sin sesión

| Campo | Valor |
|---|---|
| Historia | HU-004 |
| Riesgo | R-03 (P1) |
| Técnica | SEC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:49 |
| Duración | 0.16 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Rosa obtuvo a las 10:00:00 el enlace de descarga de su diseño
- **Pasos:** el enlace se usa a las 10:05:01
- **Resultado esperado:** responde 403 ENLACE_DESCARGA_VENCIDO; la ruta directa del archivo sin firma responde 403

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Dentro del plazo el enlace descarga el archivo (200) | ✅ Cumple | 200 |
| 2 | A las 10:05:01 responde 403 ENLACE_DESCARGA_VENCIDO | ✅ Cumple | 403 ENLACE_DESCARGA_VENCIDO |
| 3 | La ruta directa del archivo sin firma responde 403 | ✅ Cumple | 403 |

## Registro de ejecución

- 🔧 *Preparación:* Reloj del entorno: 19/12/2026 10:00:00 (hora de Lima)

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
 "archivo": "logo_cumple.png (11111 bytes)",
 "proposito": "diseno"
}
```
Respuesta:
```json
{
 "id": 1,
 "nombre": "logo_cumple.png",
 "tipo": "png",
 "bytes": 11111,
 "ancho": 2000,
 "alto": 1500
}
```

**3. Rosa (clienta) → `GET /api/archivos/1/enlace` → 200**

Respuesta:
```json
{
 "url": "/descargas/1?exp=1797692700&firma=2eaf0c7bb8c64e643ecac5d235c54e2276d9b7ddd077f3d672a22c61f119c0fd",
 "vence": "19/12/2026 10:05"
}
```

**4. Visitante → `GET /descargas/1?exp=1797692700&firma=2eaf0c7bb8c64e643ecac5d235c54e2276d9b7ddd077f3d672a22c61f119c0fd` → 200**

Respuesta:
```json
<image/png, 11111 bytes>
```
- 🔧 *Preparación:* Reloj del entorno: 19/12/2026 10:05:01 (hora de Lima)

**5. Visitante → `GET /descargas/1?exp=1797692700&firma=2eaf0c7bb8c64e643ecac5d235c54e2276d9b7ddd077f3d672a22c61f119c0fd` → 403**

Respuesta:
```json
{
 "codigo": "ENLACE_DESCARGA_VENCIDO",
 "mensaje": "El enlace de descarga venció o no es válido."
}
```

**6. Visitante → `GET /archivos/aaaaaaaaaaaaaaaaaaaaaaaa.png` → 403**

Respuesta:
```json
{
 "codigo": "ENLACE_DESCARGA_VENCIDO",
 "mensaje": "El enlace de descarga venció o no es válido."
}
```
