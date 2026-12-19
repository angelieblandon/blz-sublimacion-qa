# Catálogo de historias de usuario refinadas — BLZ Sublimación

**Versión:** 2.0 (aprobada por la dueña del negocio en el Quality Gate 1, 19/12/2026)
**Fecha:** 19 de diciembre de 2026
**Documentos base:** `01_lista_requerimientos.md` (v1.0), `02_historias_usuario_base.md` (v1.0) y `03_auditoria_historias_fase1.md`
**Objetivo:** especificación de construcción y prueba del MVP, historia por historia.

---

## 0. Cómo usar este documento

1. Las secciones 1 a 6 aplican a **todas** las historias: decisiones, reglas transversales, permisos, estados, datos de referencia y notificaciones.
2. Cada historia trae su narrativa, sus reglas con límites exactos y sus criterios de aceptación en Gherkin.
3. Las decisiones de la sección 1 resuelven los hallazgos de la auditoría (Fase 1). Se propusieron como `[SUPUESTO]` y la dueña del negocio las aprobó sin cambios en el Quality Gate 1.
4. Una historia está terminada cuando pasan todos sus escenarios y cumple la Definition of Done (2.1).

### 0.1 Cambios frente a la versión 1.0

- Se resuelven los 152 hallazgos de la auditoría con 30 decisiones explícitas (sección 1).
- Cada criterio vago tiene ahora un límite, un estado o un código de respuesta exacto.
- Se agregan: cancelación automática de pedidos sin pago (48 h), marca de reembolso, límite de 3 observaciones por diseño, idempotencia en confirmación y pago, y lista cerrada de distritos.
- Las historias HU-025 a HU-027 siguen en el backlog posterior, sin cambios.

---

## 1. Decisiones de producto (aprobadas en el Quality Gate 1)

| ID | Decisión | Resuelve |
|---|---|---|
| D-01 | Contraseña de 8 a 64 caracteres, con al menos una letra y un número. | HU-001, HU-003 |
| D-02 | Celular peruano: 9 dígitos que empiezan con 9 (`^9\d{8}$`). | HU-001, HU-012 |
| D-03 | Correo único sin distinguir mayúsculas; se guarda en minúsculas; hasta 100 caracteres. | HU-001, HU-002 |
| D-04 | El registro no exige verificar el correo en el MVP. | HU-001 |
| D-05 | Bloqueo de 15 min tras 5 intentos fallidos **consecutivos**. El 5.º fallido bloquea. Un acceso correcto antes del 5.º reinicia el conteo. | HU-002 |
| D-06 | La sesión vence a los 30:00 min sin peticiones del usuario. Se permiten sesiones en varios dispositivos; cerrar sesión cierra solo la actual. | HU-002 |
| D-07 | El enlace de recuperación dura 30 min, es de un solo uso e invalida los anteriores. Cambiar la contraseña revoca todas las sesiones y desbloquea la cuenta. | HU-003 |
| D-08 | Sin sesión: **401**. Cliente en una operación de la administradora: **403**. Recurso de otro cliente o inexistente: **404**, sin distinguir entre ambos. | HU-004, HU-014, HU-021 |
| D-09 | El visitante cotiza; para agregar al carrito debe iniciar sesión. | HU-004, HU-011 |
| D-10 | Los archivos se guardan en almacenamiento privado y se descargan con un enlace firmado de 5 min, emitido tras validar el permiso. | HU-004, HU-008, HU-015 |
| D-11 | En la tarjeta del catálogo se muestra "Desde S/ X" con el menor precio de las variantes activas. Un producto sin stock en ninguna variante se ve "Agotado" y sin botón "Personalizar". | HU-005 |
| D-12 | Las variantes solo admiten los materiales y colores de la tabla 5.1. Otra combinación: `422 VARIANTE_NO_SUBLIMABLE`. | HU-006 |
| D-13 | El stock se descuenta al confirmar el pedido y se devuelve al cancelarlo. La alerta se emite cuando el stock queda **por debajo** del mínimo (stock < mínimo), una vez por cruce. | HU-007, HU-012 |
| D-14 | Un pedido en Pendiente de pago se cancela solo a las **48 h** de haber entrado a ese estado, y devuelve el stock. | HU-007, HU-012 |
| D-15 | Diseño: PNG, JPG o PDF; hasta **10 485 760 bytes**; las imágenes deben medir **≥ 1500 px** en su lado mayor. Se valida el contenido real, no la extensión. El diseño es obligatorio. | HU-008 |
| D-16 | Texto personalizado: de 0 a 30 caracteres tras recortar espacios; letras con tildes y ñ, números, espacios y `. , ! ? - & '`. Sin emojis ni HTML. | HU-008 |
| D-17 | La vista previa es referencial, se genera en el navegador, mantiene la proporción y cabe dentro del área de impresión. El texto va debajo del diseño, centrado. | HU-009 |
| D-18 | Descuento por línea: 1 a 11 unidades, 0 %; 12 a 49, 10 %; 50 a 200, 15 %. Precio unitario con descuento redondeado a 2 decimales, mitad hacia arriba; total de la línea = unitario × cantidad. El servidor calcula todos los montos. | HU-010, HU-011 |
| D-19 | Carrito en el servidor, con un máximo de 10 líneas. La misma variante con otro diseño es otra línea. | HU-011 |
| D-20 | Confirmación todo o nada, con `Idempotency-Key`. Stock, pedido, líneas y código se guardan en una sola transacción. | HU-012 |
| D-21 | Código `BLZ-AAAA-NNNNNN`: correlativo anual según la hora de Lima, sin reutilizar números. | HU-012 |
| D-22 | Delivery gratis si el subtotal con descuentos es **≥ S/ 250.00**. Recojo en tienda: S/ 0.00. Distritos fuera de la tabla 5.2: sin cobertura. | HU-013, HU-024 |
| D-23 | Fecha estimada: N días hábiles (lunes a sábado) contados desde el día siguiente. N = 3, o 5 si el pedido suma 50 unidades o más. Se calcula al confirmar y se recalcula al pasar a En producción. Los feriados no se consideran en el MVP. | HU-013, HU-018 |
| D-24 | El cliente o la administradora pueden cancelar en Pendiente de pago, Pago por validar, Diseño en revisión y Diseño observado. Si el pedido tenía un pago validado o por validar, queda con **Reembolso pendiente**; la devolución se hace fuera del sistema y la administradora la marca como Realizado o No corresponde. | HU-014, HU-018 |
| D-25 | Adelanto: si el pedido suma 12 unidades o más, el cliente elige pagar el total o un adelanto del 50 % del total con delivery, redondeado a 2 decimales mitad hacia arriba. Saldo = total − adelanto. | HU-015, HU-017 |
| D-26 | Número de operación de 6 a 20 letras o números, único por medio de pago entre los pagos no rechazados. Comprobante JPG, PNG o PDF de hasta **5 242 880 bytes**. El monto lo fija el sistema. `Idempotency-Key` en el registro. | HU-015, HU-017 |
| D-27 | El saldo se paga desde que el adelanto está validado hasta Listo para entrega. El pedido no pasa a Entregado sin el saldo validado. No hay efectivo contra entrega. | HU-017, HU-020 |
| D-28 | La revisión es del pedido completo. Comentario de 10 a 500 caracteres. Máximo 3 observaciones; después solo se aprueba o se rechaza. | HU-018, HU-019 |
| D-29 | Los estados solo avanzan; no hay retroceso en el MVP. | HU-020 |
| D-30 | Correo en segundo plano con 3 reintentos de espera creciente; un fallo no revierte la operación. Un correo por evento y destinatario. Contenido: código, estado, fecha estimada y enlace. La administradora recibe correo y ve un contador en el panel. | HU-022 |

---

## 2. Reglas transversales

### 2.1 Definition of Done

- **Autorización:** se valida en el servidor en cada operación, con las respuestas de D-08 (RNF-003, RNF-004).
- **Seguridad:** HTTPS; contraseñas con hash; cookie de sesión `HttpOnly`, `Secure` y `SameSite`; protección contra inyección, XSS y CSRF; archivos privados (RNF-001, RNF-002, RNF-005, RNF-006).
- **Trazabilidad:** cada cambio de estado y cada acción de la administradora deja un evento con fecha, usuario, estado anterior, estado nuevo y comentario; los eventos no se editan ni se borran (RNF-014).
- **Interfaz:** responsive desde 360 px; errores junto al campo; los datos ingresados no se pierden ante un error (RNF-009).
- **Datos:** montos en soles con 2 decimales; fechas en hora de Lima con formato `dd/mm/aaaa hh:mm` (RNF-016, RNF-017).
- **Pruebas:** escenarios Gherkin automatizados para los flujos críticos (RNF-018).

### 2.2 Comportamiento común

| Tema | Regla |
|---|---|
| Textos | Se recortan los espacios de los extremos. Un campo obligatorio con solo espacios se considera vacío. |
| Validación | Un dato inválido devuelve **422** con `codigo`, `mensaje` y `campo`. |
| Concurrencia | Las acciones sobre un pedido envían su `version`; si cambió, **409** con el estado actual. |
| Reintentos | Confirmar pedido y registrar pago aceptan `Idempotency-Key`; repetir no duplica. La misma clave con otro contenido devuelve **422**. |
| Confirmación | Cancelar, rechazar un pago y rechazar un diseño piden confirmación en la interfaz. |
| Eliminación | Productos, variantes, zonas y pedidos no se eliminan: se desactivan o cancelan. |
| Listados | Catálogo: 12 por página. Mis pedidos: 10. Panel: 20. Orden: más reciente primero, salvo el catálogo. |

### 2.3 Códigos de error

