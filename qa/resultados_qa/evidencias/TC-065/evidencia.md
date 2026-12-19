# TC-065 — Reemplazo seguido del archivo

| Campo | Valor |
|---|---|
| Historia | HU-008 |
| Riesgo | R-07 (P2) |
| Técnica | CONC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:59 |
| Duración | 0.20 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Rosa subió "version1.png"
- **Pasos:** sube "version2.png" y enseguida "version3.png"
- **Resultado esperado:** la personalización queda con "version3.png"; los archivos anteriores no quedan asociados a ninguna línea

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | La personalización queda con "version3.png" | ✅ Cumple | [3] |
| 2 | Los archivos anteriores no quedan asociados a ninguna línea | ✅ Cumple | [3] |

## Registro de ejecución


**1. Rosa (clienta) → `POST /api/archivos` → 201**


Petición:
```json
{
 "archivo": "version1.png (7502 bytes)",
 "proposito": "diseno"
}
```
Respuesta:
```json
{
 "id": 1,
 "nombre": "version1.png",
 "tipo": "png",
 "bytes": 7502,
 "ancho": 1600,
 "alto": 1200
}
```

**2. Rosa (clienta) → `POST /api/carrito/lineas` → 201**


Petición:
```json
{
 "variante_id": 19,
 "cantidad": 1,
 "archivo_id": 1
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
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "22.00",
 "descuento": "0.00",
 "unidades": 1
}
```

**3. Rosa (clienta) → `POST /api/archivos` → 201**


Petición:
```json
{
 "archivo": "version2.png (7501 bytes)",
 "proposito": "diseno"
}
```
Respuesta:
```json
{
 "id": 2,
 "nombre": "version2.png",
 "tipo": "png",
 "bytes": 7501,
 "ancho": 1600,
 "alto": 1200
}
```

**4. Rosa (clienta) → `POST /api/archivos` → 201**


Petición:
```json
{
 "archivo": "version3.png (7501 bytes)",
 "proposito": "diseno"
}
```
Respuesta:
```json
{
 "id": 3,
 "nombre": "version3.png",
 "tipo": "png",
 "bytes": 7501,
 "ancho": 1600,
 "alto": 1200
}
```

**5. Rosa (clienta) → `PATCH /api/carrito/lineas/1` → 200**


Petición:
```json
{
 "archivo_id": 2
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
   "archivo_id": 2,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "22.00",
 "descuento": "0.00",
 "unidades": 1
}
```

**6. Rosa (clienta) → `PATCH /api/carrito/lineas/1` → 200**


Petición:
```json
{
 "archivo_id": 3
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
   "archivo_id": 3,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "22.00",
 "descuento": "0.00",
 "unidades": 1
}
```

**7. Rosa (clienta) → `GET /api/carrito` → 200**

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
   "archivo_id": 3,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "22.00",
 "descuento": "0.00",
 "unidades": 1
}
```
