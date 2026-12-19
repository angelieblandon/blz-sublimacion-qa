# Catálogo de historias de usuario — BLZ Sublimación

**Versión:** 1.0 (base)
**Fecha:** 19 de diciembre de 2026
**Documento base:** `01_lista_requerimientos.md` (v1.0)
**Objetivo:** backlog inicial y trazable de historias de usuario para construir el MVP de la tienda web.

---

## 1. Convenciones y criterios transversales

### 1.1 Prioridades

- **`P0` [MVP]:** indispensable para el lanzamiento.
- **`P1` [Alto]:** siguiente versión.
- **`P2` [Medio]:** evolución posterior.

### 1.2 Definition of Done global

Toda historia se considera terminada solo si además cumple:

- **Seguridad (`RNF-001` a `RNF-007`, `RN-009`):** HTTPS; contraseñas con hash; autorización en el servidor; un cliente nunca accede a datos de otro; archivos privados; protección contra inyección, XSS y CSRF.
- **Trazabilidad (`RNF-014`):** los cambios de estado y las acciones de la administradora quedan registrados con fecha, usuario y detalle.
- **Interfaz (`RNF-009`, `RNF-010`, `RNF-019`):** responsive desde 360 px; navegadores soportados; textos en español; errores junto al campo.
- **Datos (`RNF-016`, `RNF-017`):** montos en soles con 2 decimales; fechas en hora de Lima.
- **Calidad (`RNF-008`, `RNF-018`):** respuesta de 3 s o menos; pruebas automatizadas de los flujos críticos.

---

## EP-01: Cuentas y acceso (`RF-001`)

### HU-001: Registro de cliente
* **Trazabilidad:** `RF-001.01`, `RNF-002`, `RNF-015` | **Prioridad:** `P0` [MVP]
* **Historia:** **Como** visitante (`ACT-01`), **quiero** crear una cuenta, **para** hacer pedidos y seguirlos.
* **Criterios de aceptación:**
  * El formulario pide nombres, apellidos, correo, celular y contraseña.
  * El correo no puede estar registrado previamente.
  * La contraseña debe ser segura.
  * El visitante debe aceptar el tratamiento de sus datos personales.
  * Al registrarse queda con el rol cliente y con la sesión iniciada.

### HU-002: Inicio y cierre de sesión
* **Trazabilidad:** `RF-001.02`, `RF-001.04`, `RNF-007` | **Prioridad:** `P0` [MVP]
* **Historia:** **Como** usuario registrado, **quiero** iniciar y cerrar sesión, **para** acceder a mis pedidos de forma segura.
* **Criterios de aceptación:**
  * Se inicia sesión con correo y contraseña.
  * Ante datos incorrectos se muestra un mensaje de error.
  * Tras 5 intentos fallidos la cuenta se bloquea temporalmente.
  * La sesión se cierra sola por inactividad.
  * El usuario puede cerrar sesión cuando quiera.

### HU-003: Recuperación de contraseña
* **Trazabilidad:** `RF-001.03` | **Prioridad:** `P0` [MVP]
* **Historia:** **Como** cliente, **quiero** recuperar mi contraseña, **para** volver a entrar si la olvido.
* **Criterios de aceptación:**
  * El cliente ingresa su correo y recibe un enlace para crear una contraseña nueva.
  * El enlace vence después de un tiempo.
  * La nueva contraseña cumple las mismas reglas del registro.

### HU-004: Acceso según rol
* **Trazabilidad:** `RF-001.05`, `RNF-003`, `RNF-004`, `RN-009` | **Prioridad:** `P0` [MVP]
* **Historia:** **Como** administradora (`ACT-03`), **quiero** que solo yo entre al panel de administración y que cada cliente vea solo lo suyo, **para** proteger el negocio y los datos de los clientes.
* **Criterios de aceptación:**
  * Un cliente no puede abrir el panel de administración ni sus operaciones, ni siquiera escribiendo la dirección.
  * Un cliente no puede ver pedidos, diseños ni comprobantes de otro cliente.
  * El visitante solo accede al catálogo y a la cotización.

---

## EP-02: Catálogo (`RF-002`)

### HU-005: Ver catálogo y detalle de producto
* **Trazabilidad:** `RF-002.01`, `RF-002.02` | **Prioridad:** `P0` [MVP]
* **Historia:** **Como** visitante, **quiero** ver los productos y sus variantes, **para** elegir qué personalizar.
* **Criterios de aceptación:**
  * El catálogo muestra los productos por categoría con foto, precio base y disponibilidad.
  * El detalle muestra variantes, precio, área de impresión y especificaciones.
  * Los productos desactivados no se muestran.
  * Una variante sin stock aparece como no disponible.