| HTTP | Código | Cuándo |
|---|---|---|
| 401 | `NO_AUTENTICADO` | Sin sesión o sesión vencida |
| 401 | `CREDENCIALES_INVALIDAS` | Correo inexistente o contraseña errónea |
| 403 | `SIN_PERMISO` | Cliente en una operación de la administradora |
| 404 | `NO_ENCONTRADO` | Recurso inexistente o de otro cliente |
| 409 | `CORREO_REGISTRADO` | Registro con un correo existente |
| 409 | `STOCK_INSUFICIENTE` | Falta stock al agregar o confirmar |
| 409 | `ESTADO_NO_PERMITE_*` | Acción no permitida en el estado actual del pedido |
| 409 | `ESTADO_CAMBIO` | La `version` enviada ya no es la actual |
| 409 | `OPERACION_DUPLICADA` | Número de operación ya usado |
| 409 | `SALDO_PENDIENTE` | Entregar sin el saldo validado |
| 409 | `VARIANTE_DUPLICADA` | Variante con la misma combinación de atributos |
| 409 | `SIN_SALDO_PENDIENTE` | Registrar un saldo en un pedido pagado al 100 % |
| 409 | `LIMITE_OBSERVACIONES` | Cuarta observación de un diseño |
| 409 | `DISTRITO_EN_OTRA_ZONA` | Distrito ya asignado a otra zona |
| 403 | `ENLACE_DESCARGA_VENCIDO` | Enlace firmado de un archivo vencido o sin firma |
| 410 | `ENLACE_VENCIDO` | Enlace de recuperación vencido, usado o reemplazado |
| 422 | Varios (por campo) | Datos inválidos; la misma `Idempotency-Key` con otro contenido: `CLAVE_REUTILIZADA` |
| 423 | `CUENTA_BLOQUEADA` | Cuenta bloqueada por intentos fallidos |

---

## 3. Roles y permisos

| Operación | Visitante | Cliente | Administradora |
|---|---|---|---|
| Ver catálogo y cotizar | Sí | Sí | Sí |
| Carrito, pedidos y pagos propios | No (inicia sesión) | Sí, solo los suyos | No compra |
| Cancelar pedido | No | Sí, los suyos | Sí, cualquiera |
| Panel, catálogo, precios, insumos y zonas | No | No (403) | Sí |
| Validar pagos, revisar diseños y avanzar estados | No | No (403) | Sí |

En el MVP existe una sola cuenta de administradora, creada en la instalación.

---

## 4. Estados y transiciones

### 4.1 Pedido

Toda transición no listada devuelve **409**.

| Desde | Acción | Quién | Hacia |
|---|---|---|---|
| — | Confirmar | Cliente | Pendiente de pago |
| Pendiente de pago | Registrar pago (total o adelanto) | Cliente | Pago por validar |
| Pendiente de pago | Pasan 48 h | Sistema | Cancelado |
| Pago por validar | Validar pago | Administradora | Diseño en revisión |
| Pago por validar | Rechazar pago | Administradora | Pendiente de pago |
| Diseño en revisión | Aprobar diseño | Administradora | En producción |
| Diseño en revisión | Observar diseño (máx. 3 veces) | Administradora | Diseño observado |
| Diseño en revisión | Rechazar diseño | Administradora | Cancelado |
| Diseño observado | Reenviar corrección | Cliente | Diseño en revisión |
| En producción | Avanzar | Administradora | Listo para entrega |
| Listo para entrega | Avanzar (con saldo validado si hubo adelanto) | Administradora | Entregado |
| Pendiente de pago, Pago por validar, Diseño en revisión, Diseño observado | Cancelar | Cliente o administradora | Cancelado |

- Entregado y Cancelado son estados finales.
- El pago del saldo no cambia el estado del pedido.

### 4.2 Pago

| Desde | Acción | Hacia |
|---|---|---|
| — | Registrar | Por validar |
| Por validar | Validar | Validado |
| Por validar | Rechazar | Rechazado |

### 4.3 Reembolso

| Valor | Cuándo |
|---|---|
| No aplica | Pedido sin pagos validados ni por validar al cancelarse |
| Pendiente | Pedido cancelado con un pago validado o por validar |
| Realizado / No corresponde | La administradora registra el resultado, con comentario |

---

## 5. Datos de referencia (aprobados en el Quality Gate 1)

### 5.1 Catálogo y variantes aptas

| Producto | Variantes permitidas | Material | Precio base | Insumo |
|---|---|---|---|---|
| Polo | Tallas S, M, L, XL × colores blanco, gris claro, celeste, rosado | Poliéster | S/ 35.00 | Polo en blanco por talla y color |
| Gorra | Visera negra, azul o roja; frente blanco | Poliéster | S/ 28.00 | Gorra por color |
| Taza blanca | 11 oz | Cerámica con recubrimiento | S/ 22.00 | Taza blanca 11 oz |
| Taza mágica | 11 oz | Cerámica con recubrimiento | S/ 30.00 | Taza mágica 11 oz |
| Plato | 20 cm | Cerámica con recubrimiento | S/ 25.00 | Plato 20 cm |
| Tomatodo | 500 ml / 750 ml | Aluminio para sublimar | S/ 32.00 / S/ 38.00 | Tomatodo por capacidad |
| Llavero | Rectangular / circular | MDF para sublimar | S/ 8.00 | Llavero por forma |
| Bolsa de tela | 35 × 40 cm | Poliéster | S/ 18.00 | Bolsa 35 × 40 |
| Lámina de metal | A5 / A4 | Aluminio para sublimar | S/ 25.00 / S/ 40.00 | Lámina por tamaño |

### 5.2 Zonas de delivery

| Zona | Costo | Distritos |
|---|---|---|
| Zona 1 | S/ 10.00 | Lima (Cercado), Breña, Jesús María, Lince, Pueblo Libre, Magdalena del Mar, San Miguel |
| Zona 2 | S/ 15.00 | Miraflores, San Isidro, Surquillo, San Borja, Barranco, La Victoria, San Luis |
| Zona 3 | S/ 20.00 | Santiago de Surco, La Molina, Chorrillos, Ate, San Juan de Lurigancho, Los Olivos, San Martín de Porres, Independencia, Comas, Rímac |
| Sin cobertura | — | Cualquier otro distrito, por ejemplo Ancón, Carabayllo, Pachacámac o Punta Hermosa |

### 5.3 Ejemplos de cálculo

| Pedido | Cálculo | Resultado |
|---|---|---|
| 11 tazas blancas, delivery Zona 2 | 22.00 × 11 = 242.00; +15.00 | Total S/ 257.00; pago total |
| 12 tazas blancas, delivery Zona 2 | 19.80 × 12 = 237.60; +15.00 | Total S/ 252.60; adelanto S/ 126.30; saldo S/ 126.30 |
| 12 polos, delivery Zona 3 | 31.50 × 12 = 378.00; delivery gratis | Total S/ 378.00; adelanto S/ 189.00 |
| 51 platos, recojo | 21.25 × 51 = 1 083.75 | Total S/ 1 083.75; adelanto S/ 541.88; saldo S/ 541.87; 5 días hábiles |

---

## 6. Notificaciones

| Evento | Destinatario | Correo | Panel |
|---|---|---|---|
| Pedido confirmado | Cliente | Sí | — |
| Pago registrado | Administradora | Sí | Contador "Pagos por validar" |
| Pago validado o rechazado | Cliente | Sí | — |
| Diseño observado, aprobado o rechazado | Cliente | Sí | — |
| Diseño reenviado | Administradora | Sí | Contador "Diseños por revisar" |
| Listo para entrega, Entregado | Cliente | Sí | — |
| Pedido cancelado (por el cliente, la administradora o el sistema) | Cliente y administradora | Sí | — |
| Stock bajo el mínimo | Administradora | Sí | Alerta en insumos |
| Recuperación de contraseña | Usuario | Sí | — |

El correo incluye solo código, estado, fecha estimada y enlace; nunca el comprobante ni el archivo del diseño.

---

## 7. Historias de usuario refinadas

### HU-001: Registro de cliente
**Prioridad:** P0 | **Depende de:** — | **Traza:** RF-001.01, RF-001.05, RNF-002, RNF-006, RNF-015 | **Hallazgos:** H-001-01 a H-001-07

**Como** visitante, **quiero** crear una cuenta con mis datos, **para** pedir productos personalizados y seguir mis pedidos.

**Reglas:**
- Nombres y apellidos: de 2 a 50 caracteres; letras con tildes y ñ, espacios, apóstrofo y guion.
- Correo: formato válido, hasta 100 caracteres, único sin distinguir mayúsculas (D-03).
- Celular: `^9\d{8}$` (D-02). Contraseña: de 8 a 64 caracteres, con al menos una letra y un número (D-01).
- El consentimiento de datos personales es obligatorio y se guarda con su fecha (RNF-015).
- El rol lo fija el servidor como cliente; cualquier campo `rol` enviado se ignora (RF-001.05).
- Respuesta ≤ 3 s. Al registrarse, la sesión queda iniciada, sin verificar el correo (D-04).

```gherkin
Feature: Registro de cliente

  Scenario: Registro exitoso
    Given un visitante sin cuenta
    When se registra con nombres "Rosa", apellidos "Díaz Quispe", correo "rosa.diaz@correo.test", celular "987654321", contraseña "Blz2026clave" y acepta el tratamiento de datos
    Then el sistema responde 201
    And la cuenta queda activa con el rol "cliente"
    And la sesión queda iniciada

  Scenario Outline: Fronteras de la contraseña y del celular
    Given un visitante sin cuenta
    When se registra con contraseña "<contrasena>" y celular "<celular>"
    Then el sistema responde <codigo>

    Examples:
      | contrasena                                                         | celular    | codigo                              |
      | Blz2026                                                            | 987654321  | 422 CONTRASENA_INVALIDA (7 caract.) |
      | Blz20260                                                           | 987654321  | 201 (8 caracteres)                  |
      | abcdefgh                                                           | 987654321  | 422 CONTRASENA_INVALIDA (sin número)|
      | B1aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa   | 987654321  | 201 (64 caracteres)                 |
      | B1aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa  | 987654321  | 422 CONTRASENA_INVALIDA (65)        |
      | Blz2026clave                                                       | 98765432   | 422 CELULAR_INVALIDO (8 dígitos)    |
      | Blz2026clave                                                       | 9876543210 | 422 CELULAR_INVALIDO (10 dígitos)   |
      | Blz2026clave                                                       | 887654321  | 422 CELULAR_INVALIDO (no empieza en 9) |

  Scenario: Correo ya registrado, con otras mayúsculas
    Given existe la cuenta "rosa.diaz@correo.test"
    When un visitante se registra con el correo "Rosa.Diaz@Correo.test"
    Then el sistema responde 409 CORREO_REGISTRADO
    And no se crea otra cuenta

  Scenario: Doble envío y rol manipulado
    Given un visitante que envía dos veces seguidas el mismo registro, con el campo "rol" igual a "administradora"
    When el servidor procesa ambas peticiones
    Then la primera responde 201 y la segunda 409 CORREO_REGISTRADO
    And existe una sola cuenta, con el rol "cliente"

  Scenario: Registro sin consentimiento
    Given un visitante sin cuenta
    When envía el registro sin aceptar el tratamiento de datos
    Then el sistema responde 422 CONSENTIMIENTO_REQUERIDO
```

