# TC-084 — Armar un carrito con dos productos

| Campo | Valor |
|---|---|
| Historia | HU-011 |
| Riesgo | R-01 (P1) |
| Técnica | EP |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:28 |
| Duración | 0.24 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Rosa con sesión iniciada
- **Pasos:** agrega 12 tazas blancas con "logo_cumple.png" y 3 llaveros rectangulares con "iniciales.png"
- **Resultado esperado:** el carrito muestra 2 líneas: tazas S/ 237.60 y llaveros S/ 24.00; subtotal S/ 261.60 y descuento S/ 26.40

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Dos líneas: tazas S/ 237.60 y llaveros S/ 24.00 | ✅ Cumple | ["237.60", "24.00"] |
| 2 | Subtotal S/ 261.60 y descuento S/ 26.40 | ✅ Cumple | ["261.60", "26.40"] |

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
 "archivo": "diseno.png (11111 bytes)",
 "proposito": "diseno"
}
```
Respuesta:
```json
{
 "id": 1,
 "nombre": "diseno.png",
 "tipo": "png",
 "bytes": 11111,
 "ancho": 2000,
 "alto": 1500
}
```

**3. Rosa (clienta) → `POST /api/carrito/lineas` → 201**


Petición:
```json
{
 "variante_id": 19,
 "cantidad": 12,
 "archivo_id": 1,
 "texto": ""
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
   "cantidad": 12,
   "precio_base": "22.00",
   "descuento_pct": 10,
   "unitario": "19.80",
   "total": "237.60",
   "archivo_id": 1,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "237.60",
 "descuento": "26.40",
 "unidades": 12
}
```

**4. Rosa (clienta) → `POST /api/archivos` → 201**


Petición:
```json
{
 "archivo": "diseno.png (9969 bytes)",
 "proposito": "diseno"
}
```
Respuesta:
```json
{
 "id": 2,
 "nombre": "diseno.png",
 "tipo": "png",
 "bytes": 9969,
 "ancho": 1600,
 "alto": 1600
}
```

**5. Rosa (clienta) → `POST /api/carrito/lineas` → 201**


Petición:
```json
{
 "variante_id": 24,
 "cantidad": 3,
 "archivo_id": 2,
 "texto": ""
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
   "cantidad": 12,
   "precio_base": "22.00",
   "descuento_pct": 10,
   "unitario": "19.80",
   "total": "237.60",
   "archivo_id": 1,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  },
  {
   "id": 2,
   "variante_id": 24,
   "descripcion": "Llavero rectangular",
   "cantidad": 3,
   "precio_base": "8.00",
   "descuento_pct": 0,
   "unitario": "8.00",
   "total": "24.00",
   "archivo_id": 2,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "261.60",
 "descuento": "26.40",
 "unidades": 15
}
```

**6. Rosa (clienta) → `GET /api/carrito` → 200**

Respuesta:
```json
{
 "lineas": [
  {
   "id": 1,
   "variante_id": 19,
   "descripcion": "Taza blanca 11 oz",
   "cantidad": 12,
   "precio_base": "22.00",
   "descuento_pct": 10,
   "unitario": "19.80",
   "total": "237.60",
   "archivo_id": 1,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  },
  {
   "id": 2,
   "variante_id": 24,
   "descripcion": "Llavero rectangular",
   "cantidad": 3,
   "precio_base": "8.00",
   "descuento_pct": 0,
   "unitario": "8.00",
   "total": "24.00",
   "archivo_id": 2,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "261.60",
 "descuento": "26.40",
 "unidades": 15
}
```