### HU-006: Gestionar productos, variantes y precios
* **Trazabilidad:** `RF-002.03`, `RF-002.04`, `RN-001` | **Prioridad:** `P0` [MVP]
* **Historia:** **Como** administradora, **quiero** crear y editar productos, variantes y precios, **para** mantener el catálogo al día.
* **Criterios de aceptación:**
  * Se puede crear, editar y desactivar productos y variantes.
  * Cada variante tiene precio base y un insumo asociado.
  * Solo se registran variantes aptas para sublimación.
  * Un cambio de precio no afecta a los pedidos ya confirmados.

### HU-007: Gestionar insumos y stock
* **Trazabilidad:** `RF-009.03`, `RN-011` | **Prioridad:** `P0` [MVP]
* **Historia:** **Como** administradora, **quiero** registrar el stock de los insumos en blanco, **para** no vender lo que no puedo fabricar.
* **Criterios de aceptación:**
  * Se registra el stock actual y el stock mínimo de cada insumo.
  * Al confirmar un pedido se descuenta el stock.
  * Si un pedido se cancela, el stock se devuelve.
  * Se avisa a la administradora cuando un insumo baja del mínimo.

---

## EP-03: Personalización y cotización (`RF-003`, `RF-004`)

### HU-008: Subir diseño y texto personalizado
* **Trazabilidad:** `RF-003.01`, `RF-003.02`, `RN-003`, `RN-004` | **Prioridad:** `P0` [MVP]
* **Historia:** **Como** cliente, **quiero** subir mi diseño y agregar un texto, **para** que el producto salga como lo imagino.
* **Criterios de aceptación:**
  * Se acepta un archivo PNG, JPG o PDF de hasta 10 MB.
  * Las imágenes de baja resolución se rechazan.
  * El texto personalizado es opcional y tiene un máximo de 30 caracteres.
  * El cliente puede reemplazar el archivo antes de confirmar el pedido.

### HU-009: Vista previa del producto personalizado
* **Trazabilidad:** `RF-003.03` | **Prioridad:** `P0` [MVP]
* **Historia:** **Como** cliente, **quiero** ver mi diseño sobre el producto, **para** confirmar cómo quedará.
* **Criterios de aceptación:**
  * La vista previa muestra el diseño y el texto dentro del área de impresión del producto.
  * La vista previa se actualiza al cambiar de variante o de archivo.

### HU-010: Cotizar con descuento por volumen
* **Trazabilidad:** `RF-004.01`, `RN-002` | **Prioridad:** `P0` [MVP]
* **Historia:** **Como** visitante, **quiero** ver el precio según la cantidad, **para** saber cuánto pagaré.
* **Criterios de aceptación:**
  * El precio se calcula multiplicando el precio base por la cantidad.
  * Se aplica 10 % de descuento desde 12 unidades y 15 % desde 50.
  * La cantidad va de 1 a 200 unidades.
  * Se muestran el precio unitario, el descuento y el total.

### HU-011: Carrito de compras
* **Trazabilidad:** `RF-004.02` | **Prioridad:** `P0` [MVP]
* **Historia:** **Como** cliente, **quiero** juntar varios productos personalizados en un carrito, **para** pedirlos de una sola vez.
* **Criterios de aceptación:**
  * Se pueden agregar productos personalizados, cambiar su cantidad y quitarlos.
  * El carrito muestra el subtotal, los descuentos y el total.
  * El carrito vacío muestra un mensaje y un enlace al catálogo.

---

## EP-04: Pedidos y entrega (`RF-005`)

### HU-012: Confirmar pedido
* **Trazabilidad:** `RF-005.01`, `RF-005.04`, `RF-005.06`, `RN-010`, `RN-011`, `RN-013` | **Prioridad:** `P0` [MVP]
* **Historia:** **Como** cliente, **quiero** confirmar mi pedido con mis datos de entrega, **para** que el negocio lo prepare.
* **Criterios de aceptación:**
  * El cliente indica nombre de quien recibe, celular y modalidad de entrega.
  * Si elige delivery, indica distrito y dirección.
  * Al confirmar se asigna un código `BLZ-AAAA-NNNNNN` y el pedido queda en Pendiente de pago.
  * Los precios quedan congelados.
  * No se puede confirmar si falta stock de algún insumo.