### HU-002: Inicio y cierre de sesión
**Prioridad:** P0 | **Depende de:** HU-001 | **Traza:** RF-001.02, RF-001.04, RNF-006, RNF-007 | **Hallazgos:** H-002-01 a H-002-07

**Como** usuario registrado, **quiero** iniciar y cerrar sesión de forma segura, **para** acceder solo a mis pedidos.

**Reglas:**
- Correo inexistente y contraseña errónea responden igual: `401 CREDENCIALES_INVALIDAS`, mensaje "Correo o contraseña incorrectos".
- 5 intentos fallidos consecutivos bloquean la cuenta 15 min (D-05): `423 CUENTA_BLOQUEADA`, aun con la contraseña correcta. Un acceso correcto antes del 5.º reinicia el conteo.
- La sesión vence a los 30:00 min sin peticiones (D-06): la siguiente petición responde `401 NO_AUTENTICADO`.
- Cerrar sesión revoca solo la sesión actual. Cookie `HttpOnly`, `Secure`, `SameSite`.
- Recuperar la contraseña desbloquea la cuenta (HU-003).

```gherkin
Feature: Inicio y cierre de sesión

  Scenario: Inicio y cierre exitosos
    Given la clienta "rosa.diaz@correo.test" con contraseña "Blz2026clave"
    When inicia sesión con esos datos
    Then el sistema responde 200 y crea una cookie HttpOnly, Secure y SameSite
    When cierra sesión
    Then su siguiente petición a "Mis pedidos" responde 401 NO_AUTENTICADO

  Scenario Outline: Fronteras del bloqueo y de la inactividad
    Given la clienta "rosa.diaz@correo.test"
    When <accion>
    Then <resultado>

    Examples:
      | accion                                                                    | resultado                                     |
      | falla 4 veces seguidas y luego usa la contraseña correcta                 | responde 200 y el conteo vuelve a 0           |
      | falla 5 veces seguidas y luego usa la contraseña correcta                 | responde 423 CUENTA_BLOQUEADA                 |
      | quedó bloqueada y reintenta a los 14:59 min con la contraseña correcta    | responde 423 CUENTA_BLOQUEADA                 |
      | quedó bloqueada y reintenta a los 15:00 min con la contraseña correcta    | responde 200                                  |
      | inicia sesión y hace una petición a los 29:59 min sin actividad           | responde 200                                  |
      | inicia sesión y hace una petición a los 30:00 min sin actividad           | responde 401 NO_AUTENTICADO                   |

  Scenario: Mismo mensaje para correo inexistente y contraseña errónea
    When se intenta iniciar sesión con "noexiste@correo.test" y luego con "rosa.diaz@correo.test" y una contraseña errónea
    Then ambos intentos responden 401 CREDENCIALES_INVALIDAS con el mensaje "Correo o contraseña incorrectos"

  Scenario: Sesiones en dos dispositivos
    Given la clienta tiene sesión en el celular y en la computadora
    When cierra sesión en el celular
    Then la sesión del celular responde 401 NO_AUTENTICADO
    And la sesión de la computadora sigue respondiendo 200
```

### HU-003: Recuperación de contraseña
**Prioridad:** P0 | **Depende de:** HU-001, HU-022 | **Traza:** RF-001.03 | **Hallazgos:** H-003-01 a H-003-06

**Como** cliente, **quiero** recuperar mi contraseña desde mi correo, **para** volver a entrar si la olvido.

**Reglas:**
- La respuesta es siempre `200` con el mensaje "Si el correo está registrado, te enviamos un enlace. Revisa tu bandeja"; solo se envía correo si la cuenta existe.
- El enlace dura 30 min, es de un solo uso y pedir otro invalida los anteriores (D-07). Se guarda con hash.
- La contraseña nueva cumple D-01. Al cambiarla se revocan todas las sesiones y se desbloquea la cuenta.
- Un fallo del correo se reintenta según D-30.

```gherkin
Feature: Recuperación de contraseña

  Scenario: Recuperación exitosa
    Given la clienta "rosa.diaz@correo.test" con sesión abierta en la computadora
    When pide recuperar su contraseña y usa el enlace recibido para definir "Nueva2026clave"
    Then el sistema responde 200
    And puede iniciar sesión con "Nueva2026clave"
    And la sesión de la computadora responde 401 NO_AUTENTICADO

  Scenario Outline: Vigencia del enlace
    Given un enlace de recuperación emitido a las 10:00:00
    When se usa a las <hora>
    Then el sistema responde <codigo>

    Examples:
      | hora     | codigo                    |
      | 10:29:59 | 200                       |
      | 10:30:00 | 410 ENLACE_VENCIDO        |

  Scenario: Correo inexistente, enlace reutilizado y enlace anterior
    When se pide recuperar "noexiste@correo.test"
    Then responde 200 con el mismo mensaje y no se envía ningún correo
    When se usa por segunda vez un enlace ya utilizado
    Then responde 410 ENLACE_VENCIDO
    When se piden dos enlaces seguidos y se usa el primero
    Then responde 410 ENLACE_VENCIDO

  Scenario: Cuenta bloqueada que recupera su contraseña
    Given la clienta está bloqueada por 5 intentos fallidos
    When define una contraseña nueva con el enlace
    Then su cuenta queda desbloqueada y puede iniciar sesión de inmediato
```

### HU-004: Acceso según rol
**Prioridad:** P0 | **Depende de:** HU-002 | **Traza:** RF-001.05, RNF-003, RNF-004, RNF-005, RN-009 | **Hallazgos:** H-004-01 a H-004-06

**Como** administradora, **quiero** que solo yo entre al panel y que cada cliente vea solo lo suyo, **para** proteger el negocio y los datos de los clientes.

**Reglas:**
- Sin sesión: `401 NO_AUTENTICADO` y la interfaz lleva al inicio de sesión. Cliente en el panel o en una operación de la administradora: `403 SIN_PERMISO` (D-08).
- Pedido, diseño, comprobante o pago de otro cliente: `404 NO_ENCONTRADO`, igual que un recurso inexistente.
- Archivos solo por enlace firmado de 5 min, emitido tras validar el permiso (D-10).
- El visitante ve catálogo y cotización; al agregar al carrito se le pide iniciar sesión (D-09).
- Cerrar sesión en una pestaña invalida la sesión en todas las pestañas del mismo navegador.

```gherkin
Feature: Acceso según rol

  Scenario: Cada rol accede a lo suyo
    Given la clienta Rosa con el pedido "BLZ-2026-000001"
    When consulta su pedido
    Then responde 200
    When la administradora consulta el panel de pedidos
    Then responde 200

  Scenario Outline: Respuestas por rol y por dueño del recurso
    Given <quien>
    When pide <recurso>
    Then responde <codigo>

    Examples:
      | quien                    | recurso                                   | codigo               |
      | un visitante sin sesión  | "Mis pedidos"                             | 401 NO_AUTENTICADO   |
      | la clienta Rosa          | el panel de pedidos                       | 403 SIN_PERMISO      |
      | la clienta Rosa          | validar un pago                           | 403 SIN_PERMISO      |
      | el cliente Carlos        | el pedido "BLZ-2026-000001" de Rosa       | 404 NO_ENCONTRADO    |
      | el cliente Carlos        | el pedido inexistente "BLZ-2026-999999"   | 404 NO_ENCONTRADO    |
      | el cliente Carlos        | el comprobante del pago de Rosa           | 404 NO_ENCONTRADO    |

  Scenario: Enlace de archivo vencido o sin sesión
    Given Rosa obtuvo a las 10:00:00 el enlace de descarga de su diseño
    When el enlace se usa a las 10:05:01
    Then responde 403 ENLACE_DESCARGA_VENCIDO
    And la ruta directa del archivo sin firma responde 403

  Scenario: Visitante que intenta agregar al carrito
    Given un visitante que cotizó 12 polos
    When pulsa "Agregar al carrito"
    Then la interfaz lo lleva al inicio de sesión
    And al iniciar sesión vuelve al mismo producto con la cotización
```

### HU-005: Ver catálogo y detalle de producto
**Prioridad:** P0 | **Depende de:** HU-006, HU-007 | **Traza:** RF-002.01, RF-002.02, RN-011, RNF-008 | **Hallazgos:** H-005-01 a H-005-06

**Como** visitante, **quiero** ver los productos y sus variantes, **para** elegir qué personalizar.

**Reglas:**
- La tarjeta muestra foto, nombre, categoría y "Desde S/ X" con el menor precio de las variantes activas (D-11).
- Un producto sin variantes activas no aparece. Un producto desactivado responde 404, también por URL.
- Una variante con stock 0 se ve "No disponible". Si ninguna tiene stock, el producto se ve "Agotado" y sin botón "Personalizar".
- 12 productos por página, ordenados por categoría y nombre. Respuesta ≤ 3 s.

```gherkin
Feature: Catálogo y detalle de producto

  Scenario: Ver catálogo y detalle
    Given el catálogo de la tabla 5.1 con stock en todas las variantes
    When un visitante abre el catálogo
    Then ve los 9 productos activos, cada uno con foto, nombre y precio "Desde"
    And la tarjeta del tomatodo muestra "Desde S/ 32.00"
    When abre el detalle del polo
    Then ve tallas S, M, L, XL, colores blanco, gris claro, celeste y rosado, el área de impresión y S/ 35.00

  Scenario Outline: Disponibilidad según stock
    Given el producto "Taza mágica" con stock <stock>
    When un visitante abre su detalle
    Then el producto se muestra como "<estado>"

    Examples:
      | stock | estado      |
      | 0     | Agotado     |
      | 1     | Disponible  |

  Scenario: Producto desactivado por URL
    Given la administradora desactivó la "Lámina de metal"
    When un visitante abre la URL de su detalle
    Then responde 404 NO_ENCONTRADO
    And no aparece en el catálogo

  Scenario: El stock se acaba mientras el cliente mira
    Given Rosa abrió el detalle del polo blanco M cuando tenía stock 1
    And otro cliente confirmó el último polo blanco M
    When Rosa agrega el polo blanco M al carrito
    Then responde 409 STOCK_INSUFICIENTE
```

### HU-006: Gestionar productos, variantes y precios
**Prioridad:** P0 | **Depende de:** HU-004 | **Traza:** RF-002.03, RF-002.04, RN-001, RN-010, RNF-006 | **Hallazgos:** H-006-01 a H-006-07

