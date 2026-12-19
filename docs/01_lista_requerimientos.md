# Requerimientos del producto — BLZ Sublimación

**Versión:** 1.0
**Fecha:** 19 de diciembre de 2026
**Documento base:** `00_caso_de_negocio.md` (v1.0)
**Tipo de solución:** tienda web de productos personalizados por sublimación

---

## 1. Propósito

Definir los requerimientos funcionales y no funcionales de la tienda web de BLZ Sublimación, que permite a los clientes cotizar, personalizar, pedir y pagar productos sublimados, y a la administradora controlar pagos, diseños, producción e insumos.

## 2. Visión y objetivos

La tienda deberá:

- Permitir que el cliente cotice y pida sin depender de un chat.
- Validar el diseño antes de producir.
- Asegurar que ningún pedido se produzca sin pago validado.
- Centralizar los datos de cada pedido: producto, variante, cantidad, diseño, entrega y pago.
- Informar al cliente el estado de su pedido en todo momento.
- Controlar el stock de los insumos en blanco.

## 3. Alcance

### 3.1 Incluido en la visión del producto

1. Cuentas y acceso.
2. Catálogo de productos.
3. Personalización del producto.
4. Cotización y carrito.
5. Pedidos y entrega.
6. Pagos.
7. Revisión de diseño y producción.
8. Seguimiento y notificaciones.
9. Administración.

### 3.2 Fuera del alcance inicial

- Pago con tarjeta o pasarela de pagos.
- Editor de diseño en línea con plantillas.
- Facturación electrónica.
- Notificaciones por WhatsApp.
- Aplicación móvil nativa.
- Varias tiendas o almacenes.

## 4. Actores

| Código | Actor | Responsabilidad principal |
|---|---|---|
| ACT-01 | Visitante | Consulta el catálogo y cotiza sin cuenta |
| ACT-02 | Cliente | Personaliza, pide, paga y sigue sus pedidos |
| ACT-03 | Administradora | Gestiona catálogo, precios, insumos y zonas; valida pagos; revisa diseños; cambia estados de los pedidos |
| ACT-04 | Operario de producción | Consulta los pedidos por producir y marca su avance (fase posterior) |

## 5. Requerimientos funcionales

Prioridades:

- **P0 — Crítico:** indispensable para el MVP.
- **P1 — Alto:** siguiente versión.
- **P2 — Medio:** evolución posterior.

### RF-001. Cuentas y acceso

| ID | Requerimiento | Prioridad |
|---|---|---|
| RF-001.01 | El visitante deberá poder registrarse como cliente con nombres, apellidos, correo, celular y contraseña. | P0 |
| RF-001.02 | El usuario deberá poder iniciar y cerrar sesión. | P0 |
| RF-001.03 | El usuario deberá poder recuperar su contraseña mediante un enlace enviado a su correo. | P0 |
| RF-001.04 | El sistema deberá bloquear temporalmente la cuenta tras varios intentos fallidos de inicio de sesión. | P0 |
| RF-001.05 | El sistema deberá distinguir los roles cliente y administradora; solo la administradora accede al panel de administración. | P0 |
| RF-001.06 | El cliente deberá poder editar su perfil y guardar varias direcciones de entrega. | P1 |
| RF-001.07 | El cliente deberá poder iniciar sesión con su cuenta de Google. | P2 |

### RF-002. Catálogo de productos

| ID | Requerimiento | Prioridad |
|---|---|---|
| RF-002.01 | El sistema deberá mostrar los productos por categoría, con foto, precio base y disponibilidad. | P0 |
| RF-002.02 | El detalle del producto deberá mostrar sus variantes (talla, color, capacidad o tamaño), precio, área de impresión y especificaciones. | P0 |
| RF-002.03 | La administradora deberá poder crear, editar y desactivar productos, variantes y precios. | P0 |
| RF-002.04 | El sistema solo deberá ofrecer variantes aptas para sublimación (RN-001). | P0 |
| RF-002.05 | El visitante deberá poder buscar y filtrar productos por categoría y precio. | P1 |

### RF-003. Personalización del producto

| ID | Requerimiento | Prioridad |
|---|---|---|
| RF-003.01 | El cliente deberá poder subir el archivo de su diseño para cada producto que pida. | P0 |
| RF-003.02 | El cliente deberá poder agregar un texto personalizado opcional. | P0 |
| RF-003.03 | El sistema deberá mostrar una vista previa del diseño sobre el producto. | P0 |
| RF-003.04 | El cliente deberá poder diseñar en línea con plantillas, textos y fuentes. | P2 |