### HU-013: Costo de delivery y fecha estimada
* **Trazabilidad:** `RF-005.02`, `RF-005.03`, `RN-006`, `RN-007` | **Prioridad:** `P0` [MVP]
* **Historia:** **Como** cliente, **quiero** saber cuánto cuesta el envío y cuándo recibiré mi pedido, **para** decidir cómo recibirlo.
* **Criterios de aceptación:**
  * El costo depende de la zona del distrito.
  * El delivery es gratis desde S/ 250.00.
  * Los distritos sin cobertura no se pueden elegir.
  * La fecha estimada considera 3 días hábiles de producción, o 5 desde 50 unidades.

### HU-014: Cancelar pedido
* **Trazabilidad:** `RF-005.05`, `RN-008` | **Prioridad:** `P0` [MVP]
* **Historia:** **Como** cliente, **quiero** cancelar un pedido que ya no necesito, **para** que no se produzca.
* **Criterios de aceptación:**
  * Solo se puede cancelar antes de que el pedido esté En producción.
  * Se pide confirmación antes de cancelar.
  * El pedido cancelado conserva su historial.

---

## EP-05: Pagos (`RF-006`)

### HU-015: Registrar pago
* **Trazabilidad:** `RF-006.01`, `RF-006.02`, `RN-005`, `RN-012` | **Prioridad:** `P0` [MVP]
* **Historia:** **Como** cliente, **quiero** registrar el pago de mi pedido, **para** que empiecen a prepararlo.
* **Criterios de aceptación:**
  * El cliente elige Yape, Plin o transferencia, ingresa el número de operación y sube la imagen del comprobante.
  * El sistema indica si debe pagar el total o el adelanto del 50 %.
  * El comprobante se acepta en JPG, PNG o PDF de hasta 5 MB.
  * Al registrar el pago, el pedido pasa a Pago por validar.

### HU-016: Validar o rechazar pago
* **Trazabilidad:** `RF-006.03` | **Prioridad:** `P0` [MVP]
* **Historia:** **Como** administradora, **quiero** revisar cada pago registrado, **para** producir solo lo que está pagado.
* **Criterios de aceptación:**
  * Se puede ver el comprobante, el monto y el número de operación.
  * Al validar, el pedido pasa a Diseño en revisión.
  * Al rechazar se indica el motivo y el pedido vuelve a Pendiente de pago.

### HU-017: Pagar el saldo
* **Trazabilidad:** `RF-006.04`, `RN-005` | **Prioridad:** `P0` [MVP]
* **Historia:** **Como** cliente que pagó un adelanto, **quiero** pagar el saldo, **para** recibir mi pedido.
* **Criterios de aceptación:**
  * El saldo es el total menos el adelanto validado.
  * El saldo se registra igual que el primer pago.
  * El pedido no se entrega sin el saldo validado.

---

## EP-06: Revisión de diseño y producción (`RF-007`)

### HU-018: Revisar diseño
* **Trazabilidad:** `RF-007.01`, `RN-014` | **Prioridad:** `P0` [MVP]
* **Historia:** **Como** administradora, **quiero** aprobar, observar o rechazar el diseño, **para** imprimir solo diseños que salgan bien.
* **Criterios de aceptación:**
  * Se ve el diseño, el texto y la vista previa de cada producto del pedido.
  * Al aprobar, el pedido pasa a En producción.
  * Al observar se escribe un comentario y el pedido pasa a Diseño observado.
  * Al rechazar se escribe un comentario y el pedido se cancela.

### HU-019: Corregir diseño observado
* **Trazabilidad:** `RF-007.02` | **Prioridad:** `P0` [MVP]
* **Historia:** **Como** cliente, **quiero** corregir mi diseño observado, **para** que mi pedido continúe.
* **Criterios de aceptación:**
  * El cliente ve el comentario de la administradora.
  * Sube un nuevo archivo o cambia el texto y lo reenvía.
  * El pedido vuelve a Diseño en revisión.

### HU-020: Avance de producción y entrega
* **Trazabilidad:** `RF-007.03`, `RN-006` | **Prioridad:** `P0` [MVP]
* **Historia:** **Como** administradora, **quiero** cambiar el estado del pedido mientras lo produzco y entrego, **para** que el cliente sepa cómo va.
* **Criterios de aceptación:**
  * Los estados avanzan En producción → Listo para entrega → Entregado.
  * Un pedido no puede saltarse estados.
  * Cada cambio queda en el historial.