**Como** administradora, **quiero** crear y editar productos, variantes y precios, **para** mantener el catálogo al día.

**Reglas:**
- Nombre de 3 a 80 caracteres; descripción de hasta 1 000, sin HTML.
- Variantes solo con los atributos de la tabla 5.1 (D-12); otra combinación: `422 VARIANTE_NO_SUBLIMABLE`. Combinación única por producto: `409 VARIANTE_DUPLICADA`.
- Precio de S/ 0.01 a S/ 9 999.99 con 2 decimales. Cada variante tiene un insumo asociado.
- No se elimina; se desactiva. Una línea de carrito con variante desactivada se marca "No disponible".
- Un cambio de precio no afecta a pedidos confirmados (RN-010).

```gherkin
Feature: Gestión de productos y variantes

  Scenario: Crear variante y cambiar precio
    Given la administradora en el panel de catálogo
    When crea la variante "Polo — celeste — L" con precio 35.00 e insumo "Polo celeste L"
    Then responde 201
    When cambia el precio de "Taza blanca 11 oz" a 24.00
    Then el catálogo muestra S/ 24.00
    And el pedido "BLZ-2026-000001", confirmado antes a S/ 22.00, conserva S/ 22.00

  Scenario Outline: Fronteras del precio
    When la administradora guarda una variante con precio <precio>
    Then responde <codigo>

    Examples:
      | precio  | codigo                 |
      | 0.00    | 422 PRECIO_INVALIDO    |
      | 0.01    | 200                    |
      | 9999.99 | 200                    |
      | 10000.00| 422 PRECIO_INVALIDO    |
      | 12.345  | 422 PRECIO_INVALIDO    |

  Scenario: Variante no sublimable o repetida
    When la administradora crea "Polo — negro — M"
    Then responde 422 VARIANTE_NO_SUBLIMABLE
    When crea por segunda vez "Polo — blanco — M"
    Then responde 409 VARIANTE_DUPLICADA

  Scenario: Cambio de precio mientras un cliente confirma
    Given Rosa tiene en su carrito 1 taza blanca a S/ 22.00
    When la administradora cambia el precio a 24.00 y luego Rosa confirma
    Then el pedido se crea con el precio vigente al confirmar, S/ 24.00
    And la pantalla de confirmación mostró el precio actualizado antes de confirmar
```

### HU-007: Gestionar insumos y stock
**Prioridad:** P0 | **Depende de:** HU-006 | **Traza:** RF-009.03, RN-011, RNF-014 | **Hallazgos:** H-007-01 a H-007-06

**Como** administradora, **quiero** registrar el stock de los insumos en blanco, **para** no vender lo que no puedo fabricar.

**Reglas:**
- Stock y mínimo: enteros de 0 a 99 999. Un ajuste manual exige motivo de 5 a 200 caracteres y queda registrado.
- El stock se descuenta al confirmar el pedido y se devuelve al cancelarlo, también en la cancelación automática (D-13, D-14).
- Descuento atómico: si dos pedidos compiten por las últimas unidades, el segundo recibe `409 STOCK_INSUFICIENTE`.
- Alerta (correo y aviso en el panel) cuando el stock queda por debajo del mínimo, una vez por cruce.

```gherkin
Feature: Insumos y stock

  Scenario: Descuento y devolución de stock
    Given el insumo "Taza blanca 11 oz" con stock 30 y mínimo 10
    When Rosa confirma un pedido de 12 tazas blancas
    Then el stock queda en 18
    When Rosa cancela el pedido
    Then el stock vuelve a 30

  Scenario Outline: Fronteras de la alerta de stock mínimo
    Given el insumo "Taza blanca 11 oz" con stock <inicial> y mínimo 10
    When se confirma un pedido de <cantidad> tazas blancas
    Then el stock queda en <final> y <alerta>

    Examples:
      | inicial | cantidad | final | alerta                       |
      | 21      | 11       | 10    | no se emite alerta           |
      | 21      | 12       | 9     | se emite una alerta          |
      | 9       | 1        | 8     | no se emite una nueva alerta |

  Scenario: Pedido sin pago que se cancela solo
    Given el pedido "BLZ-2026-000010" entró a Pendiente de pago a las 09:00 del 19/12/2026 con 5 polos blancos M
    When son las 09:00 del 21/12/2026
    Then el pedido pasa a Cancelado por el sistema
    And el stock del "Polo blanco M" aumenta en 5

  Scenario: Últimas unidades pedidas a la vez
    Given el insumo "Gorra visera negra" con stock 3
    When Rosa y Carlos confirman al mismo tiempo pedidos de 3 gorras visera negra
    Then un pedido se crea con 201 y el otro responde 409 STOCK_INSUFICIENTE
    And el stock queda en 0, nunca negativo
```

### HU-008: Subir diseño y texto personalizado
**Prioridad:** P0 | **Depende de:** HU-005 | **Traza:** RF-003.01, RF-003.02, RN-003, RN-004, RNF-005, RNF-006 | **Hallazgos:** H-008-01 a H-008-07

**Como** cliente, **quiero** subir mi diseño y agregar un texto, **para** que el producto salga como lo imagino.

**Reglas:**
- Diseño obligatorio: PNG, JPG o PDF validado por su contenido real; de 1 byte a 10 485 760 bytes; imágenes ≥ 1500 px en el lado mayor (D-15).
- Rechazos: `422 FORMATO_NO_PERMITIDO`, `422 ARCHIVO_MUY_GRANDE`, `422 RESOLUCION_INSUFICIENTE`, `422 ARCHIVO_INVALIDO` (vacío o corrupto).
- Texto opcional de 0 a 30 caracteres tras recortar espacios, con los caracteres de D-16: si no, `422 TEXTO_INVALIDO`.
- El archivo se guarda privado con nombre aleatorio. Reemplazarlo antes de confirmar deja solo el último.

```gherkin
Feature: Diseño y texto personalizado

  Scenario: Subir diseño y texto válidos
    Given Rosa personaliza una taza blanca
    When sube "logo_cumple.png" de 2 MB y 2000 × 1500 px y escribe "Feliz cumple, Ana"
    Then responde 201 con el diseño asociado a la personalización

  Scenario Outline: Fronteras del archivo y del texto
    When Rosa sube "<archivo>" y escribe "<texto>"
    Then responde <codigo>

    Examples:
      | archivo                                  | texto                           | codigo                        |
      | diseño.png de 1499 × 1000 px             |                                 | 422 RESOLUCION_INSUFICIENTE   |
      | diseño.png de 1500 × 1000 px             |                                 | 201                           |
      | diseño.pdf de 10 485 760 bytes           |                                 | 201                           |
      | diseño.pdf de 10 485 761 bytes           |                                 | 422 ARCHIVO_MUY_GRANDE        |
      | diseño.png de 1500 × 1000 px             | 30 caracteres                   | 201                           |
      | diseño.png de 1500 × 1000 px             | 31 caracteres                   | 422 TEXTO_INVALIDO            |
      | diseño.png de 1500 × 1000 px             | "   Ana   " (3 tras recortar)   | 201, se guarda "Ana"          |
      | diseño.png de 1500 × 1000 px             | "Ana 🎉"                         | 422 TEXTO_INVALIDO            |

  Scenario: Archivos maliciosos o inválidos
    When Rosa sube "foto.png" que en realidad es un ejecutable
    Then responde 422 FORMATO_NO_PERMITIDO
    When sube "vacio.jpg" de 0 bytes
    Then responde 422 ARCHIVO_INVALIDO
    When sube "arte.gif"
    Then responde 422 FORMATO_NO_PERMITIDO

  Scenario: Reemplazo seguido del archivo
    Given Rosa subió "version1.png"
    When sube "version2.png" y enseguida "version3.png"
    Then la personalización queda con "version3.png"
    And los archivos anteriores no quedan asociados a ninguna línea
```

### HU-009: Vista previa del producto personalizado
**Prioridad:** P0 | **Depende de:** HU-008 | **Traza:** RF-003.03, RNF-006, RNF-009 | **Hallazgos:** H-009-01 a H-009-06

**Como** cliente, **quiero** ver mi diseño sobre el producto, **para** confirmar cómo quedará.

**Reglas:**
- La vista previa se genera en el navegador, con la nota "Vista previa referencial; los colores pueden variar ligeramente" (D-17).
- El diseño se escala de forma proporcional hasta caber completo dentro del área de impresión; el texto va debajo, centrado y escapado.
- Para un PDF se muestra un ícono con el aviso "La vista previa no está disponible para PDF".
- Se actualiza en ≤ 2 s al cambiar archivo, texto o variante, y siempre refleja la última selección.

```gherkin
Feature: Vista previa

  Scenario: Vista previa de una taza
    Given Rosa subió "logo_cumple.png" de 2000 × 1500 px para una taza blanca
    When escribe "Feliz cumple, Ana"
    Then la vista previa muestra el diseño dentro del área de impresión y el texto centrado debajo
    And muestra la nota "Vista previa referencial; los colores pueden variar ligeramente"

  Scenario Outline: Proporción dentro del área
    Given un área de impresión de 800 × 400 px en pantalla
    When Rosa sube una imagen de <ancho> × <alto> px
    Then la imagen se muestra a <mostrado> px sin deformarse

    Examples:
      | ancho | alto | mostrado  |
      | 1600  | 800  | 800 × 400 |
      | 3000  | 1500 | 800 × 400 |
      | 1500  | 1500 | 400 × 400 |

  Scenario: Diseño en PDF y texto con HTML
    When Rosa sube "arte.pdf"
    Then se muestra el aviso "La vista previa no está disponible para PDF"
    When escribe "<b>Hola</b>"
    Then la respuesta es 422 TEXTO_INVALIDO y no se interpreta ninguna etiqueta

  Scenario: Cambios rápidos de variante
    When Rosa cambia el color del polo a celeste, luego a rosado y luego a gris claro en menos de 2 s
    Then la vista previa final muestra el polo gris claro con su diseño
```

### HU-010: Cotizar con descuento por volumen
**Prioridad:** P0 | **Depende de:** HU-005 | **Traza:** RF-004.01, RN-002, RNF-003, RNF-016 | **Hallazgos:** H-010-01 a H-010-06

**Como** visitante, **quiero** ver el precio según la cantidad, **para** saber cuánto pagaré.

