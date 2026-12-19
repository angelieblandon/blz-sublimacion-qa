# TC-060 — Fronteras del archivo y del texto [archivo=diseño.png de 1500 × 1000 px, texto=30 caracteres]

| Campo | Valor |
|---|---|
| Historia | HU-008 |
| Riesgo | R-07 (P2) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:58 |
| Duración | 0.16 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** Rosa sube "diseño.png de 1500 × 1000 px" y escribe "30 caracteres"
- **Resultado esperado:** responde 201

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 201 | ✅ Cumple | 201  |

**Notas:** Archivo: diseño.png, 5978 bytes, 1500 × 1000 px; texto de 30 caracteres (30 tras recortar)

## Registro de ejecución


**1. Rosa (clienta) → `POST /api/archivos` → 201**


Petición:
```json
{
 "archivo": "diseño.png (5978 bytes)",
 "proposito": "diseno"
}
```
Respuesta:
```json
{
 "id": 1,
 "nombre": "diseño.png",
 "tipo": "png",
 "bytes": 5978,
 "ancho": 1500,
 "alto": 1000
}
```

**2. Rosa (clienta) → `POST /api/carrito/lineas` → 201**


Petición:
```json
{
 "variante_id": 19,
 "cantidad": 1,
 "archivo_id": 1,
 "texto": "Feliz cumpleaños querida Ana 2"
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
   "texto": "Feliz cumpleaños querida Ana 2",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "22.00",
 "descuento": "0.00",
 "unidades": 1
}
```