---

## EP-07: Seguimiento y notificaciones (`RF-008`)

### HU-021: Consultar estado e historial del pedido
* **Trazabilidad:** `RF-008.01`, `RN-009`, `RNF-014` | **Prioridad:** `P0` [MVP]
* **Historia:** **Como** cliente, **quiero** ver el estado de mis pedidos, **para** saber cuándo los recibiré.
* **Criterios de aceptación:**
  * El cliente ve la lista de sus pedidos con código, fecha, total y estado.
  * El detalle muestra la línea de tiempo de estados con fecha y comentarios.
  * Muestra los pagos registrados y su estado.

### HU-022: Avisos por correo
* **Trazabilidad:** `RF-008.02`, `RF-008.03` | **Prioridad:** `P0` [MVP]
* **Historia:** **Como** cliente, **quiero** recibir un correo cuando cambie el estado de mi pedido, **para** enterarme sin entrar a la web.
* **Criterios de aceptación:**
  * Se envía un correo en cada cambio de estado.
  * El correo incluye el código del pedido, el nuevo estado y un enlace.
  * La administradora recibe aviso de pagos por validar y diseños por revisar.

---

## EP-08: Administración (`RF-009`)

### HU-023: Panel de pedidos
* **Trazabilidad:** `RF-009.01`, `RF-009.02` | **Prioridad:** `P0` [MVP]
* **Historia:** **Como** administradora, **quiero** ver todos los pedidos con filtros y un resumen, **para** organizar el trabajo del día.
* **Criterios de aceptación:**
  * El listado se filtra por estado, rango de fechas y cliente.
  * El resumen muestra la cantidad de pedidos por estado.
  * Desde el listado se abre el detalle de cada pedido.

### HU-024: Zonas de delivery
* **Trazabilidad:** `RF-009.04`, `RN-007` | **Prioridad:** `P0` [MVP]
* **Historia:** **Como** administradora, **quiero** definir las zonas de delivery con sus distritos y costos, **para** cobrar el envío correcto.
* **Criterios de aceptación:**
  * Se crea, edita y desactiva una zona con nombre, distritos y costo.
  * Un distrito pertenece a una sola zona.
  * Los cambios no afectan a pedidos ya confirmados.

---

## Backlog posterior al MVP

### HU-025: Cupones de descuento
* **Trazabilidad:** `RF-004.04` | **Prioridad:** `P1`
* **Historia:** **Como** cliente, **quiero** aplicar un cupón, **para** obtener un descuento adicional.
* **Criterios de aceptación:**
  * El cupón tiene código, porcentaje o monto, vigencia y límite de usos.
  * Un cupón vencido o agotado se rechaza.

### HU-026: Reporte de ventas y exportación
* **Trazabilidad:** `RF-009.05`, `RF-009.06` | **Prioridad:** `P1`
* **Historia:** **Como** administradora, **quiero** ver mis ventas por periodo y producto y exportarlas, **para** decidir qué insumos comprar.
* **Criterios de aceptación:**
  * El reporte muestra ventas por periodo y por producto.
  * Los pedidos filtrados se exportan a Excel.

### HU-027: Operario de producción
* **Trazabilidad:** `RF-007.04` | **Prioridad:** `P1`
* **Historia:** **Como** administradora, **quiero** asignar pedidos a un operario, **para** repartir el trabajo.
* **Criterios de aceptación:**
  * El operario solo ve los pedidos asignados.
  * El operario puede marcar un pedido como Listo para entrega.

---

## Resumen

| Épica | Historias | MVP (P0) |
|---|---|---|
| EP-01 Cuentas y acceso | HU-001 a HU-004 | 4 |
| EP-02 Catálogo | HU-005 a HU-007 | 3 |
| EP-03 Personalización y cotización | HU-008 a HU-011 | 4 |
| EP-04 Pedidos y entrega | HU-012 a HU-014 | 3 |
| EP-05 Pagos | HU-015 a HU-017 | 3 |
| EP-06 Revisión de diseño y producción | HU-018 a HU-020 | 3 |
| EP-07 Seguimiento y notificaciones | HU-021 a HU-022 | 2 |
| EP-08 Administración | HU-023 a HU-024 | 2 |
| Backlog posterior | HU-025 a HU-027 | 0 |
| **Total** | **27** | **24** |