**Reglas:**
- Descuento por línea según D-18: 1–11 → 0 %; 12–49 → 10 %; 50–200 → 15 %.
- Precio unitario con descuento = precio base × (1 − descuento), redondeado a 2 decimales mitad hacia arriba. Total de la línea = unitario × cantidad.
- Cantidad entera de 1 a 200; fuera de rango o no entera: `422 CANTIDAD_FUERA_DE_RANGO`. Para más de 200 se muestra "Para más de 200 unidades, escríbenos".
- El servidor calcula; los precios enviados por el cliente se ignoran. Se muestran unitario, descuento y total.

```gherkin
Feature: Cotización con descuento por volumen

  Scenario: Cotizar 20 polos
    When un visitante cotiza 20 polos blancos M
    Then ve precio unitario S/ 31.50, descuento 10 % y total S/ 630.00

  Scenario Outline: Fronteras de la cantidad y del descuento (polo de S/ 35.00)
    When se cotizan <cantidad> polos
    Then responde <codigo> con unitario <unitario> y total <total>

    Examples:
      | cantidad | codigo                        | unitario | total    |
      | 0        | 422 CANTIDAD_FUERA_DE_RANGO   | —        | —        |
      | 1        | 200                           | 35.00    | 35.00    |
      | 11       | 200                           | 35.00    | 385.00   |
      | 12       | 200                           | 31.50    | 378.00   |
      | 49       | 200                           | 31.50    | 1543.50  |
      | 50       | 200                           | 29.75    | 1487.50  |
      | 200      | 200                           | 29.75    | 5950.00  |
      | 201      | 422 CANTIDAD_FUERA_DE_RANGO   | —        | —        |
      | 2.5      | 422 CANTIDAD_FUERA_DE_RANGO   | —        | —        |

  Scenario: Precio manipulado desde el navegador
    When se envía una cotización de 12 polos con "precio_unitario": 1.00 en el cuerpo
    Then el servidor ignora ese valor y responde unitario 31.50 y total 378.00

  Scenario: Redondeo mitad hacia arriba
    Given un producto de prueba con precio base S/ 10.05
    When se cotizan 12 unidades
    Then el unitario es S/ 9.05 (10.05 × 0.90 = 9.045) y el total S/ 108.60
```

### HU-011: Carrito de compras
**Prioridad:** P0 | **Depende de:** HU-008, HU-010 | **Traza:** RF-004.02, RNF-003 | **Hallazgos:** H-011-01 a H-011-06

**Como** cliente, **quiero** juntar varios productos personalizados en un carrito, **para** pedirlos de una sola vez.

**Reglas:**
- El carrito vive en el servidor, por cliente; vale la última edición (D-19). Máximo 10 líneas: la 11.ª responde `422 CARRITO_LLENO`.
- La misma variante con otro diseño o texto es otra línea.
- Cantidad de 1 a 200 por línea (D-18); para quitar se usa "Quitar". Cada cambio recalcula descuentos en el servidor.
- Una línea con variante desactivada o sin stock se marca "No disponible" y no suma al total.
- Carrito vacío: "Tu carrito está vacío" y enlace "Ver catálogo".

```gherkin
Feature: Carrito

  Scenario: Armar un carrito con dos productos
    Given Rosa con sesión iniciada
    When agrega 12 tazas blancas con "logo_cumple.png" y 3 llaveros rectangulares con "iniciales.png"
    Then el carrito muestra 2 líneas: tazas S/ 237.60 y llaveros S/ 24.00
    And subtotal S/ 261.60 y descuento S/ 26.40

  Scenario Outline: Fronteras de líneas y cantidades
    Given el carrito de Rosa con <lineas> líneas
    When <accion>
    Then responde <codigo>

    Examples:
      | lineas | accion                                     | codigo                        |
      | 9      | agrega una línea nueva                     | 201                           |
      | 10     | agrega una línea nueva                     | 422 CARRITO_LLENO             |
      | 1      | cambia la cantidad de la línea a 0         | 422 CANTIDAD_FUERA_DE_RANGO   |
      | 1      | cambia la cantidad de 11 a 12              | 200 y aplica 10 % de descuento|

  Scenario: Línea que deja de estar disponible
    Given Rosa tiene 2 láminas A4 en el carrito
    When la administradora desactiva la lámina A4
    Then la línea se ve "No disponible" y no suma al total
    And Rosa puede quitarla

  Scenario: Dos pestañas editan el carrito
    Given Rosa abre su carrito en dos pestañas
    When en una cambia las tazas a 15 y en la otra a 20
    Then el carrito queda con 20 tazas, la última edición
    And al recargar ambas pestañas muestran 20
```

### HU-012: Confirmar pedido
**Prioridad:** P0 | **Depende de:** HU-007, HU-011, HU-013 | **Traza:** RF-005.01, RF-005.04, RF-005.06, RN-010, RN-011, RN-013 | **Hallazgos:** H-012-01 a H-012-07

**Como** cliente, **quiero** confirmar mi pedido con mis datos de entrega, **para** que el negocio lo prepare.

**Reglas:**
- Datos: nombre de quien recibe (2 a 100), celular `^9\d{8}$`, modalidad (recojo o delivery). Con delivery: distrito de la tabla 5.2 y dirección de 5 a 200 caracteres; referencia opcional de hasta 200.
- Confirmación todo o nada en una transacción: si falta stock de cualquier línea, `409 STOCK_INSUFICIENTE` con la línea afectada y nada se guarda (D-20).
- `Idempotency-Key`: repetir con la misma clave devuelve el mismo pedido; la misma clave con otro contenido responde `422 CLAVE_REUTILIZADA`.
- Código `BLZ-AAAA-NNNNNN`, correlativo anual según la hora de Lima (D-21). Estado inicial: Pendiente de pago. Precios y delivery congelados.
- Las líneas "No disponible" impiden confirmar. El carrito se vacía al confirmar.

```gherkin
Feature: Confirmación del pedido

  Scenario: Confirmar con delivery
    Given Rosa con 12 tazas blancas en el carrito y stock suficiente
    When confirma con receptor "Rosa Díaz", celular "987654321", delivery a "Miraflores", dirección "Av. Larco 123, dpto. 402"
    Then responde 201 con el código "BLZ-2026-000001" y estado "Pendiente de pago"
    And el total es S/ 252.60 (237.60 + 15.00 de Zona 2)
    And el carrito queda vacío

  Scenario Outline: Fronteras de los datos de entrega
    When Rosa confirma con <campo> igual a <valor>
    Then responde <codigo>

    Examples:
      | campo             | valor                      | codigo                          |
      | dirección         | "Av 1" (4 caracteres)      | 422 DIRECCION_INVALIDA          |
      | dirección         | "Av 12" (5 caracteres)     | 201                             |
      | dirección         | 200 caracteres             | 201                             |
      | dirección         | 201 caracteres             | 422 DIRECCION_INVALIDA          |
      | nombre receptor   | "A"                        | 422 NOMBRE_INVALIDO             |
      | celular           | "98765432"                 | 422 CELULAR_INVALIDO            |
      | distrito          | "Ancón"                    | 422 DISTRITO_SIN_COBERTURA      |

  Scenario: Falta stock en una línea
    Given Rosa con 12 tazas blancas y 5 polos celestes S, y el polo celeste S con stock 4
    When confirma
    Then responde 409 STOCK_INSUFICIENTE indicando la línea "Polo celeste S"
    And no se crea el pedido ni cambia ningún stock

  Scenario: Doble clic y corte de red
    Given Rosa confirma con la clave de idempotencia "a1b2c3"
    When la petición se repite dos veces con la misma clave
    Then las tres respuestas devuelven el mismo pedido "BLZ-2026-000001"
    And existe un solo pedido y el stock se descontó una sola vez

  Scenario: Reinicio anual del correlativo
    Given el último pedido de 2026 es "BLZ-2026-000245"
    When Rosa confirma a las 23:59:59 del 31/12/2026 hora de Lima
    Then recibe "BLZ-2026-000246"
    When Carlos confirma a las 00:00:00 del 01/01/2027 hora de Lima
    Then recibe "BLZ-2027-000001"
```


### HU-013: Costo de delivery y fecha estimada
**Prioridad:** P0 | **Depende de:** HU-024 | **Traza:** RF-005.02, RF-005.03, RN-006, RN-007, RN-010, RNF-017 | **Hallazgos:** H-013-01 a H-013-07

**Como** cliente, **quiero** saber cuánto cuesta el envío y cuándo recibiré mi pedido, **para** decidir cómo recibirlo.

**Reglas:**
- Costo según la zona del distrito (tabla 5.2). Recojo en tienda: S/ 0.00. Delivery gratis si el subtotal con descuentos es ≥ S/ 250.00 (D-22).
- El servidor recalcula el costo con el distrito enviado al confirmar. Distrito fuera de la tabla: `422 DISTRITO_SIN_COBERTURA`.
- Fecha estimada: N días hábiles (lunes a sábado) desde el día siguiente; N = 3, o 5 si el pedido suma ≥ 50 unidades (D-23). Se calcula en hora de Lima y se recalcula al pasar a En producción. Los feriados no se consideran en el MVP.
- El costo y la fecha se congelan al confirmar (RN-010).

```gherkin
Feature: Delivery y fecha estimada

  Scenario: Delivery con costo y fecha estimada
    Given Rosa con 11 tazas blancas (subtotal S/ 242.00)
    When elige delivery a "San Borja" el sábado 19/12/2026
    Then el costo de delivery es S/ 15.00 y el total S/ 257.00
    And la fecha estimada es el miércoles 23/12/2026

  Scenario Outline: Fronteras del delivery gratis y del plazo
    Given un carrito con subtotal <subtotal> y <unidades> unidades, confirmado el sábado 19/12/2026
    When elige delivery a "Lince" (Zona 1)
    Then el delivery cuesta <delivery> y la fecha estimada es <fecha>

    Examples:
      | subtotal | unidades | delivery | fecha                          |
      | 249.99   | 10       | 10.00    | 23/12/2026                     |
      | 250.00   | 10       | 0.00     | 23/12/2026                     |
      | 1543.50  | 49       | 0.00     | 23/12/2026                     |
      | 1487.50  | 50       | 0.00     | 25/12/2026 (feriado, ver D-23) |

  Scenario: Distrito sin cobertura y recojo en tienda
    When Rosa elige delivery a "Pachacámac"
    Then responde 422 DISTRITO_SIN_COBERTURA
    When elige recojo en tienda
    Then el costo de envío es S/ 0.00

  Scenario: Cambios de distrito y de costo antes de confirmar
    Given Rosa eligió "Lince" y luego "Santiago de Surco" con subtotal S/ 100.00
    And la administradora cambió la Zona 3 a S/ 22.00 antes de la confirmación
    When Rosa confirma
    Then el pedido guarda delivery S/ 22.00, el del distrito y costo vigentes al confirmar
    And un cambio posterior de la Zona 3 no altera ese pedido
```

