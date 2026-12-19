# TC-035 — Visitante que intenta agregar al carrito

| Campo | Valor |
|---|---|
| Historia | HU-004 |
| Riesgo | R-03 (P1) |
| Técnica | SEC |
| Tipo de ejecución | UI |
| Fecha de ejecución | 19/12/2026 14:50:49 |
| Duración | 1.52 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** un visitante que cotizó 12 polos
- **Pasos:** pulsa "Agregar al carrito"
- **Resultado esperado:** la interfaz lo lleva al inicio de sesión; al iniciar sesión vuelve al mismo producto con la cotización

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Al pulsar "Agregar al carrito" la interfaz lo lleva al inicio de sesión | ✅ Cumple | /login.html?volver=%2Fproducto.html%3Fid%3D1%26cantidad%3D12 |
| 2 | Al iniciar sesión vuelve al mismo producto con la cotización | ✅ Cumple | /producto.html?id=1&cantidad=12 — cantidad 12, total S/ 378.00 |

## Registro de ejecución

- 🔧 *Preparación:* Visitante cotizó 12 polos: total S/ 378.00

## Capturas

![visitante_cotiza.png](visitante_cotiza.png)
![vuelve_con_cotizacion.png](vuelve_con_cotizacion.png)
