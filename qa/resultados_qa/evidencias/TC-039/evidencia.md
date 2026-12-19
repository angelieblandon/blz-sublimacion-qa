# TC-039 — Producto desactivado por URL

| Campo | Valor |
|---|---|
| Historia | HU-005 |
| Riesgo | R-08 (P2) |
| Técnica | SEC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:51:00 |
| Duración | 0.16 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** la administradora desactivó la "Lámina de metal"
- **Pasos:** un visitante abre la URL de su detalle
- **Resultado esperado:** responde 404 NO_ENCONTRADO; no aparece en el catálogo

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | La URL del detalle responde 404 NO_ENCONTRADO | ✅ Cumple | 404 |
| 2 | No aparece en el catálogo | ✅ Cumple | ["Polo", "Gorra", "Taza blanca", "Taza mágica", "Plato", "Tomatodo", "Llavero", "Bolsa de tela"] |

## Registro de ejecución


**1. Administradora → `PATCH /api/admin/productos/9` → 200**


Petición:
```json
{
 "activo": false
}
```
Respuesta:
```json
{
 "id": 9,
 "activo": false
}
```

**2. Visitante → `GET /api/productos/9` → 404**

Respuesta:
```json
{
 "codigo": "NO_ENCONTRADO",
 "mensaje": "Producto no encontrado."
}
```

**3. Visitante → `GET /api/productos` → 200**

Respuesta:
```json
{
 "productos": [
  {
   "id": 1,
   "nombre": "Polo",
   "categoria": "Polo",
   "precio_desde": "35.00",
   "estado": "Disponible"
  },
  {
   "id": 2,
   "nombre": "Gorra",
   "categoria": "Gorra",
   "precio_desde": "28.00",
   "estado": "Disponible"
  },
  {
   "id": 3,
   "nombre": "Taza blanca",
   "categoria": "Taza blanca",
   "precio_desde": "22.00",
   "estado": "Disponible"
  },
  {
   "id": 4,
   "nombre": "Taza mágica",
   "categoria": "Taza mágica",
   "precio_desde": "30.00",
   "estado": "Disponible"
  },
  {
   "id": 5,
   "nombre": "Plato",
   "categoria": "Plato",
   "precio_desde": "25.00",
   "estado": "Disponible"
  },
  {
   "id": 6,
   "nombre": "Tomatodo",
   "categoria": "Tomatodo",
   "precio_desde": "32.00",
   "estado": "Disponible"
  },
  {
   "id": 7,
   "nombre": "Llavero",
   "categoria": "Llavero",
   "precio_desde": "8.00",
   "estado": "Disponible"
  },
  {
   "id": 8,
   "nombre": "Bolsa de tela",
   "categoria": "Bolsa de tela",
   "precio_desde": "18.00",
   "estado": "Disponible"
  }
 ],
 "total": 8,
 "pagina": 1
}
```