### HU-014: Cancelar pedido
**Prioridad:** P0 | **Depende de:** HU-012 | **Traza:** RF-005.05, RN-008, RN-009 | **Hallazgos:** H-014-01 a H-014-06

**Como** cliente, **quiero** cancelar un pedido que ya no necesito, **para** que no se produzca.

**Reglas:**
- Estados cancelables: Pendiente de pago, Pago por validar, Diseño en revisión y Diseño observado (D-24). En otro estado: `409 ESTADO_NO_PERMITE_CANCELAR`.
- El cliente elige un motivo: "Ya no lo necesito", "Me equivoqué en el pedido", "Demora en la atención" u "Otro" (con texto de 10 a 200 caracteres). La administradora escribe un motivo de 10 a 300.
- Se devuelve el stock. Si había un pago validado o por validar, el pedido queda con Reembolso pendiente; la administradora lo marca como Realizado o No corresponde, con comentario.
- Pedido de otro cliente: `404 NO_ENCONTRADO`. Acción simultánea: prospera la primera; la otra recibe `409 ESTADO_CAMBIO`.

```gherkin
Feature: Cancelación de pedidos

  Scenario: Cancelar un pedido sin pagar
    Given el pedido "BLZ-2026-000001" de Rosa en "Pendiente de pago" con 12 tazas blancas
    When Rosa lo cancela con el motivo "Ya no lo necesito"
    Then responde 200 y el pedido queda "Cancelado" con reembolso "No aplica"
    And el stock de "Taza blanca 11 oz" aumenta en 12

  Scenario Outline: Estados en los que se puede cancelar
    Given el pedido de Rosa en "<estado>"
    When Rosa intenta cancelarlo
    Then responde <codigo> y el reembolso queda "<reembolso>"

    Examples:
      | estado              | codigo                              | reembolso  |
      | Pendiente de pago   | 200                                 | No aplica  |
      | Pago por validar    | 200                                 | Pendiente  |
      | Diseño en revisión  | 200                                 | Pendiente  |
      | Diseño observado    | 200                                 | Pendiente  |
      | En producción       | 409 ESTADO_NO_PERMITE_CANCELAR      | —          |
      | Entregado           | 409 ESTADO_NO_PERMITE_CANCELAR      | —          |

  Scenario: Pedido ajeno y motivo faltante
    When Carlos intenta cancelar el pedido "BLZ-2026-000001" de Rosa
    Then responde 404 NO_ENCONTRADO
    When Rosa cancela con el motivo "Otro" y el texto "No sé"
    Then responde 422 MOTIVO_INVALIDO

  Scenario: Cancelación simultánea a la aprobación del diseño
    Given el pedido de Rosa en "Diseño en revisión" con version 4
    When Rosa cancela y la administradora aprueba el diseño, ambas con version 4
    Then solo una acción prospera
    And la otra recibe 409 ESTADO_CAMBIO con el estado actual del pedido
```

### HU-015: Registrar pago
**Prioridad:** P0 | **Depende de:** HU-012 | **Traza:** RF-006.01, RF-006.02, RN-005, RN-012, RNF-005 | **Hallazgos:** H-015-01 a H-015-07

**Como** cliente, **quiero** registrar el pago de mi pedido, **para** que empiecen a prepararlo.

**Reglas:**
- Solo en Pendiente de pago; en otro estado: `409 ESTADO_NO_PERMITE_PAGO`.
- Si el pedido suma ≥ 12 unidades, el cliente elige total o adelanto del 50 % (D-25); si no, solo total. El monto lo calcula el servidor.
- Medio: Yape, Plin o transferencia. Número de operación de 6 a 20 letras o números, único por medio entre pagos no rechazados (`409 OPERACION_DUPLICADA`). Comprobante JPG, PNG o PDF de hasta 5 242 880 bytes, validado por su contenido (D-26).
- `Idempotency-Key`; un solo pago por validar por pedido. El pedido pasa a Pago por validar y la administradora recibe aviso.

```gherkin
Feature: Registro de pago

  Scenario: Pagar el adelanto con Yape
    Given el pedido "BLZ-2026-000001" de Rosa con 12 tazas, total S/ 252.60, en "Pendiente de pago"
    When elige adelanto, medio "Yape", operación "YP84512309" y sube "yape.jpg" de 300 KB
    Then responde 201 con un pago de S/ 126.30 tipo "adelanto" en estado "Por validar"
    And el pedido pasa a "Pago por validar"

  Scenario Outline: Fronteras del pago
    Given un pedido de Rosa en "Pendiente de pago" con <unidades> unidades
    When registra un pago <tipo> con operación "<operacion>" y comprobante de <bytes> bytes
    Then responde <codigo>

    Examples:
      | unidades | tipo     | operacion             | bytes     | codigo                     |
      | 11       | adelanto | YP845123              | 300000    | 422 ADELANTO_NO_PERMITIDO  |
      | 12       | adelanto | YP845123              | 300000    | 201                        |
      | 12       | total    | YP845123              | 300000    | 201                        |
      | 12       | total    | YP845                 | 300000    | 422 OPERACION_INVALIDA     |
      | 12       | total    | YP8451230000000000000 | 300000    | 422 OPERACION_INVALIDA     |
      | 12       | total    | YP845123              | 5242880   | 201                        |
      | 12       | total    | YP845123              | 5242881   | 422 ARCHIVO_MUY_GRANDE     |

  Scenario: Comprobante reutilizado y pedido no pagable
    Given existe un pago Yape no rechazado con operación "YP84512309"
    When Carlos registra un pago Yape con la operación "YP84512309"
    Then responde 409 OPERACION_DUPLICADA
    When Rosa intenta pagar un pedido "Cancelado"
    Then responde 409 ESTADO_NO_PERMITE_PAGO

  Scenario: Doble clic en "Registrar pago"
    When Rosa envía dos veces el mismo pago con la clave "p-77"
    Then ambas respuestas devuelven el mismo pago
    And el pedido tiene un solo pago "Por validar"
```

### HU-016: Validar o rechazar pago
**Prioridad:** P0 | **Depende de:** HU-015 | **Traza:** RF-006.03, RF-001.05, RNF-014 | **Hallazgos:** H-016-01 a H-016-06

**Como** administradora, **quiero** revisar cada pago registrado, **para** producir solo lo que está pagado.

**Reglas:**
- Se ve el comprobante (enlace firmado), el monto, el medio y el número de operación.
- Validar el pago total o el adelanto lleva el pedido a Diseño en revisión. Validar un saldo no cambia el estado del pedido; marca "Saldo pagado".
- Rechazar exige un motivo: "Monto no coincide", "Comprobante ilegible", "Operación no encontrada" u "Otro" con texto; el texto final tiene de 10 a 300 caracteres. Rechazar el pago total o el adelanto devuelve el pedido a Pendiente de pago (y reinicia las 48 h de D-14). No hay límite de rechazos.
- Un cliente que intenta validar: `403 SIN_PERMISO`. Doble acción: la segunda recibe `409 ESTADO_CAMBIO`.

```gherkin
Feature: Validación de pagos

  Scenario: Validar un adelanto
    Given el pago de S/ 126.30 del pedido "BLZ-2026-000001" en "Por validar"
    When la administradora lo valida
    Then el pago queda "Validado" y el pedido pasa a "Diseño en revisión"
    And Rosa recibe un correo con el nuevo estado

  Scenario Outline: Fronteras del motivo de rechazo
    When la administradora rechaza el pago con un motivo de <largo> caracteres
    Then responde <codigo>

    Examples:
      | largo | codigo                  |
      | 9     | 422 MOTIVO_INVALIDO     |
      | 10    | 200                     |
      | 300   | 200                     |
      | 301   | 422 MOTIVO_INVALIDO     |

  Scenario: Rechazo y cliente que intenta validar
    When la administradora rechaza el pago con "Monto no coincide con el comprobante"
    Then el pago queda "Rechazado" y el pedido vuelve a "Pendiente de pago"
    When Rosa envía la petición de validar su propio pago
    Then responde 403 SIN_PERMISO

  Scenario: Doble clic en "Validar"
    When la administradora envía dos veces la validación del mismo pago con version 2
    Then la primera responde 200 y la segunda 409 ESTADO_CAMBIO
    And se registra un solo evento y se envía un solo correo
```

### HU-017: Pagar el saldo
**Prioridad:** P0 | **Depende de:** HU-015, HU-016 | **Traza:** RF-006.04, RN-005 | **Hallazgos:** H-017-01 a H-017-06

**Como** cliente que pagó un adelanto, **quiero** pagar el saldo, **para** recibir mi pedido.

**Reglas:**
- Saldo = total − adelanto validado, sin otro redondeo (D-25).
- Se puede registrar desde que el adelanto está validado y el pedido está en Diseño en revisión, Diseño observado, En producción o Listo para entrega (D-27).
- Mismas reglas de medio, operación y comprobante que HU-015. Pedido sin saldo pendiente: `409 SIN_SALDO_PENDIENTE`.
- Sin saldo validado, avanzar a Entregado responde `409 SALDO_PENDIENTE`. No hay efectivo contra entrega.

```gherkin
Feature: Pago del saldo

  Scenario: Pagar y validar el saldo
    Given el pedido de 51 platos con total S/ 1 083.75 y adelanto validado de S/ 541.88, en "En producción"
    When Rosa registra el saldo con "Plin", operación "PL99001122" y "plin.png"
    Then responde 201 con un pago tipo "saldo" de S/ 541.87 en "Por validar"
    And el pedido sigue en "En producción"
    When la administradora valida el saldo
    Then el pedido muestra "Saldo pagado"

  Scenario Outline: Estados en los que se acepta el saldo
    Given un pedido con adelanto validado en "<estado>"
    When Rosa registra el saldo
    Then responde <codigo>

    Examples:
      | estado              | codigo                          |
      | Pago por validar    | 409 ESTADO_NO_PERMITE_PAGO      |
      | Diseño en revisión  | 201                             |
      | Listo para entrega  | 201                             |
      | Entregado           | 409 ESTADO_NO_PERMITE_PAGO      |

  Scenario: Entrega sin saldo y pedido pagado al 100 %
    Given un pedido con adelanto validado y saldo "Por validar", en "Listo para entrega"
    When la administradora lo avanza a "Entregado"
    Then responde 409 SALDO_PENDIENTE
    Given un pedido pagado al 100 %
    When Rosa intenta registrar un saldo
    Then responde 409 SIN_SALDO_PENDIENTE

  Scenario: Entrega y validación del saldo al mismo tiempo
    Given un pedido en "Listo para entrega" con saldo "Por validar"
    When la administradora valida el saldo y, en otra pestaña, avanza a "Entregado" con la version anterior
    Then la validación responde 200
    And el avance responde 409 ESTADO_CAMBIO; tras recargar puede avanzar a "Entregado"
```

