# TC-184 — Crear una zona

| Campo | Valor |
|---|---|
| Historia | HU-024 |
| Riesgo | R-08 (P2) |
| Técnica | EP |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:51:01 |
| Duración | 0.17 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** la administradora crea "Zona 4" con costo 25.00 y el distrito "Carabayllo"
- **Resultado esperado:** responde 201; un cliente puede elegir delivery a "Carabayllo" por S/ 25.00

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 201 | ✅ Cumple | 201 |
| 2 | Un cliente puede elegir delivery a Carabayllo por S/ 25.00 | ✅ Cumple | 25.00 |

## Registro de ejecución


**1. Administradora → `POST /api/admin/zonas` → 201**


Petición:
```json
{
 "nombre": "Zona 4",
 "costo": "25.00",
 "distritos": [
  "Carabayllo"
 ]
}
```
Respuesta:
```json
{
 "id": 4,
 "nombre": "Zona 4",
 "costo": "25.00",
 "activo": true,
 "distritos": [
  "Carabayllo"
 ]
}
```

**2. Rosa (clienta) → `GET /api/carrito?modalidad=delivery&distrito=Carabayllo` → 200**

Respuesta:
```json
{
 "lineas": [
  {
   "id": 1,
   "variante_id": 19,
   "descripcion": "Taza blanca 11 oz",
   "cantidad": 2,
   "precio_base": "22.00",
   "descuento_pct": 0,
   "unitario": "22.00",
   "total": "44.00",
   "archivo_id": 1,
   "texto": "",
   "disponible": true,
   "estado": "Disponible"
  }
 ],
 "subtotal": "44.00",
 "descuento": "0.00",
 "unidades": 2,
 "delivery": "25.00",
 "total": "69.00",
 "fecha_estimada": "23/12/2026",
 "adelanto_permitido": false,
 "adelanto": "34.50"
}
```
