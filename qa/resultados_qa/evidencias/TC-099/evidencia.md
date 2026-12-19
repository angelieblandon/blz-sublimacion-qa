# TC-099 — Falta stock en una línea

| Campo | Valor |
|---|---|
| Historia | HU-012 |
| Riesgo | R-05 (P1) |
| Técnica | EG |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:46 |
| Duración | 0.22 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Rosa con 12 tazas blancas y 5 polos celestes S, y el polo celeste S con stock 4
- **Pasos:** confirma
- **Resultado esperado:** responde 409 STOCK_INSUFICIENTE indicando la línea "Polo celeste S"; no se crea el pedido ni cambia ningún stock

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 409 STOCK_INSUFICIENTE indicando la línea "Polo celeste S" | ✅ Cumple | 409 STOCK_INSUFICIENTE Polo celeste S |
| 2 | No se crea el pedido ni cambia ningún stock (tazas 100, polo celeste S 4) | ✅ Cumple | pedidos 0; stock 100, 4 |

## Registro de ejecución

- 🔧 *Preparación:* Stock de "Polo celeste S" fijado en 4

**1. Rosa (clienta) → `POST /api/pedidos` → 409**


Petición:
```json
{
 "receptor": "Rosa Díaz",
 "celular": "987654321",
 "modalidad": "delivery",
 "distrito": "Miraflores",
 "direccion": "Av. Larco 123, dpto. 402"
}
```
Respuesta:
```json
{
 "codigo": "STOCK_INSUFICIENTE",
 "mensaje": "No hay stock suficiente de Polo celeste S.",
 "linea": "Polo celeste S"
}
```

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