### RF-004. Cotización y carrito

| ID | Requerimiento | Prioridad |
|---|---|---|
| RF-004.01 | El sistema deberá calcular el precio según la cantidad, aplicando el descuento por volumen (RN-002). | P0 |
| RF-004.02 | El cliente deberá poder agregar productos personalizados al carrito, cambiar su cantidad y quitarlos. | P0 |
| RF-004.03 | El carrito deberá conservarse entre sesiones del cliente. | P1 |
| RF-004.04 | El cliente deberá poder aplicar cupones de descuento. | P1 |

### RF-005. Pedidos y entrega

| ID | Requerimiento | Prioridad |
|---|---|---|
| RF-005.01 | El cliente deberá poder confirmar su pedido indicando datos de contacto y modalidad de entrega: recojo en tienda o delivery. | P0 |
| RF-005.02 | El sistema deberá calcular el costo de delivery según el distrito de entrega (RN-007). | P0 |
| RF-005.03 | El sistema deberá mostrar la fecha estimada de entrega (RN-006). | P0 |
| RF-005.04 | El sistema deberá asignar un código único a cada pedido (RN-013). | P0 |
| RF-005.05 | El cliente deberá poder cancelar su pedido mientras no haya entrado a producción (RN-008). | P0 |
| RF-005.06 | El pedido deberá conservar los precios vigentes al momento de confirmarlo (RN-010). | P0 |

### RF-006. Pagos

| ID | Requerimiento | Prioridad |
|---|---|---|
| RF-006.01 | El cliente deberá poder registrar su pago indicando el medio (Yape, Plin o transferencia), el número de operación y la imagen del comprobante. | P0 |
| RF-006.02 | El sistema deberá indicar si corresponde pagar el total o un adelanto (RN-005). | P0 |
| RF-006.03 | La administradora deberá poder validar o rechazar un pago, indicando el motivo del rechazo. | P0 |
| RF-006.04 | El sistema deberá permitir registrar el pago del saldo antes de la entrega. | P0 |
| RF-006.05 | El cliente deberá poder pagar con tarjeta en línea. | P2 |

### RF-007. Revisión de diseño y producción

| ID | Requerimiento | Prioridad |
|---|---|---|
| RF-007.01 | La administradora deberá poder aprobar, observar o rechazar el diseño de un pedido, con comentario. | P0 |
| RF-007.02 | El cliente deberá poder corregir y reenviar un diseño observado. | P0 |
| RF-007.03 | La administradora deberá poder cambiar el estado del pedido durante la producción y la entrega. | P0 |
| RF-007.04 | La administradora deberá poder asignar pedidos a un operario de producción. | P1 |

### RF-008. Seguimiento y notificaciones

| ID | Requerimiento | Prioridad |
|---|---|---|
| RF-008.01 | El cliente deberá poder consultar el estado y el historial de cada uno de sus pedidos. | P0 |
| RF-008.02 | El sistema deberá enviar un correo al cliente en cada cambio de estado de su pedido. | P0 |
| RF-008.03 | El sistema deberá avisar a la administradora cuando haya pagos por validar o diseños por revisar. | P0 |
| RF-008.04 | El sistema deberá enviar avisos por WhatsApp. | P2 |

### RF-009. Administración

| ID | Requerimiento | Prioridad |
|---|---|---|
| RF-009.01 | La administradora deberá ver un listado de pedidos con filtros por estado, fecha y cliente. | P0 |
| RF-009.02 | La administradora deberá ver un resumen con la cantidad de pedidos por estado. | P0 |
| RF-009.03 | La administradora deberá registrar el stock de los insumos en blanco y recibir alerta cuando bajen del mínimo (RN-011). | P0 |
| RF-009.04 | La administradora deberá configurar las zonas de delivery, sus distritos y costos. | P0 |
| RF-009.05 | La administradora deberá ver un reporte de ventas por periodo y producto. | P1 |
| RF-009.06 | La administradora deberá exportar los pedidos a Excel. | P1 |

## 6. Requerimientos no funcionales