### HU-018: Revisar diseño
**Prioridad:** P0 | **Depende de:** HU-016 | **Traza:** RF-007.01, RN-006, RN-014 | **Hallazgos:** H-018-01 a H-018-07

**Como** administradora, **quiero** aprobar, observar o rechazar el diseño del pedido, **para** imprimir solo diseños que salgan bien.

**Reglas:**
- Solo en Diseño en revisión; en otro estado: `409 ESTADO_NO_PERMITE_REVISION`. Se revisa el pedido completo (D-28).
- Observar y rechazar exigen comentario de 10 a 500 caracteres; la observación indica la línea afectada.
- Máximo 3 observaciones por pedido; la 4.ª responde `409 LIMITE_OBSERVACIONES`.
- Aprobar lleva a En producción y recalcula la fecha estimada desde ese día (D-23). Rechazar cancela el pedido, devuelve el stock y deja Reembolso pendiente (D-24).

```gherkin
Feature: Revisión de diseño

  Scenario: Aprobar el diseño
    Given el pedido "BLZ-2026-000001" en "Diseño en revisión"
    When la administradora lo aprueba el lunes 21/12/2026
    Then el pedido pasa a "En producción"
    And la fecha estimada se recalcula al jueves 24/12/2026

  Scenario Outline: Fronteras del comentario y de las observaciones
    Given el pedido en "Diseño en revisión" con <previas> observaciones anteriores
    When la administradora lo observa con un comentario de <largo> caracteres
    Then responde <codigo>

    Examples:
      | previas | largo | codigo                     |
      | 0       | 9     | 422 COMENTARIO_INVALIDO    |
      | 0       | 10    | 200                        |
      | 0       | 500   | 200                        |
      | 0       | 501   | 422 COMENTARIO_INVALIDO    |
      | 2       | 50    | 200 (3.ª observación)      |
      | 3       | 50    | 409 LIMITE_OBSERVACIONES   |

  Scenario: Rechazar el diseño de un pedido pagado
    Given el pedido de Rosa con adelanto validado, en "Diseño en revisión"
    When la administradora lo rechaza con "La imagen tiene marca de agua de un banco de fotos"
    Then el pedido queda "Cancelado" con reembolso "Pendiente"
    And el stock reservado se devuelve
    When intenta aprobar un pedido en "Pendiente de pago"
    Then responde 409 ESTADO_NO_PERMITE_REVISION

  Scenario: Doble clic en "Aprobar"
    When la administradora envía dos veces la aprobación con version 5
    Then la primera responde 200 y la segunda 409 ESTADO_CAMBIO
    And el historial tiene un solo evento "En producción"
```

### HU-019: Corregir diseño observado
**Prioridad:** P0 | **Depende de:** HU-018 | **Traza:** RF-007.02, RN-003, RN-004 | **Hallazgos:** H-019-01 a H-019-06

**Como** cliente, **quiero** corregir mi diseño observado, **para** que mi pedido continúe.

**Reglas:**
- Solo en Diseño observado; en otro estado: `409 ESTADO_CAMBIO`. El cliente ve el comentario y la línea observada.
- Solo se cambian archivo y texto, con las reglas de HU-008; cantidad, variante y precio no cambian.
- Debe cambiar al menos el archivo o el texto; si no, `422 SIN_CAMBIOS`.
- Se guarda una nueva versión numerada; las anteriores se conservan. El pedido vuelve a Diseño en revisión y la administradora recibe aviso.
- Sin plazo automático: la administradora puede cancelar con motivo (HU-014).

```gherkin
Feature: Corrección de diseño observado

  Scenario: Corregir y reenviar
    Given el pedido de Rosa en "Diseño observado" con el comentario "El logo está pixelado; sube una imagen de mayor resolución"
    When Rosa sube "logo_hd.png" de 3000 × 2000 px y reenvía
    Then responde 200 y el pedido vuelve a "Diseño en revisión"
    And el diseño queda en la versión 2 y la versión 1 se conserva en el historial

  Scenario Outline: Qué se puede cambiar al corregir
    Given el pedido de Rosa en "Diseño observado"
    When reenvía <cambio>
    Then responde <codigo>

    Examples:
      | cambio                                           | codigo                        |
      | sin cambiar archivo ni texto                     | 422 SIN_CAMBIOS               |
      | solo un texto nuevo de 30 caracteres             | 200                           |
      | un archivo de 1499 px en su lado mayor           | 422 RESOLUCION_INSUFICIENTE   |
      | la cantidad de 12 a 20                           | 422 CAMPO_NO_EDITABLE         |

  Scenario: Pedido que ya no está observado
    Given la administradora canceló el pedido observado
    When Rosa intenta reenviar su corrección
    Then responde 409 ESTADO_CAMBIO

  Scenario: Doble reenvío
    When Rosa envía dos veces la misma corrección con version 6
    Then la primera responde 200 y la segunda 409 ESTADO_CAMBIO
    And existe una sola versión nueva del diseño
```

### HU-020: Avance de producción y entrega
**Prioridad:** P0 | **Depende de:** HU-017, HU-018 | **Traza:** RF-007.03, RN-006, RNF-014 | **Hallazgos:** H-020-01 a H-020-06

**Como** administradora, **quiero** avanzar el estado del pedido mientras lo produzco y entrego, **para** que el cliente sepa cómo va.

**Reglas:**
- Solo avanza: En producción → Listo para entrega → Entregado (D-29). Cualquier otro cambio: `409 ESTADO_NO_PERMITE_AVANCE`.
- Entregado exige saldo validado si hubo adelanto: `409 SALDO_PENDIENTE` (D-27). Se guardan fecha y hora reales de entrega.
- Recojo y delivery siguen el mismo flujo; el aviso de Listo para entrega dice "Listo para recoger" o "Sale en reparto".
- Un cliente que intenta avanzar: `403 SIN_PERMISO`. Cada avance deja un evento inalterable.

```gherkin
Feature: Producción y entrega

  Scenario: Llevar un pedido hasta Entregado
    Given el pedido "BLZ-2026-000001" en "En producción", pagado al 100 %
    When la administradora lo avanza a "Listo para entrega" y luego a "Entregado"
    Then cada paso responde 200
    And el historial muestra ambos eventos con fecha, hora y usuaria
    And se guarda la fecha y hora real de entrega

  Scenario Outline: Avances permitidos
    Given un pedido en "<desde>"
    When la administradora intenta pasarlo a "<hacia>"
    Then responde <codigo>

    Examples:
      | desde               | hacia               | codigo                          |
      | En producción       | Listo para entrega  | 200                             |
      | En producción       | Entregado           | 409 ESTADO_NO_PERMITE_AVANCE    |
      | Listo para entrega  | En producción       | 409 ESTADO_NO_PERMITE_AVANCE    |
      | Entregado           | Listo para entrega  | 409 ESTADO_NO_PERMITE_AVANCE    |

  Scenario: Cliente que intenta avanzar su pedido
    When Rosa envía la petición de avanzar su pedido a "Entregado"
    Then responde 403 SIN_PERMISO

  Scenario: Doble clic en "Avanzar"
    Given el pedido en "En producción" con version 7
    When la administradora pulsa "Avanzar" dos veces seguidas
    Then el pedido queda en "Listo para entrega"
    And la segunda petición responde 409 ESTADO_CAMBIO, sin saltar a "Entregado"
```

### HU-021: Consultar estado e historial del pedido
**Prioridad:** P0 | **Depende de:** HU-012 | **Traza:** RF-008.01, RN-009, RNF-006, RNF-014, RNF-017 | **Hallazgos:** H-021-01 a H-021-06

**Como** cliente, **quiero** ver el estado de mis pedidos, **para** saber cuándo los recibiré.

**Reglas:**
- "Mis pedidos" lista solo los del cliente, más reciente primero, 10 por página, con código, fecha, total y estado. Se puede buscar por código.
- El detalle muestra líneas, entrega, fecha estimada, pagos (tipo, medio, monto, estado y motivo de rechazo), reembolso y la línea de tiempo con fecha `dd/mm/aaaa hh:mm` en hora de Lima y comentarios escapados.
- Sin pedidos: "Aún no tienes pedidos" y enlace "Ver catálogo". Pedido ajeno: `404 NO_ENCONTRADO`.
- La información se actualiza al recargar; no hay tiempo real en el MVP.

```gherkin
Feature: Estado e historial del pedido

  Scenario: Ver la línea de tiempo
    Given el pedido "BLZ-2026-000001" de Rosa confirmado, pagado, observado, corregido y aprobado
    When Rosa abre su detalle
    Then ve los eventos en orden con fecha y hora de Lima, cada uno con su comentario
    And ve el pago de S/ 126.30 "Validado" y el estado actual "En producción"

  Scenario Outline: Paginación de "Mis pedidos"
    Given Rosa tiene <total> pedidos
    When abre la página <pagina>
    Then ve <filas> pedidos

    Examples:
      | total | pagina | filas |
      | 0     | 1      | 0, con "Aún no tienes pedidos" |
      | 10    | 1      | 10    |
      | 11    | 2      | 1     |

  Scenario: Pedido ajeno y comentario con HTML
    When Carlos abre "BLZ-2026-000001"
    Then responde 404 NO_ENCONTRADO
    Given un comentario de observación "<script>alert(1)</script> revisa el logo"
    When Rosa abre el detalle
    Then el comentario se muestra como texto y no se ejecuta ningún script

  Scenario: Estado que cambia mientras se mira
    Given Rosa abrió el detalle con el estado "Diseño en revisión"
    When la administradora aprueba el diseño y Rosa recarga la página
    Then Rosa ve "En producción"
```

### HU-022: Avisos por correo
**Prioridad:** P0 | **Depende de:** HU-012 | **Traza:** RF-008.02, RF-008.03 | **Hallazgos:** H-022-01 a H-022-06

