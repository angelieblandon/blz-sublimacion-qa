# Caso de negocio — BLZ Sublimación

**Versión:** 1.0
**Fecha:** 19 de diciembre de 2026
**Elaborado por:** Angelie Gissela Blandón Zárate
**Tipo de solución:** tienda web de productos personalizados por sublimación (MVP)

> Los valores marcados `[SUPUESTO]` (precios, plazos, zonas, porcentajes) son de referencia para construir y probar el MVP. Deben validarse con la dueña del negocio.

---

## 1. El negocio

BLZ Sublimación es un emprendimiento de Lima, Perú `[SUPUESTO]`, que personaliza productos con la técnica de sublimación. El cliente envía una imagen, un logo o una frase y el negocio la imprime sobre:

| Producto | Uso típico |
|---|---|
| Polos | Regalos, promociones, uniformes de eventos |
| Gorras | Equipos, marcas, eventos |
| Tazas | Regalos personalizados, recuerdos corporativos |
| Platos | Recuerdos, decoración, fechas especiales |
| Tomatodos | Regalos, merchandising de empresas |
| Llaveros | Recuerdos, souvenirs de eventos |
| Bolsas de tela | Merchandising, ferias, tiendas |
| Láminas de metal | Cuadros decorativos, placas, reconocimientos |

La sublimación transfiere la tinta con calor a superficies de poliéster o con recubrimiento especial. Por eso no todo producto ni todo color sirve: un polo de algodón o de color oscuro no se puede sublimar bien.

## 2. Situación actual (AS-IS) `[SUPUESTO]`

Hoy los pedidos llegan por WhatsApp e Instagram y todo se coordina a mano:

1. El cliente pregunta precios y la dueña cotiza uno por uno, a cualquier hora.
2. El diseño llega por chat, muchas veces comprimido o en baja resolución, y el problema se descubre al imprimir.
3. El pago se hace por Yape, Plin o transferencia y se confirma revisando capturas en el chat.
4. Los datos del pedido (producto, talla, color, cantidad, dirección) quedan dispersos en conversaciones.
5. El cliente escribe varias veces para preguntar "¿cómo va mi pedido?".

**Problemas que genera:**

| Problema | Efecto |
|---|---|
| Cotización manual | Respuestas lentas y ventas perdidas fuera de horario |
| Diseños de baja calidad detectados tarde | Reimpresiones, merma de insumos y reclamos |
| Pagos sin control centralizado | Pedidos producidos sin pago confirmado o pagos que no se ubican |
| Datos del pedido dispersos | Errores de talla, color o cantidad |
| Sin seguimiento | Consultas repetidas y clientes inseguros |

## 3. Solución propuesta (TO-BE)

Una tienda web donde el cliente arma su pedido personalizado sin depender de un chat:

1. Elige el producto y su variante (talla, color, capacidad o tamaño).
2. Sube su diseño y, si quiere, agrega un texto; ve una vista previa.
3. El sistema calcula el precio con descuento por volumen y el costo de delivery.
4. Confirma el pedido y registra su pago con el comprobante.
5. La administradora valida el pago y revisa el diseño: lo aprueba, lo observa o lo rechaza.
6. El cliente sigue su pedido con un código y recibe un correo en cada cambio de estado.

## 4. Objetivos `[SUPUESTO]`

| # | Objetivo | Indicador |
|---|---|---|
| O-1 | Cotizar sin intervención de la dueña | 100 % de las cotizaciones del catálogo calculadas por el sistema |
| O-2 | Detectar diseños deficientes antes de producir | 0 pedidos producidos sin diseño aprobado |
| O-3 | No producir sin pago | 0 pedidos en producción sin pago validado |
| O-4 | Reducir consultas de seguimiento | El cliente ve el estado de su pedido sin escribir al negocio |
| O-5 | Reducir errores de pedido | Producto, variante, cantidad y entrega registrados en un solo lugar |

## 5. Actores

| Código | Actor | Qué hace |
|---|---|---|
| ACT-01 | Visitante | Ve el catálogo y cotiza sin registrarse |
| ACT-02 | Cliente | Se registra, personaliza, pide, paga y sigue sus pedidos |
| ACT-03 | Administradora | Dueña del negocio: gestiona catálogo, precios e insumos; valida pagos; revisa diseños; cambia estados |

## 6. Alcance del MVP

| Incluido | Fuera del MVP |
|---|---|
| Registro, inicio de sesión y recuperación de contraseña | Pago con tarjeta en línea |
| Catálogo de 8 productos con variantes | Editor de diseño en línea con plantillas |
| Carga de diseño, texto opcional y vista previa | Facturación electrónica |
| Cotización con descuento por volumen y carrito | Cupones de descuento |
| Pedido con recojo en tienda o delivery por zona | Notificaciones por WhatsApp |
| Pago por Yape, Plin o transferencia con comprobante | Varias tiendas o almacenes |
| Validación de pagos y revisión de diseños | Aplicación móvil |
| Estados de producción y entrega, con historial | Reportes de ventas y exportación |
| Seguimiento por código y avisos por correo | Operarios de producción con cuenta propia |
| Panel de administración: pedidos, catálogo, precios, insumos y zonas | Reseñas de clientes |

## 7. Beneficios esperados

- Ventas también fuera del horario de atención.
- Menos merma: el diseño se valida antes de imprimir.
- Control de caja: cada pedido tiene su pago y su comprobante.
- Menos tiempo de la dueña respondiendo consultas repetidas.
- Información ordenada para decidir qué productos se venden más.

## 8. Riesgos principales

| Riesgo | Por qué importa |
|---|---|
| Cálculo de precios, descuentos o delivery incorrecto | Pérdida de dinero o reclamos del cliente |
| Producir sin pago validado o con un comprobante falso o repetido | Pérdida directa |
| Archivos subidos maliciosos o inadecuados | Seguridad del sistema y calidad de impresión |
| Un cliente ve pedidos, diseños o comprobantes de otro | Exposición de datos personales (Ley N.º 29733) |
| Estados del pedido inconsistentes | Pedidos olvidados o producidos dos veces |
| Stock de insumos mal descontado | Se venden productos que no se pueden fabricar |

## 9. Supuestos

1. Un solo local en Lima, con recojo en tienda y delivery a distritos de cobertura.
2. Una sola administradora en el MVP.
3. Moneda: soles (PEN). Zona horaria: America/Lima.
4. Los pagos se verifican de forma manual contra el comprobante; no hay conexión con bancos ni billeteras.
5. Los precios y porcentajes de la lista de requerimientos son de referencia.