| ID | Categoría | Requerimiento | Prioridad |
|---|---|---|---|
| RNF-001 | Seguridad | Todo el tráfico deberá usar HTTPS. | P0 |
| RNF-002 | Seguridad | Las contraseñas deberán guardarse con un algoritmo de hash seguro, nunca en texto plano. | P0 |
| RNF-003 | Seguridad | La autorización deberá validarse en el servidor en cada operación; ocultar botones no es suficiente. | P0 |
| RNF-004 | Seguridad | Un cliente no deberá poder ver ni modificar pedidos, diseños ni comprobantes de otro cliente. | P0 |
| RNF-005 | Seguridad | Los archivos subidos deberán guardarse en almacenamiento privado y entregarse solo a usuarios autorizados. | P0 |
| RNF-006 | Seguridad | Se deberá proteger el sistema contra inyección, XSS y CSRF. | P0 |
| RNF-007 | Seguridad | La sesión deberá cerrarse tras un periodo de inactividad. | P0 |
| RNF-008 | Rendimiento | Las páginas y operaciones deberán responder en 3 s o menos con 50 usuarios concurrentes. | P0 |
| RNF-009 | Usabilidad | La interfaz deberá adaptarse a pantallas desde 360 px de ancho. | P0 |
| RNF-010 | Compatibilidad | Deberá funcionar en las dos últimas versiones de Chrome, Edge, Firefox y Safari. | P0 |
| RNF-011 | Accesibilidad | Deberá cumplir los criterios básicos de WCAG 2.1 nivel AA. | P1 |
| RNF-012 | Disponibilidad | Disponibilidad mensual de 99 %. | P1 |
| RNF-013 | Respaldo | Respaldo diario de base de datos y archivos, con retención de 7 días. | P0 |
| RNF-014 | Trazabilidad | Cada cambio de estado de un pedido y cada acción de la administradora deberá quedar registrado con fecha, usuario y detalle, sin posibilidad de edición. | P0 |
| RNF-015 | Privacidad | El tratamiento de datos personales deberá cumplir la Ley N.º 29733, con consentimiento al registrarse. | P0 |
| RNF-016 | Datos | Los montos se expresarán en soles con 2 decimales. | P0 |
| RNF-017 | Datos | Las fechas se mostrarán en la zona horaria America/Lima. | P0 |
| RNF-018 | Calidad | Los flujos críticos deberán tener pruebas automatizadas. | P0 |
| RNF-019 | Idioma | La interfaz estará en español. | P0 |

## 7. Reglas de negocio

| ID | Regla |
|---|---|
| RN-001 | Solo se ofrecen variantes aptas para sublimación: polos de poliéster en blanco o colores claros, gorras con frente blanco, tazas y platos con recubrimiento, tomatodos y láminas de metal para sublimar, llaveros de MDF o metal sublimable y bolsas de tela de poliéster. |
| RN-002 | Descuento por volumen, por línea de producto: de 1 a 11 unidades, precio base; de 12 a 49, 10 % de descuento; desde 50, 15 % de descuento. La cantidad por línea va de 1 a 200 unidades. `[SUPUESTO]` |
| RN-003 | El diseño se acepta en PNG, JPG o PDF, de hasta 10 MB. Las imágenes deben medir al menos 1500 píxeles en su lado mayor. `[SUPUESTO]` |
| RN-004 | El texto personalizado admite hasta 30 caracteres. `[SUPUESTO]` |
| RN-005 | Los pedidos de 12 o más unidades en total pueden iniciar con un adelanto del 50 %; los demás se pagan completos. El saldo se paga antes de la entrega. `[SUPUESTO]` |
| RN-006 | La producción empieza solo con el pago validado y el diseño aprobado. Toma 3 días hábiles, o 5 días hábiles desde 50 unidades. Son hábiles de lunes a sábado. `[SUPUESTO]` |
| RN-007 | El delivery solo llega a distritos con cobertura. Zona 1: S/ 10.00; Zona 2: S/ 15.00; Zona 3: S/ 20.00. Es gratis para pedidos desde S/ 250.00. El recojo en tienda no tiene costo. `[SUPUESTO]` |
| RN-008 | El cliente puede cancelar su pedido mientras no esté En producción. |
| RN-009 | Un cliente solo ve sus propios pedidos, diseños y comprobantes. |
| RN-010 | Los precios del pedido se congelan al confirmarlo. |
| RN-011 | No se puede pedir una variante si su insumo en blanco no tiene stock suficiente. Se avisa a la administradora cuando el stock baja del mínimo definido. |
| RN-012 | El comprobante se acepta en JPG, PNG o PDF de hasta 5 MB. El número de operación es obligatorio. `[SUPUESTO]` |
| RN-013 | El código del pedido tiene el formato `BLZ-AAAA-NNNNNN`. |
| RN-014 | Observar o rechazar un diseño exige un comentario para el cliente. |