**Como** cliente, **quiero** recibir un correo cuando cambie el estado de mi pedido, **para** enterarme sin entrar a la web.

**Reglas:**
- Se envía en cada evento de la sección 6, incluida la cancelación automática (D-30).
- Asunto: "Tu pedido BLZ-AAAA-NNNNNN ahora está: <estado>". Cuerpo: código, estado, fecha estimada y enlace. Nunca comprobantes, diseños ni datos de pago.
- Envío en segundo plano con 3 reintentos de espera creciente; un fallo queda registrado y no revierte la operación.
- Un correo por evento y destinatario. Fuera de producción, los correos van a un buzón de pruebas.
- La administradora recibe correo y ve los contadores "Pagos por validar" y "Diseños por revisar" en el panel.

```gherkin
Feature: Avisos por correo

  Scenario: Correo al validar un pago
    When la administradora valida el pago del pedido "BLZ-2026-000001"
    Then Rosa recibe un correo con asunto "Tu pedido BLZ-2026-000001 ahora está: Diseño en revisión"
    And el cuerpo tiene el código, el estado, la fecha estimada y un enlace, sin el comprobante

  Scenario Outline: Reintentos del proveedor de correo
    Given el proveedor de correo falla <fallos> veces seguidas
    When se envía el aviso de un cambio de estado
    Then <resultado>

    Examples:
      | fallos | resultado                                                    |
      | 0      | el correo se envía al primer intento                         |
      | 3      | el correo se envía en el 4.º intento                         |
      | 4      | el envío queda registrado como fallido tras 3 reintentos     |

  Scenario: Fallo de correo sin revertir la operación
    Given el proveedor de correo está caído
    When la administradora aprueba un diseño
    Then responde 200 y el pedido queda "En producción"

  Scenario: Evento procesado dos veces
    When el aviso "pago validado" del pedido "BLZ-2026-000001" se procesa dos veces
    Then Rosa recibe un solo correo
```

### HU-023: Panel de pedidos
**Prioridad:** P0 | **Depende de:** HU-012 | **Traza:** RF-009.01, RF-009.02, RNF-008 | **Hallazgos:** H-023-01 a H-023-06

**Como** administradora, **quiero** ver todos los pedidos con filtros y un resumen, **para** organizar el trabajo del día.

**Reglas:**
- Filtros: estado; rango por fecha de confirmación con ambos extremos incluidos, en hora de Lima; cliente por nombre o correo, parcial y sin distinguir mayúsculas.
- Inicio posterior al fin: `422 RANGO_INVALIDO`. Sin resultados: "No hay pedidos con estos filtros".
- 20 por página, más reciente primero. Respuesta ≤ 3 s con 1 000 pedidos.
- El resumen cuenta todos los pedidos por estado, sin filtros, más los contadores de pagos por validar y diseños por revisar.

```gherkin
Feature: Panel de pedidos

  Scenario: Filtrar los pedidos por validar
    Given 3 pedidos en "Pago por validar" y 5 en otros estados
    When la administradora filtra por "Pago por validar"
    Then ve 3 pedidos, el más reciente primero
    And el resumen muestra 8 pedidos en total, repartidos por estado

  Scenario Outline: Fronteras del rango de fechas
    Given un pedido confirmado el <fecha> hora de Lima
    When la administradora filtra del 01/12/2026 al 15/12/2026
    Then el pedido <aparece>

    Examples:
      | fecha                 | aparece    |
      | 30/11/2026 23:59:59   | no aparece |
      | 01/12/2026 00:00:00   | aparece    |
      | 15/12/2026 23:59:59   | aparece    |
      | 16/12/2026 00:00:00   | no aparece |

  Scenario: Rango inválido y filtro sin resultados
    When filtra del 15/12/2026 al 01/12/2026
    Then responde 422 RANGO_INVALIDO
    When filtra por el cliente "zzzz"
    Then ve "No hay pedidos con estos filtros"

  Scenario: Filtro parcial por cliente y paginación
    Given 25 pedidos de "Rosa Díaz"
    When filtra por "ROSA"
    Then la página 1 muestra 20 pedidos y la página 2 muestra 5
```

### HU-024: Zonas de delivery
**Prioridad:** P0 | **Depende de:** HU-004 | **Traza:** RF-009.04, RN-007, RN-010 | **Hallazgos:** H-024-01 a H-024-06

**Como** administradora, **quiero** definir las zonas de delivery con sus distritos y costos, **para** cobrar el envío correcto.

**Reglas:**
- Nombre único de 3 a 40 caracteres. Costo de S/ 0.00 a S/ 100.00 con 2 decimales.
- Distritos de una lista cerrada de Lima Metropolitana; un distrito pertenece a una sola zona: `409 DISTRITO_EN_OTRA_ZONA`.
- Desactivar una zona deja sus distritos sin cobertura para pedidos nuevos; los confirmados conservan su costo (RN-010).
- No se elimina; se desactiva.

```gherkin
Feature: Zonas de delivery

  Scenario: Crear una zona
    When la administradora crea "Zona 4" con costo 25.00 y el distrito "Carabayllo"
    Then responde 201
    And un cliente puede elegir delivery a "Carabayllo" por S/ 25.00

  Scenario Outline: Fronteras del costo
    When la administradora guarda una zona con costo <costo>
    Then responde <codigo>

    Examples:
      | costo  | codigo                |
      | -0.01  | 422 COSTO_INVALIDO    |
      | 0.00   | 200                   |
      | 100.00 | 200                   |
      | 100.01 | 422 COSTO_INVALIDO    |

  Scenario: Distrito repetido, inexistente y zona desactivada
    When agrega "Miraflores" a "Zona 1"
    Then responde 409 DISTRITO_EN_OTRA_ZONA
    When agrega el distrito "Gotham"
    Then responde 422 DISTRITO_INVALIDO
    When desactiva "Zona 3"
    Then un cliente que elige "La Molina" recibe 422 DISTRITO_SIN_COBERTURA
    And los pedidos confirmados con Zona 3 conservan su costo

  Scenario: Cambio de costo mientras un cliente confirma
    Given Rosa está por confirmar con delivery a "Lince" (Zona 1, S/ 10.00) y subtotal S/ 80.00
    When la administradora cambia la Zona 1 a S/ 12.00 y luego Rosa confirma
    Then el pedido guarda S/ 12.00
    And si Rosa confirmó antes del cambio, su pedido conserva S/ 10.00
```

---

## 8. Backlog posterior al MVP

Sin cambios frente a la versión 1.0; se refinarán cuando entren a una versión.

| HU | Título | Prioridad | Traza |
|---|---|---|---|
| HU-025 | Cupones de descuento | P1 | RF-004.04 |
| HU-026 | Reporte de ventas y exportación | P1 | RF-009.05, RF-009.06 |
| HU-027 | Operario de producción | P1 | RF-007.04 |

---

## 9. Trazabilidad

| HU | Título | Depende de | Requerimientos | Hallazgos resueltos | Escenarios |
|---|---|---|---|---|---|
| HU-001 | Registro de cliente | — | RF-001.01, RF-001.05, RNF-002, RNF-006, RNF-015 | 7 | 5 |
| HU-002 | Inicio y cierre de sesión | HU-001 | RF-001.02, RF-001.04, RNF-006, RNF-007 | 7 | 4 |
| HU-003 | Recuperación de contraseña | HU-001, HU-022 | RF-001.03 | 6 | 4 |
| HU-004 | Acceso según rol | HU-002 | RF-001.05, RNF-003, RNF-004, RNF-005, RN-009 | 6 | 4 |
| HU-005 | Ver catálogo y detalle de producto | HU-006, HU-007 | RF-002.01, RF-002.02, RN-011, RNF-008 | 6 | 4 |
| HU-006 | Gestionar productos, variantes y precios | HU-004 | RF-002.03, RF-002.04, RN-001, RN-010, RNF-006 | 7 | 4 |
| HU-007 | Gestionar insumos y stock | HU-006 | RF-009.03, RN-011, RNF-014 | 6 | 4 |
| HU-008 | Subir diseño y texto personalizado | HU-005 | RF-003.01, RF-003.02, RN-003, RN-004, RNF-005, RNF-006 | 7 | 4 |
| HU-009 | Vista previa del producto personalizado | HU-008 | RF-003.03, RNF-006, RNF-009 | 6 | 4 |
| HU-010 | Cotizar con descuento por volumen | HU-005 | RF-004.01, RN-002, RNF-003, RNF-016 | 6 | 4 |
| HU-011 | Carrito de compras | HU-008, HU-010 | RF-004.02, RNF-003 | 6 | 4 |
| HU-012 | Confirmar pedido | HU-007, HU-011, HU-013 | RF-005.01, RF-005.04, RF-005.06, RN-010, RN-011, RN-013 | 7 | 5 |
| HU-013 | Costo de delivery y fecha estimada | HU-024 | RF-005.02, RF-005.03, RN-006, RN-007, RN-010, RNF-017 | 7 | 4 |
| HU-014 | Cancelar pedido | HU-012 | RF-005.05, RN-008, RN-009 | 6 | 4 |
| HU-015 | Registrar pago | HU-012 | RF-006.01, RF-006.02, RN-005, RN-012, RNF-005 | 7 | 4 |
| HU-016 | Validar o rechazar pago | HU-015 | RF-006.03, RF-001.05, RNF-014 | 6 | 4 |
| HU-017 | Pagar el saldo | HU-015, HU-016 | RF-006.04, RN-005 | 6 | 4 |
| HU-018 | Revisar diseño | HU-016 | RF-007.01, RN-006, RN-014 | 7 | 4 |
| HU-019 | Corregir diseño observado | HU-018 | RF-007.02, RN-003, RN-004 | 6 | 4 |
| HU-020 | Avance de producción y entrega | HU-017, HU-018 | RF-007.03, RN-006, RNF-014 | 6 | 4 |
| HU-021 | Consultar estado e historial del pedido | HU-012 | RF-008.01, RN-009, RNF-006, RNF-014, RNF-017 | 6 | 4 |
| HU-022 | Avisos por correo | HU-012 | RF-008.02, RF-008.03 | 6 | 4 |
| HU-023 | Panel de pedidos | HU-012 | RF-009.01, RF-009.02, RNF-008 | 6 | 4 |
| HU-024 | Zonas de delivery | HU-004 | RF-009.04, RN-007, RN-010 | 6 | 4 |
