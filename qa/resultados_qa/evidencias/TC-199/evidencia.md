# TC-199 — Interfaz en pantallas de 360 px (RNF-009)

| Campo | Valor |
|---|---|
| Historia | TRANSVERSAL |
| Riesgo | R-12 (P3) |
| Técnica | EP |
| Tipo de ejecución | UI |
| Fecha de ejecución | 19/12/2026 14:51:04 |
| Duración | 6.65 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** Navegador con ventana de 360 × 740 px
- **Pasos:** Se recorren catálogo, detalle, carrito, confirmación, Mis pedidos y panel
- **Resultado esperado:** Ninguna pantalla tiene desplazamiento horizontal; todos los botones principales son visibles

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | catalogo: sin desplazamiento horizontal (ancho del documento ≤ 360 px) | ✅ Cumple | 360 px |
| 2 | detalle: sin desplazamiento horizontal (ancho del documento ≤ 360 px) y botón principal visible | ✅ Cumple | 360 px |
| 3 | carrito: sin desplazamiento horizontal (ancho del documento ≤ 360 px) y botón principal visible | ✅ Cumple | 360 px |
| 4 | mis_pedidos: sin desplazamiento horizontal (ancho del documento ≤ 360 px) | ✅ Cumple | 360 px |
| 5 | pedido: sin desplazamiento horizontal (ancho del documento ≤ 360 px) | ✅ Cumple | 360 px |
| 6 | panel: sin desplazamiento horizontal (ancho del documento ≤ 360 px) | ✅ Cumple | 360 px |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 237.60)
- 🔧 *Preparación:* Pago total registrado para BLZ-2026-000001 (S/ 237.60)

## Capturas

![360_catalogo.png](360_catalogo.png)
![360_detalle.png](360_detalle.png)
![360_carrito.png](360_carrito.png)
![360_mis_pedidos.png](360_mis_pedidos.png)
![360_pedido.png](360_pedido.png)
![360_panel.png](360_panel.png)