### 7.1 Precios base de referencia `[SUPUESTO]`

| Producto | Variantes | Precio base |
|---|---|---|
| Polo | Tallas S, M, L, XL; blanco, gris claro, celeste, rosado | S/ 35.00 |
| Gorra | Frente blanco; visera negra, azul o roja | S/ 28.00 |
| Taza | Blanca 11 oz | S/ 22.00 |
| Taza | Mágica 11 oz | S/ 30.00 |
| Plato | 20 cm | S/ 25.00 |
| Tomatodo | 500 ml | S/ 32.00 |
| Tomatodo | 750 ml | S/ 38.00 |
| Llavero | Rectangular o circular | S/ 8.00 |
| Bolsa de tela | 35 × 40 cm | S/ 18.00 |
| Lámina de metal | A5 | S/ 25.00 |
| Lámina de metal | A4 | S/ 40.00 |

## 8. Estados del pedido

| Estado | Significado |
|---|---|
| Pendiente de pago | Pedido confirmado, sin pago registrado |
| Pago por validar | El cliente registró su pago; la administradora debe revisarlo |
| Diseño en revisión | Pago validado; la administradora revisa el diseño |
| Diseño observado | El cliente debe corregir su diseño |
| En producción | Pago validado y diseño aprobado |
| Listo para entrega | Producido; espera recojo o delivery |
| Entregado | Recibido por el cliente |
| Cancelado | Cancelado por el cliente o por la administradora |

## 9. Datos y entidades principales

| Entidad | Datos principales |
|---|---|
| Usuario | Nombres, apellidos, correo, celular, rol, estado |
| Producto | Nombre, categoría, descripción, área de impresión, estado |
| Variante | Producto, atributos (talla, color, capacidad, tamaño), precio base, insumo asociado |
| Insumo | Nombre, stock actual, stock mínimo |
| Diseño | Archivo, texto personalizado, versión, estado de revisión |
| Carrito | Cliente, líneas |
| Pedido | Código, cliente, estado, modalidad de entrega, distrito, dirección, costo de delivery, subtotal, descuento, total, fecha estimada |
| Línea de pedido | Variante, cantidad, precio unitario, descuento, diseño |
| Pago | Pedido, tipo (total, adelanto o saldo), medio, número de operación, comprobante, monto, estado, motivo de rechazo |
| Zona de delivery | Nombre, distritos, costo |
| Evento del pedido | Pedido, estado anterior, estado nuevo, usuario, fecha, comentario |

## 10. Interfaz y experiencia

- Diseño adaptable a celular, tablet y computadora.
- Formularios con campos obligatorios marcados y errores junto al campo.
- Mensajes claros de éxito, error y listas vacías.
- Confirmación antes de cancelar un pedido, rechazar un pago o rechazar un diseño.
- Precios siempre visibles con el descuento aplicado.

## 11. MVP recomendado

El MVP incluye todos los requerimientos **P0**. Su criterio de salida es que un cliente pueda completar este recorrido sin ayuda:

1. Registrarse.
2. Personalizar un producto con su diseño.
3. Confirmar un pedido con delivery.
4. Registrar su pago.
5. Seguir su pedido hasta recibirlo.

Y que la administradora pueda validar el pago, aprobar el diseño y llevar el pedido hasta Entregado.

## 12. Arquitectura de referencia

| Capa | Opción |
|---|---|
| Interfaz | Aplicación web responsive (HTML, CSS y JavaScript) |
| Servidor | API REST |
| Base de datos | Relacional |
| Archivos | Almacenamiento privado con enlaces de descarga temporales |
| Correo | Servicio de correo transaccional |

## 13. Riesgos

| Riesgo | Mitigación esperada |
|---|---|
| Error en precios, descuentos o delivery | Reglas centralizadas en el servidor y pruebas con valores límite |
| Producción sin pago o con comprobante repetido | Estado bloqueado hasta validar el pago |
| Archivos maliciosos | Validar formato real, tamaño y contenido |
| Acceso a pedidos de otro cliente | Autorización en el servidor en cada consulta |
| Venta sin insumos | Control de stock al confirmar el pedido |

## 14. Decisiones pendientes de validación

1. Qué pasa con el pago si se cancela un pedido ya pagado o se rechaza su diseño.
2. Si el saldo se puede pagar contra entrega en efectivo.
3. Cuántas veces se puede observar un mismo diseño.
4. Si los domingos y feriados cuentan para la fecha estimada.
5. Cuánto tiempo se guardan los diseños de pedidos entregados.
