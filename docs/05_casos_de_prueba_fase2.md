# Fase 2 — Casos de prueba funcionales

**Proyecto:** BLZ Sublimación — MVP
**Fecha:** 19 de diciembre de 2026
**Entrada:** `04_historias_usuario_refinadas.md` (v2.0, aprobada en el Quality Gate 1)
**Técnicas ISTQB:** partición de equivalencia (EP), valores límite (BVA), tabla de decisión (TD), transición de estados (TE), concurrencia e idempotencia (CONC), seguridad (SEC) y adivinanza de errores (EG).

---

## 1. Enfoque

1. Cada escenario Gherkin aprobado se convierte en un caso de prueba.
2. En los `Scenario Outline`, **cada fila de `Examples` es un caso propio**, porque cada valor límite se ejecuta y se evidencia por separado.
3. Se agregan casos transversales: tres flujos de extremo a extremo y los requerimientos no funcionales que no caben en una sola historia.
4. Todos los casos usan datos concretos (sección 3). No hay datos genéricos.

**Columna Ej.:** `API` = se ejecuta contra el servidor; `UI` = se ejecuta en el navegador con captura de pantalla; `NS` = no simulable en el entorno de prueba y se registra como `BLOCKED`.

## 2. Requisitos del entorno de prueba

| ID | Requisito |
|---|---|
| E-01 | Reloj controlable, para plazos, bloqueos, enlaces que vencen y cancelación a las 48 h. |
| E-02 | Buzón de correo de pruebas que guarda cada correo enviado, y la opción de simular la caída del proveedor. |
| E-03 | Base de datos que se reinicia con los datos de la sección 3 antes de cada caso. |
| E-04 | Navegador automatizado con ventana configurable (1280 px y 360 px) para los casos `UI`. |

## 3. Datos de prueba

**Usuarios**

| Alias | Correo | Celular | Contraseña | Rol |
|---|---|---|---|---|
| Rosa | rosa.diaz@correo.test | 987654321 | Blz2026clave | Cliente |
| Carlos | carlos.quispe@correo.test | 912345678 | Blz2026clave | Cliente |
| Lucía | lucia.ramos@correo.test (se registra en TC de E2E) | 945678123 | Blz2026clave | Cliente |
| Administradora | admin@blzsublimacion.test | — | Blz2026Admin | Administradora |

**Catálogo y zonas:** tablas 5.1 y 5.2 de las historias refinadas. Stock inicial de 100 unidades por insumo y mínimo de 10, salvo que el caso indique otro valor.

**Archivos de prueba**

| Archivo | Características |
|---|---|
| logo_cumple.png | PNG de 2000 × 1500 px, 2 MB |
| iniciales.png | PNG de 1600 × 1600 px |
| logo_hd.png | PNG de 3000 × 2000 px |
| diseño_1499.png / diseño_1500.png | PNG de 1499 × 1000 px y de 1500 × 1000 px |
| diseño_10MB.pdf / diseño_10MB+1.pdf | PDF de 10 485 760 bytes y de 10 485 761 bytes |
| foto.png | Ejecutable con extensión .png |
| vacio.jpg | 0 bytes |
| arte.gif / arte.pdf | GIF válido; PDF válido de 1 página |
| yape.jpg / plin.png | Comprobantes de 300 KB |
| comprobante_5MB.pdf / comprobante_5MB+1.pdf | 5 242 880 bytes y 5 242 881 bytes |

**Reloj de referencia:** sábado 19/12/2026 09:00 hora de Lima, salvo que el caso fije otra fecha.

---

## 4. Casos de prueba por historia

### HU-001: Registro de cliente

**Traza:** RF-001.01, RF-001.05, RNF-002, RNF-006, RNF-015 | **Hallazgos resueltos:** 7 | **Casos:** 12

| ID | Escenario | Técnica | Precondición | Pasos | Resultado esperado | Ej. |
|---|---|---|---|---|---|---|
| TC-001 | Registro exitoso | EP | un visitante sin cuenta | se registra con nombres "Rosa", apellidos "Díaz Quispe", correo "rosa.diaz@correo.test", celular "987654321", contraseña "Blz2026clave" y acepta el tratamiento de datos | el sistema responde 201; la cuenta queda activa con el rol "cliente"; la sesión queda iniciada | API |
| TC-002 | Fronteras de la contraseña y del celular [contrasena=Blz2026, celular=987654321] | BVA | un visitante sin cuenta | se registra con contraseña "Blz2026" y celular "987654321" | el sistema responde 422 CONTRASENA_INVALIDA (7 caract.) | API |
| TC-003 | Fronteras de la contraseña y del celular [contrasena=Blz20260, celular=987654321] | BVA | un visitante sin cuenta | se registra con contraseña "Blz20260" y celular "987654321" | el sistema responde 201 (8 caracteres) | API |
| TC-004 | Fronteras de la contraseña y del celular [contrasena=abcdefgh, celular=987654321] | BVA | un visitante sin cuenta | se registra con contraseña "abcdefgh" y celular "987654321" | el sistema responde 422 CONTRASENA_INVALIDA (sin número) | API |
| TC-005 | Fronteras de la contraseña y del celular [contrasena=B1aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa, celular=987654321] | BVA | un visitante sin cuenta | se registra con contraseña "B1aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa" y celular "987654321" | el sistema responde 201 (64 caracteres) | API |
| TC-006 | Fronteras de la contraseña y del celular [contrasena=B1aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa, celular=987654321] | BVA | un visitante sin cuenta | se registra con contraseña "B1aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa" y celular "987654321" | el sistema responde 422 CONTRASENA_INVALIDA (65) | API |
| TC-007 | Fronteras de la contraseña y del celular [contrasena=Blz2026clave, celular=98765432] | BVA | un visitante sin cuenta | se registra con contraseña "Blz2026clave" y celular "98765432" | el sistema responde 422 CELULAR_INVALIDO (8 dígitos) | API |
| TC-008 | Fronteras de la contraseña y del celular [contrasena=Blz2026clave, celular=9876543210] | BVA | un visitante sin cuenta | se registra con contraseña "Blz2026clave" y celular "9876543210" | el sistema responde 422 CELULAR_INVALIDO (10 dígitos) | API |
| TC-009 | Fronteras de la contraseña y del celular [contrasena=Blz2026clave, celular=887654321] | BVA | un visitante sin cuenta | se registra con contraseña "Blz2026clave" y celular "887654321" | el sistema responde 422 CELULAR_INVALIDO (no empieza en 9) | API |
| TC-010 | Correo ya registrado, con otras mayúsculas | EG | existe la cuenta "rosa.diaz@correo.test" | un visitante se registra con el correo "Rosa.Diaz@Correo.test" | el sistema responde 409 CORREO_REGISTRADO; no se crea otra cuenta | API |
| TC-011 | Doble envío y rol manipulado | CONC | un visitante que envía dos veces seguidas el mismo registro, con el campo "rol" igual a "administradora" | el servidor procesa ambas peticiones | la primera responde 201 y la segunda 409 CORREO_REGISTRADO; existe una sola cuenta, con el rol "cliente" | API |
| TC-012 | Registro sin consentimiento | EG | un visitante sin cuenta | envía el registro sin aceptar el tratamiento de datos | el sistema responde 422 CONSENTIMIENTO_REQUERIDO | API |

### HU-002: Inicio y cierre de sesión

**Traza:** RF-001.02, RF-001.04, RNF-006, RNF-007 | **Hallazgos resueltos:** 7 | **Casos:** 9

| ID | Escenario | Técnica | Precondición | Pasos | Resultado esperado | Ej. |
|---|---|---|---|---|---|---|
| TC-013 | Inicio y cierre exitosos | EP | la clienta "rosa.diaz@correo.test" con contraseña "Blz2026clave" | 1) inicia sesión con esos datos 2) cierra sesión | 1) el sistema responde 200 y crea una cookie HttpOnly, Secure y SameSite 2) su siguiente petición a "Mis pedidos" responde 401 NO_AUTENTICADO | API |
| TC-014 | Fronteras del bloqueo y de la inactividad [accion=falla 4 veces seguidas y luego usa la contraseña correcta] | BVA | la clienta "rosa.diaz@correo.test" | falla 4 veces seguidas y luego usa la contraseña correcta | responde 200 y el conteo vuelve a 0 | API |
| TC-015 | Fronteras del bloqueo y de la inactividad [accion=falla 5 veces seguidas y luego usa la contraseña correcta] | BVA | la clienta "rosa.diaz@correo.test" | falla 5 veces seguidas y luego usa la contraseña correcta | responde 423 CUENTA_BLOQUEADA | API |
| TC-016 | Fronteras del bloqueo y de la inactividad [accion=quedó bloqueada y reintenta a los 14:59 min con la contraseña correcta] | BVA | la clienta "rosa.diaz@correo.test" | quedó bloqueada y reintenta a los 14:59 min con la contraseña correcta | responde 423 CUENTA_BLOQUEADA | API |
| TC-017 | Fronteras del bloqueo y de la inactividad [accion=quedó bloqueada y reintenta a los 15:00 min con la contraseña correcta] | BVA | la clienta "rosa.diaz@correo.test" | quedó bloqueada y reintenta a los 15:00 min con la contraseña correcta | responde 200 | API |
| TC-018 | Fronteras del bloqueo y de la inactividad [accion=inicia sesión y hace una petición a los 29:59 min sin actividad] | BVA | la clienta "rosa.diaz@correo.test" | inicia sesión y hace una petición a los 29:59 min sin actividad | responde 200 | API |
| TC-019 | Fronteras del bloqueo y de la inactividad [accion=inicia sesión y hace una petición a los 30:00 min sin actividad] | BVA | la clienta "rosa.diaz@correo.test" | inicia sesión y hace una petición a los 30:00 min sin actividad | responde 401 NO_AUTENTICADO | API |
| TC-020 | Mismo mensaje para correo inexistente y contraseña errónea | SEC | — | se intenta iniciar sesión con "noexiste@correo.test" y luego con "rosa.diaz@correo.test" y una contraseña errónea | ambos intentos responden 401 CREDENCIALES_INVALIDAS con el mensaje "Correo o contraseña incorrectos" | API |
| TC-021 | Sesiones en dos dispositivos | CONC | la clienta tiene sesión en el celular y en la computadora | cierra sesión en el celular | la sesión del celular responde 401 NO_AUTENTICADO; la sesión de la computadora sigue respondiendo 200 | API |

### HU-003: Recuperación de contraseña

**Traza:** RF-001.03 | **Hallazgos resueltos:** 6 | **Casos:** 5

| ID | Escenario | Técnica | Precondición | Pasos | Resultado esperado | Ej. |
|---|---|---|---|---|---|---|
| TC-022 | Recuperación exitosa | EP | la clienta "rosa.diaz@correo.test" con sesión abierta en la computadora | pide recuperar su contraseña y usa el enlace recibido para definir "Nueva2026clave" | el sistema responde 200; puede iniciar sesión con "Nueva2026clave"; la sesión de la computadora responde 401 NO_AUTENTICADO | API |
| TC-023 | Vigencia del enlace [hora=10:29:59] | BVA | un enlace de recuperación emitido a las 10:00:00 | se usa a las 10:29:59 | el sistema responde 200 | API |
| TC-024 | Vigencia del enlace [hora=10:30:00] | BVA | un enlace de recuperación emitido a las 10:00:00 | se usa a las 10:30:00 | el sistema responde 410 ENLACE_VENCIDO | API |
| TC-025 | Correo inexistente, enlace reutilizado y enlace anterior | EG | — | 1) se pide recuperar "noexiste@correo.test" 2) se usa por segunda vez un enlace ya utilizado 3) se piden dos enlaces seguidos y se usa el primero | 1) responde 200 con el mismo mensaje y no se envía ningún correo 2) responde 410 ENLACE_VENCIDO 3) responde 410 ENLACE_VENCIDO | API |
| TC-026 | Cuenta bloqueada que recupera su contraseña | TE | la clienta está bloqueada por 5 intentos fallidos | define una contraseña nueva con el enlace | su cuenta queda desbloqueada y puede iniciar sesión de inmediato | API |

### HU-004: Acceso según rol

**Traza:** RF-001.05, RNF-003, RNF-004, RNF-005, RN-009 | **Hallazgos resueltos:** 6 | **Casos:** 9

| ID | Escenario | Técnica | Precondición | Pasos | Resultado esperado | Ej. |
|---|---|---|---|---|---|---|
| TC-027 | Cada rol accede a lo suyo | EP | la clienta Rosa con el pedido "BLZ-2026-000001" | 1) consulta su pedido 2) la administradora consulta el panel de pedidos | 1) responde 200 2) responde 200 | API |
| TC-028 | Respuestas por rol y por dueño del recurso [quien=un visitante sin sesión, recurso="Mis pedidos"] | TD | un visitante sin sesión | pide "Mis pedidos" | responde 401 NO_AUTENTICADO | API |
| TC-029 | Respuestas por rol y por dueño del recurso [quien=la clienta Rosa, recurso=el panel de pedidos] | TD | la clienta Rosa | pide el panel de pedidos | responde 403 SIN_PERMISO | API |
| TC-030 | Respuestas por rol y por dueño del recurso [quien=la clienta Rosa, recurso=validar un pago] | TD | la clienta Rosa | pide validar un pago | responde 403 SIN_PERMISO | API |
| TC-031 | Respuestas por rol y por dueño del recurso [quien=el cliente Carlos, recurso=el pedido "BLZ-2026-000001" de Rosa] | TD | el cliente Carlos | pide el pedido "BLZ-2026-000001" de Rosa | responde 404 NO_ENCONTRADO | API |
| TC-032 | Respuestas por rol y por dueño del recurso [quien=el cliente Carlos, recurso=el pedido inexistente "BLZ-2026-999999"] | TD | el cliente Carlos | pide el pedido inexistente "BLZ-2026-999999" | responde 404 NO_ENCONTRADO | API |
| TC-033 | Respuestas por rol y por dueño del recurso [quien=el cliente Carlos, recurso=el comprobante del pago de Rosa] | TD | el cliente Carlos | pide el comprobante del pago de Rosa | responde 404 NO_ENCONTRADO | API |
| TC-034 | Enlace de archivo vencido o sin sesión | SEC | Rosa obtuvo a las 10:00:00 el enlace de descarga de su diseño | el enlace se usa a las 10:05:01 | responde 403 ENLACE_DESCARGA_VENCIDO; la ruta directa del archivo sin firma responde 403 | API |
| TC-035 | Visitante que intenta agregar al carrito | SEC | un visitante que cotizó 12 polos | pulsa "Agregar al carrito" | la interfaz lo lleva al inicio de sesión; al iniciar sesión vuelve al mismo producto con la cotización | UI |

### HU-005: Ver catálogo y detalle de producto

**Traza:** RF-002.01, RF-002.02, RN-011, RNF-008 | **Hallazgos resueltos:** 6 | **Casos:** 5

| ID | Escenario | Técnica | Precondición | Pasos | Resultado esperado | Ej. |
|---|---|---|---|---|---|---|
| TC-036 | Ver catálogo y detalle | EP | el catálogo de la tabla 5.1 con stock en todas las variantes | 1) un visitante abre el catálogo 2) abre el detalle del polo | 1) ve los 9 productos activos, cada uno con foto, nombre y precio "Desde"; la tarjeta del tomatodo muestra "Desde S/ 32.00" 2) ve tallas S, M, L, XL, colores blanco, gris claro, celeste y rosado, el área de impresión y S/ 35.00 | API |
| TC-037 | Disponibilidad según stock [stock=0] | BVA | el producto "Taza mágica" con stock 0 | un visitante abre su detalle | el producto se muestra como "Agotado" | API |
| TC-038 | Disponibilidad según stock [stock=1] | BVA | el producto "Taza mágica" con stock 1 | un visitante abre su detalle | el producto se muestra como "Disponible" | API |
| TC-039 | Producto desactivado por URL | SEC | la administradora desactivó la "Lámina de metal" | un visitante abre la URL de su detalle | responde 404 NO_ENCONTRADO; no aparece en el catálogo | API |
| TC-040 | El stock se acaba mientras el cliente mira | CONC | Rosa abrió el detalle del polo blanco M cuando tenía stock 1; otro cliente confirmó el último polo blanco M | Rosa agrega el polo blanco M al carrito | responde 409 STOCK_INSUFICIENTE | API |

### HU-006: Gestionar productos, variantes y precios

**Traza:** RF-002.03, RF-002.04, RN-001, RN-010, RNF-006 | **Hallazgos resueltos:** 7 | **Casos:** 8

| ID | Escenario | Técnica | Precondición | Pasos | Resultado esperado | Ej. |
|---|---|---|---|---|---|---|
| TC-041 | Crear variante y cambiar precio | EP | la administradora en el panel de catálogo | 1) crea la variante "Polo — celeste — L" con precio 35.00 e insumo "Polo celeste L" 2) cambia el precio de "Taza blanca 11 oz" a 24.00 | 1) responde 201 2) el catálogo muestra S/ 24.00; el pedido "BLZ-2026-000001", confirmado antes a S/ 22.00, conserva S/ 22.00 | API |
| TC-042 | Fronteras del precio [precio=0.00] | BVA | — | la administradora guarda una variante con precio 0.00 | responde 422 PRECIO_INVALIDO | API |
| TC-043 | Fronteras del precio [precio=0.01] | BVA | — | la administradora guarda una variante con precio 0.01 | responde 200 | API |
| TC-044 | Fronteras del precio [precio=9999.99] | BVA | — | la administradora guarda una variante con precio 9999.99 | responde 200 | API |
| TC-045 | Fronteras del precio [precio=10000.00] | BVA | — | la administradora guarda una variante con precio 10000.00 | responde 422 PRECIO_INVALIDO | API |
| TC-046 | Fronteras del precio [precio=12.345] | BVA | — | la administradora guarda una variante con precio 12.345 | responde 422 PRECIO_INVALIDO | API |
| TC-047 | Variante no sublimable o repetida | EG | — | 1) la administradora crea "Polo — negro — M" 2) crea por segunda vez "Polo — blanco — M" | 1) responde 422 VARIANTE_NO_SUBLIMABLE 2) responde 409 VARIANTE_DUPLICADA | API |
| TC-048 | Cambio de precio mientras un cliente confirma | CONC | Rosa tiene en su carrito 1 taza blanca a S/ 22.00 | la administradora cambia el precio a 24.00 y luego Rosa confirma | el pedido se crea con el precio vigente al confirmar, S/ 24.00; la pantalla de confirmación mostró el precio actualizado antes de confirmar | API |

### HU-007: Gestionar insumos y stock

**Traza:** RF-009.03, RN-011, RNF-014 | **Hallazgos resueltos:** 6 | **Casos:** 6

| ID | Escenario | Técnica | Precondición | Pasos | Resultado esperado | Ej. |
|---|---|---|---|---|---|---|
| TC-049 | Descuento y devolución de stock | EP | el insumo "Taza blanca 11 oz" con stock 30 y mínimo 10 | 1) Rosa confirma un pedido de 12 tazas blancas 2) Rosa cancela el pedido | 1) el stock queda en 18 2) el stock vuelve a 30 | API |
| TC-050 | Fronteras de la alerta de stock mínimo [inicial=21, cantidad=11] | BVA | el insumo "Taza blanca 11 oz" con stock 21 y mínimo 10 | se confirma un pedido de 11 tazas blancas | el stock queda en 10 y no se emite alerta | API |
| TC-051 | Fronteras de la alerta de stock mínimo [inicial=21, cantidad=12] | BVA | el insumo "Taza blanca 11 oz" con stock 21 y mínimo 10 | se confirma un pedido de 12 tazas blancas | el stock queda en 9 y se emite una alerta | API |
| TC-052 | Fronteras de la alerta de stock mínimo [inicial=9, cantidad=1] | BVA | el insumo "Taza blanca 11 oz" con stock 9 y mínimo 10 | se confirma un pedido de 1 tazas blancas | el stock queda en 8 y no se emite una nueva alerta | API |
| TC-053 | Pedido sin pago que se cancela solo | TE | el pedido "BLZ-2026-000010" entró a Pendiente de pago a las 09:00 del 19/12/2026 con 5 polos blancos M | son las 09:00 del 21/12/2026 | el pedido pasa a Cancelado por el sistema; el stock del "Polo blanco M" aumenta en 5 | API |
| TC-054 | Últimas unidades pedidas a la vez | CONC | el insumo "Gorra visera negra" con stock 3 | Rosa y Carlos confirman al mismo tiempo pedidos de 3 gorras visera negra | un pedido se crea con 201 y el otro responde 409 STOCK_INSUFICIENTE; el stock queda en 0, nunca negativo | API |

### HU-008: Subir diseño y texto personalizado

**Traza:** RF-003.01, RF-003.02, RN-003, RN-004, RNF-005, RNF-006 | **Hallazgos resueltos:** 7 | **Casos:** 11

| ID | Escenario | Técnica | Precondición | Pasos | Resultado esperado | Ej. |
|---|---|---|---|---|---|---|
| TC-055 | Subir diseño y texto válidos | EP | Rosa personaliza una taza blanca | sube "logo_cumple.png" de 2 MB y 2000 × 1500 px y escribe "Feliz cumple, Ana" | responde 201 con el diseño asociado a la personalización | API |
| TC-056 | Fronteras del archivo y del texto [archivo=diseño.png de 1499 × 1000 px, texto=] | BVA | — | Rosa sube "diseño.png de 1499 × 1000 px" y escribe "" | responde 422 RESOLUCION_INSUFICIENTE | API |
| TC-057 | Fronteras del archivo y del texto [archivo=diseño.png de 1500 × 1000 px, texto=] | BVA | — | Rosa sube "diseño.png de 1500 × 1000 px" y escribe "" | responde 201 | API |
| TC-058 | Fronteras del archivo y del texto [archivo=diseño.pdf de 10 485 760 bytes, texto=] | BVA | — | Rosa sube "diseño.pdf de 10 485 760 bytes" y escribe "" | responde 201 | API |
| TC-059 | Fronteras del archivo y del texto [archivo=diseño.pdf de 10 485 761 bytes, texto=] | BVA | — | Rosa sube "diseño.pdf de 10 485 761 bytes" y escribe "" | responde 422 ARCHIVO_MUY_GRANDE | API |
| TC-060 | Fronteras del archivo y del texto [archivo=diseño.png de 1500 × 1000 px, texto=30 caracteres] | BVA | — | Rosa sube "diseño.png de 1500 × 1000 px" y escribe "30 caracteres" | responde 201 | API |
| TC-061 | Fronteras del archivo y del texto [archivo=diseño.png de 1500 × 1000 px, texto=31 caracteres] | BVA | — | Rosa sube "diseño.png de 1500 × 1000 px" y escribe "31 caracteres" | responde 422 TEXTO_INVALIDO | API |
| TC-062 | Fronteras del archivo y del texto [archivo=diseño.png de 1500 × 1000 px, texto="   Ana   " (3 tras recortar)] | BVA | — | Rosa sube "diseño.png de 1500 × 1000 px" y escribe ""   Ana   " (3 tras recortar)" | responde 201, se guarda "Ana" | API |
| TC-063 | Fronteras del archivo y del texto [archivo=diseño.png de 1500 × 1000 px, texto="Ana 🎉"] | BVA | — | Rosa sube "diseño.png de 1500 × 1000 px" y escribe ""Ana 🎉"" | responde 422 TEXTO_INVALIDO | API |
| TC-064 | Archivos maliciosos o inválidos | SEC | — | 1) Rosa sube "foto.png" que en realidad es un ejecutable 2) sube "vacio.jpg" de 0 bytes 3) sube "arte.gif" | 1) responde 422 FORMATO_NO_PERMITIDO 2) responde 422 ARCHIVO_INVALIDO 3) responde 422 FORMATO_NO_PERMITIDO | API |
| TC-065 | Reemplazo seguido del archivo | CONC | Rosa subió "version1.png" | sube "version2.png" y enseguida "version3.png" | la personalización queda con "version3.png"; los archivos anteriores no quedan asociados a ninguna línea | API |

### HU-009: Vista previa del producto personalizado

**Traza:** RF-003.03, RNF-006, RNF-009 | **Hallazgos resueltos:** 6 | **Casos:** 6

| ID | Escenario | Técnica | Precondición | Pasos | Resultado esperado | Ej. |
|---|---|---|---|---|---|---|
| TC-066 | Vista previa de una taza | EP | Rosa subió "logo_cumple.png" de 2000 × 1500 px para una taza blanca | escribe "Feliz cumple, Ana" | la vista previa muestra el diseño dentro del área de impresión y el texto centrado debajo; muestra la nota "Vista previa referencial; los colores pueden variar ligeramente" | UI |
| TC-067 | Proporción dentro del área [ancho=1600, alto=800] | EP | un área de impresión de 800 × 400 px en pantalla | Rosa sube una imagen de 1600 × 800 px | la imagen se muestra a 800 × 400 px sin deformarse | UI |
| TC-068 | Proporción dentro del área [ancho=3000, alto=1500] | EP | un área de impresión de 800 × 400 px en pantalla | Rosa sube una imagen de 3000 × 1500 px | la imagen se muestra a 800 × 400 px sin deformarse | UI |
| TC-069 | Proporción dentro del área [ancho=1500, alto=1500] | EP | un área de impresión de 800 × 400 px en pantalla | Rosa sube una imagen de 1500 × 1500 px | la imagen se muestra a 400 × 400 px sin deformarse | UI |
| TC-070 | Diseño en PDF y texto con HTML | SEC | — | 1) Rosa sube "arte.pdf" 2) escribe "<b>Hola</b>" | 1) se muestra el aviso "La vista previa no está disponible para PDF" 2) la respuesta es 422 TEXTO_INVALIDO y no se interpreta ninguna etiqueta | UI |
| TC-071 | Cambios rápidos de variante | CONC | — | Rosa cambia el color del polo a celeste, luego a rosado y luego a gris claro en menos de 2 s | la vista previa final muestra el polo gris claro con su diseño | UI |

### HU-010: Cotizar con descuento por volumen

**Traza:** RF-004.01, RN-002, RNF-003, RNF-016 | **Hallazgos resueltos:** 6 | **Casos:** 12

| ID | Escenario | Técnica | Precondición | Pasos | Resultado esperado | Ej. |
|---|---|---|---|---|---|---|
| TC-072 | Cotizar 20 polos | EP | — | un visitante cotiza 20 polos blancos M | ve precio unitario S/ 31.50, descuento 10 % y total S/ 630.00 | API |
| TC-073 | Fronteras de la cantidad y del descuento (polo de S/ 35.00) [cantidad=0] | BVA | — | se cotizan 0 polos | responde 422 CANTIDAD_FUERA_DE_RANGO con unitario — y total — | API |
| TC-074 | Fronteras de la cantidad y del descuento (polo de S/ 35.00) [cantidad=1] | BVA | — | se cotizan 1 polos | responde 200 con unitario 35.00 y total 35.00 | API |
| TC-075 | Fronteras de la cantidad y del descuento (polo de S/ 35.00) [cantidad=11] | BVA | — | se cotizan 11 polos | responde 200 con unitario 35.00 y total 385.00 | API |
| TC-076 | Fronteras de la cantidad y del descuento (polo de S/ 35.00) [cantidad=12] | BVA | — | se cotizan 12 polos | responde 200 con unitario 31.50 y total 378.00 | API |
| TC-077 | Fronteras de la cantidad y del descuento (polo de S/ 35.00) [cantidad=49] | BVA | — | se cotizan 49 polos | responde 200 con unitario 31.50 y total 1543.50 | API |
| TC-078 | Fronteras de la cantidad y del descuento (polo de S/ 35.00) [cantidad=50] | BVA | — | se cotizan 50 polos | responde 200 con unitario 29.75 y total 1487.50 | API |
| TC-079 | Fronteras de la cantidad y del descuento (polo de S/ 35.00) [cantidad=200] | BVA | — | se cotizan 200 polos | responde 200 con unitario 29.75 y total 5950.00 | API |
| TC-080 | Fronteras de la cantidad y del descuento (polo de S/ 35.00) [cantidad=201] | BVA | — | se cotizan 201 polos | responde 422 CANTIDAD_FUERA_DE_RANGO con unitario — y total — | API |
| TC-081 | Fronteras de la cantidad y del descuento (polo de S/ 35.00) [cantidad=2.5] | BVA | — | se cotizan 2.5 polos | responde 422 CANTIDAD_FUERA_DE_RANGO con unitario — y total — | API |
| TC-082 | Precio manipulado desde el navegador | SEC | — | se envía una cotización de 12 polos con "precio_unitario": 1.00 en el cuerpo | el servidor ignora ese valor y responde unitario 31.50 y total 378.00 | API |
| TC-083 | Redondeo mitad hacia arriba | BVA | un producto de prueba con precio base S/ 10.05 | se cotizan 12 unidades | el unitario es S/ 9.05 (10.05 × 0.90 = 9.045) y el total S/ 108.60 | API |

### HU-011: Carrito de compras

**Traza:** RF-004.02, RNF-003 | **Hallazgos resueltos:** 6 | **Casos:** 7

| ID | Escenario | Técnica | Precondición | Pasos | Resultado esperado | Ej. |
|---|---|---|---|---|---|---|
| TC-084 | Armar un carrito con dos productos | EP | Rosa con sesión iniciada | agrega 12 tazas blancas con "logo_cumple.png" y 3 llaveros rectangulares con "iniciales.png" | el carrito muestra 2 líneas: tazas S/ 237.60 y llaveros S/ 24.00; subtotal S/ 261.60 y descuento S/ 26.40 | API |
| TC-085 | Fronteras de líneas y cantidades [lineas=9, accion=agrega una línea nueva] | BVA | el carrito de Rosa con 9 líneas | agrega una línea nueva | responde 201 | API |
| TC-086 | Fronteras de líneas y cantidades [lineas=10, accion=agrega una línea nueva] | BVA | el carrito de Rosa con 10 líneas | agrega una línea nueva | responde 422 CARRITO_LLENO | API |
| TC-087 | Fronteras de líneas y cantidades [lineas=1, accion=cambia la cantidad de la línea a 0] | BVA | el carrito de Rosa con 1 líneas | cambia la cantidad de la línea a 0 | responde 422 CANTIDAD_FUERA_DE_RANGO | API |
| TC-088 | Fronteras de líneas y cantidades [lineas=1, accion=cambia la cantidad de 11 a 12] | BVA | el carrito de Rosa con 1 líneas | cambia la cantidad de 11 a 12 | responde 200 y aplica 10 % de descuento | API |
| TC-089 | Línea que deja de estar disponible | EG | Rosa tiene 2 láminas A4 en el carrito | la administradora desactiva la lámina A4 | la línea se ve "No disponible" y no suma al total; Rosa puede quitarla | API |
| TC-090 | Dos pestañas editan el carrito | CONC | Rosa abre su carrito en dos pestañas | en una cambia las tazas a 15 y en la otra a 20 | el carrito queda con 20 tazas, la última edición; al recargar ambas pestañas muestran 20 | API |

### HU-012: Confirmar pedido

**Traza:** RF-005.01, RF-005.04, RF-005.06, RN-010, RN-011, RN-013 | **Hallazgos resueltos:** 7 | **Casos:** 11

| ID | Escenario | Técnica | Precondición | Pasos | Resultado esperado | Ej. |
|---|---|---|---|---|---|---|
| TC-091 | Confirmar con delivery | EP | Rosa con 12 tazas blancas en el carrito y stock suficiente | confirma con receptor "Rosa Díaz", celular "987654321", delivery a "Miraflores", dirección "Av. Larco 123, dpto. 402" | responde 201 con el código "BLZ-2026-000001" y estado "Pendiente de pago"; el total es S/ 252.60 (237.60 + 15.00 de Zona 2); el carrito queda vacío | API |
| TC-092 | Fronteras de los datos de entrega [campo=dirección, valor="Av 1" (4 caracteres)] | BVA | — | Rosa confirma con dirección igual a "Av 1" (4 caracteres) | responde 422 DIRECCION_INVALIDA | API |
| TC-093 | Fronteras de los datos de entrega [campo=dirección, valor="Av 12" (5 caracteres)] | BVA | — | Rosa confirma con dirección igual a "Av 12" (5 caracteres) | responde 201 | API |
| TC-094 | Fronteras de los datos de entrega [campo=dirección, valor=200 caracteres] | BVA | — | Rosa confirma con dirección igual a 200 caracteres | responde 201 | API |
| TC-095 | Fronteras de los datos de entrega [campo=dirección, valor=201 caracteres] | BVA | — | Rosa confirma con dirección igual a 201 caracteres | responde 422 DIRECCION_INVALIDA | API |
| TC-096 | Fronteras de los datos de entrega [campo=nombre receptor, valor="A"] | BVA | — | Rosa confirma con nombre receptor igual a "A" | responde 422 NOMBRE_INVALIDO | API |
| TC-097 | Fronteras de los datos de entrega [campo=celular, valor="98765432"] | BVA | — | Rosa confirma con celular igual a "98765432" | responde 422 CELULAR_INVALIDO | API |
| TC-098 | Fronteras de los datos de entrega [campo=distrito, valor="Ancón"] | BVA | — | Rosa confirma con distrito igual a "Ancón" | responde 422 DISTRITO_SIN_COBERTURA | API |
| TC-099 | Falta stock en una línea | EG | Rosa con 12 tazas blancas y 5 polos celestes S, y el polo celeste S con stock 4 | confirma | responde 409 STOCK_INSUFICIENTE indicando la línea "Polo celeste S"; no se crea el pedido ni cambia ningún stock | API |
| TC-100 | Doble clic y corte de red | CONC | Rosa confirma con la clave de idempotencia "a1b2c3" | la petición se repite dos veces con la misma clave | las tres respuestas devuelven el mismo pedido "BLZ-2026-000001"; existe un solo pedido y el stock se descontó una sola vez | API |
| TC-101 | Reinicio anual del correlativo | BVA | el último pedido de 2026 es "BLZ-2026-000245" | 1) Rosa confirma a las 23:59:59 del 31/12/2026 hora de Lima 2) Carlos confirma a las 00:00:00 del 01/01/2027 hora de Lima | 1) recibe "BLZ-2026-000246" 2) recibe "BLZ-2027-000001" | API |

### HU-013: Costo de delivery y fecha estimada

**Traza:** RF-005.02, RF-005.03, RN-006, RN-007, RN-010, RNF-017 | **Hallazgos resueltos:** 7 | **Casos:** 7

| ID | Escenario | Técnica | Precondición | Pasos | Resultado esperado | Ej. |
|---|---|---|---|---|---|---|
| TC-102 | Delivery con costo y fecha estimada | EP | Rosa con 11 tazas blancas (subtotal S/ 242.00) | elige delivery a "San Borja" el sábado 19/12/2026 | el costo de delivery es S/ 15.00 y el total S/ 257.00; la fecha estimada es el miércoles 23/12/2026 | API |
| TC-103 | Fronteras del delivery gratis y del plazo [subtotal=249.99, unidades=10] | BVA | un carrito con subtotal 249.99 y 10 unidades, confirmado el sábado 19/12/2026 | elige delivery a "Lince" (Zona 1) | el delivery cuesta 10.00 y la fecha estimada es 23/12/2026 | API |
| TC-104 | Fronteras del delivery gratis y del plazo [subtotal=250.00, unidades=10] | BVA | un carrito con subtotal 250.00 y 10 unidades, confirmado el sábado 19/12/2026 | elige delivery a "Lince" (Zona 1) | el delivery cuesta 0.00 y la fecha estimada es 23/12/2026 | API |
| TC-105 | Fronteras del delivery gratis y del plazo [subtotal=1543.50, unidades=49] | BVA | un carrito con subtotal 1543.50 y 49 unidades, confirmado el sábado 19/12/2026 | elige delivery a "Lince" (Zona 1) | el delivery cuesta 0.00 y la fecha estimada es 23/12/2026 | API |
| TC-106 | Fronteras del delivery gratis y del plazo [subtotal=1487.50, unidades=50] | BVA | un carrito con subtotal 1487.50 y 50 unidades, confirmado el sábado 19/12/2026 | elige delivery a "Lince" (Zona 1) | el delivery cuesta 0.00 y la fecha estimada es 25/12/2026 (feriado, ver D-23) | API |
| TC-107 | Distrito sin cobertura y recojo en tienda | EG | — | 1) Rosa elige delivery a "Pachacámac" 2) elige recojo en tienda | 1) responde 422 DISTRITO_SIN_COBERTURA 2) el costo de envío es S/ 0.00 | API |
| TC-108 | Cambios de distrito y de costo antes de confirmar | CONC | Rosa eligió "Lince" y luego "Santiago de Surco" con subtotal S/ 100.00; la administradora cambió la Zona 3 a S/ 22.00 antes de la confirmación | Rosa confirma | el pedido guarda delivery S/ 22.00, el del distrito y costo vigentes al confirmar; un cambio posterior de la Zona 3 no altera ese pedido | API |

### HU-014: Cancelar pedido

**Traza:** RF-005.05, RN-008, RN-009 | **Hallazgos resueltos:** 6 | **Casos:** 9

| ID | Escenario | Técnica | Precondición | Pasos | Resultado esperado | Ej. |
|---|---|---|---|---|---|---|
| TC-109 | Cancelar un pedido sin pagar | EP | el pedido "BLZ-2026-000001" de Rosa en "Pendiente de pago" con 12 tazas blancas | Rosa lo cancela con el motivo "Ya no lo necesito" | responde 200 y el pedido queda "Cancelado" con reembolso "No aplica"; el stock de "Taza blanca 11 oz" aumenta en 12 | API |
| TC-110 | Estados en los que se puede cancelar [estado=Pendiente de pago] | TE | el pedido de Rosa en "Pendiente de pago" | Rosa intenta cancelarlo | responde 200 y el reembolso queda "No aplica" | API |
| TC-111 | Estados en los que se puede cancelar [estado=Pago por validar] | TE | el pedido de Rosa en "Pago por validar" | Rosa intenta cancelarlo | responde 200 y el reembolso queda "Pendiente" | API |
| TC-112 | Estados en los que se puede cancelar [estado=Diseño en revisión] | TE | el pedido de Rosa en "Diseño en revisión" | Rosa intenta cancelarlo | responde 200 y el reembolso queda "Pendiente" | API |
| TC-113 | Estados en los que se puede cancelar [estado=Diseño observado] | TE | el pedido de Rosa en "Diseño observado" | Rosa intenta cancelarlo | responde 200 y el reembolso queda "Pendiente" | API |
| TC-114 | Estados en los que se puede cancelar [estado=En producción] | TE | el pedido de Rosa en "En producción" | Rosa intenta cancelarlo | responde 409 ESTADO_NO_PERMITE_CANCELAR y el reembolso queda "—" | API |
| TC-115 | Estados en los que se puede cancelar [estado=Entregado] | TE | el pedido de Rosa en "Entregado" | Rosa intenta cancelarlo | responde 409 ESTADO_NO_PERMITE_CANCELAR y el reembolso queda "—" | API |
| TC-116 | Pedido ajeno y motivo faltante | SEC | — | 1) Carlos intenta cancelar el pedido "BLZ-2026-000001" de Rosa 2) Rosa cancela con el motivo "Otro" y el texto "No sé" | 1) responde 404 NO_ENCONTRADO 2) responde 422 MOTIVO_INVALIDO | API |
| TC-117 | Cancelación simultánea a la aprobación del diseño | CONC | el pedido de Rosa en "Diseño en revisión" con version 4 | Rosa cancela y la administradora aprueba el diseño, ambas con version 4 | solo una acción prospera; la otra recibe 409 ESTADO_CAMBIO con el estado actual del pedido | API |

### HU-015: Registrar pago

**Traza:** RF-006.01, RF-006.02, RN-005, RN-012, RNF-005 | **Hallazgos resueltos:** 7 | **Casos:** 10

| ID | Escenario | Técnica | Precondición | Pasos | Resultado esperado | Ej. |
|---|---|---|---|---|---|---|
| TC-118 | Pagar el adelanto con Yape | EP | el pedido "BLZ-2026-000001" de Rosa con 12 tazas, total S/ 252.60, en "Pendiente de pago" | elige adelanto, medio "Yape", operación "YP84512309" y sube "yape.jpg" de 300 KB | responde 201 con un pago de S/ 126.30 tipo "adelanto" en estado "Por validar"; el pedido pasa a "Pago por validar" | API |
| TC-119 | Fronteras del pago [unidades=11, tipo=adelanto, operacion=YP845123, bytes=300000] | BVA | un pedido de Rosa en "Pendiente de pago" con 11 unidades | registra un pago adelanto con operación "YP845123" y comprobante de 300000 bytes | responde 422 ADELANTO_NO_PERMITIDO | API |
| TC-120 | Fronteras del pago [unidades=12, tipo=adelanto, operacion=YP845123, bytes=300000] | BVA | un pedido de Rosa en "Pendiente de pago" con 12 unidades | registra un pago adelanto con operación "YP845123" y comprobante de 300000 bytes | responde 201 | API |
| TC-121 | Fronteras del pago [unidades=12, tipo=total, operacion=YP845123, bytes=300000] | BVA | un pedido de Rosa en "Pendiente de pago" con 12 unidades | registra un pago total con operación "YP845123" y comprobante de 300000 bytes | responde 201 | API |
| TC-122 | Fronteras del pago [unidades=12, tipo=total, operacion=YP845, bytes=300000] | BVA | un pedido de Rosa en "Pendiente de pago" con 12 unidades | registra un pago total con operación "YP845" y comprobante de 300000 bytes | responde 422 OPERACION_INVALIDA | API |
| TC-123 | Fronteras del pago [unidades=12, tipo=total, operacion=YP8451230000000000000, bytes=300000] | BVA | un pedido de Rosa en "Pendiente de pago" con 12 unidades | registra un pago total con operación "YP8451230000000000000" y comprobante de 300000 bytes | responde 422 OPERACION_INVALIDA | API |
| TC-124 | Fronteras del pago [unidades=12, tipo=total, operacion=YP845123, bytes=5242880] | BVA | un pedido de Rosa en "Pendiente de pago" con 12 unidades | registra un pago total con operación "YP845123" y comprobante de 5242880 bytes | responde 201 | API |
| TC-125 | Fronteras del pago [unidades=12, tipo=total, operacion=YP845123, bytes=5242881] | BVA | un pedido de Rosa en "Pendiente de pago" con 12 unidades | registra un pago total con operación "YP845123" y comprobante de 5242881 bytes | responde 422 ARCHIVO_MUY_GRANDE | API |
| TC-126 | Comprobante reutilizado y pedido no pagable | SEC | existe un pago Yape no rechazado con operación "YP84512309" | 1) Carlos registra un pago Yape con la operación "YP84512309" 2) Rosa intenta pagar un pedido "Cancelado" | 1) responde 409 OPERACION_DUPLICADA 2) responde 409 ESTADO_NO_PERMITE_PAGO | API |
| TC-127 | Doble clic en "Registrar pago" | CONC | — | Rosa envía dos veces el mismo pago con la clave "p-77" | ambas respuestas devuelven el mismo pago; el pedido tiene un solo pago "Por validar" | API |

### HU-016: Validar o rechazar pago

**Traza:** RF-006.03, RF-001.05, RNF-014 | **Hallazgos resueltos:** 6 | **Casos:** 7

| ID | Escenario | Técnica | Precondición | Pasos | Resultado esperado | Ej. |
|---|---|---|---|---|---|---|
| TC-128 | Validar un adelanto | EP | el pago de S/ 126.30 del pedido "BLZ-2026-000001" en "Por validar" | la administradora lo valida | el pago queda "Validado" y el pedido pasa a "Diseño en revisión"; Rosa recibe un correo con el nuevo estado | API |
| TC-129 | Fronteras del motivo de rechazo [largo=9] | BVA | — | la administradora rechaza el pago con un motivo de 9 caracteres | responde 422 MOTIVO_INVALIDO | API |
| TC-130 | Fronteras del motivo de rechazo [largo=10] | BVA | — | la administradora rechaza el pago con un motivo de 10 caracteres | responde 200 | API |
| TC-131 | Fronteras del motivo de rechazo [largo=300] | BVA | — | la administradora rechaza el pago con un motivo de 300 caracteres | responde 200 | API |
| TC-132 | Fronteras del motivo de rechazo [largo=301] | BVA | — | la administradora rechaza el pago con un motivo de 301 caracteres | responde 422 MOTIVO_INVALIDO | API |
| TC-133 | Rechazo y cliente que intenta validar | SEC | — | 1) la administradora rechaza el pago con "Monto no coincide con el comprobante" 2) Rosa envía la petición de validar su propio pago | 1) el pago queda "Rechazado" y el pedido vuelve a "Pendiente de pago" 2) responde 403 SIN_PERMISO | API |
| TC-134 | Doble clic en "Validar" | CONC | — | la administradora envía dos veces la validación del mismo pago con version 2 | la primera responde 200 y la segunda 409 ESTADO_CAMBIO; se registra un solo evento y se envía un solo correo | API |

### HU-017: Pagar el saldo

**Traza:** RF-006.04, RN-005 | **Hallazgos resueltos:** 6 | **Casos:** 7

| ID | Escenario | Técnica | Precondición | Pasos | Resultado esperado | Ej. |
|---|---|---|---|---|---|---|
| TC-135 | Pagar y validar el saldo | EP | el pedido de 51 platos con total S/ 1 083.75 y adelanto validado de S/ 541.88, en "En producción" | 1) Rosa registra el saldo con "Plin", operación "PL99001122" y "plin.png" 2) la administradora valida el saldo | 1) responde 201 con un pago tipo "saldo" de S/ 541.87 en "Por validar"; el pedido sigue en "En producción" 2) el pedido muestra "Saldo pagado" | API |
| TC-136 | Estados en los que se acepta el saldo [estado=Pago por validar] | TE | un pedido con adelanto validado en "Pago por validar" | Rosa registra el saldo | responde 409 ESTADO_NO_PERMITE_PAGO | API |
| TC-137 | Estados en los que se acepta el saldo [estado=Diseño en revisión] | TE | un pedido con adelanto validado en "Diseño en revisión" | Rosa registra el saldo | responde 201 | API |
| TC-138 | Estados en los que se acepta el saldo [estado=Listo para entrega] | TE | un pedido con adelanto validado en "Listo para entrega" | Rosa registra el saldo | responde 201 | API |
| TC-139 | Estados en los que se acepta el saldo [estado=Entregado] | TE | un pedido con adelanto validado en "Entregado" | Rosa registra el saldo | responde 409 ESTADO_NO_PERMITE_PAGO | API |
| TC-140 | Entrega sin saldo y pedido pagado al 100 % | EG | un pedido con adelanto validado y saldo "Por validar", en "Listo para entrega"; un pedido pagado al 100 % | 1) la administradora lo avanza a "Entregado" 2) Rosa intenta registrar un saldo | 1) responde 409 SALDO_PENDIENTE 2) responde 409 SIN_SALDO_PENDIENTE | API |
| TC-141 | Entrega y validación del saldo al mismo tiempo | CONC | un pedido en "Listo para entrega" con saldo "Por validar" | la administradora valida el saldo y, en otra pestaña, avanza a "Entregado" con la version anterior | la validación responde 200; el avance responde 409 ESTADO_CAMBIO; tras recargar puede avanzar a "Entregado" | API |

### HU-018: Revisar diseño

**Traza:** RF-007.01, RN-006, RN-014 | **Hallazgos resueltos:** 7 | **Casos:** 9

| ID | Escenario | Técnica | Precondición | Pasos | Resultado esperado | Ej. |
|---|---|---|---|---|---|---|
| TC-142 | Aprobar el diseño | EP | el pedido "BLZ-2026-000001" en "Diseño en revisión" | la administradora lo aprueba el lunes 21/12/2026 | el pedido pasa a "En producción"; la fecha estimada se recalcula al jueves 24/12/2026 | API |
| TC-143 | Fronteras del comentario y de las observaciones [previas=0, largo=9] | BVA | el pedido en "Diseño en revisión" con 0 observaciones anteriores | la administradora lo observa con un comentario de 9 caracteres | responde 422 COMENTARIO_INVALIDO | API |
| TC-144 | Fronteras del comentario y de las observaciones [previas=0, largo=10] | BVA | el pedido en "Diseño en revisión" con 0 observaciones anteriores | la administradora lo observa con un comentario de 10 caracteres | responde 200 | API |
| TC-145 | Fronteras del comentario y de las observaciones [previas=0, largo=500] | BVA | el pedido en "Diseño en revisión" con 0 observaciones anteriores | la administradora lo observa con un comentario de 500 caracteres | responde 200 | API |
| TC-146 | Fronteras del comentario y de las observaciones [previas=0, largo=501] | BVA | el pedido en "Diseño en revisión" con 0 observaciones anteriores | la administradora lo observa con un comentario de 501 caracteres | responde 422 COMENTARIO_INVALIDO | API |
| TC-147 | Fronteras del comentario y de las observaciones [previas=2, largo=50] | BVA | el pedido en "Diseño en revisión" con 2 observaciones anteriores | la administradora lo observa con un comentario de 50 caracteres | responde 200 (3.ª observación) | API |
| TC-148 | Fronteras del comentario y de las observaciones [previas=3, largo=50] | BVA | el pedido en "Diseño en revisión" con 3 observaciones anteriores | la administradora lo observa con un comentario de 50 caracteres | responde 409 LIMITE_OBSERVACIONES | API |
| TC-149 | Rechazar el diseño de un pedido pagado | EG | el pedido de Rosa con adelanto validado, en "Diseño en revisión" | 1) la administradora lo rechaza con "La imagen tiene marca de agua de un banco de fotos" 2) intenta aprobar un pedido en "Pendiente de pago" | 1) el pedido queda "Cancelado" con reembolso "Pendiente"; el stock reservado se devuelve 2) responde 409 ESTADO_NO_PERMITE_REVISION | API |
| TC-150 | Doble clic en "Aprobar" | CONC | — | la administradora envía dos veces la aprobación con version 5 | la primera responde 200 y la segunda 409 ESTADO_CAMBIO; el historial tiene un solo evento "En producción" | API |

### HU-019: Corregir diseño observado

**Traza:** RF-007.02, RN-003, RN-004 | **Hallazgos resueltos:** 6 | **Casos:** 7

| ID | Escenario | Técnica | Precondición | Pasos | Resultado esperado | Ej. |
|---|---|---|---|---|---|---|
| TC-151 | Corregir y reenviar | EP | el pedido de Rosa en "Diseño observado" con el comentario "El logo está pixelado; sube una imagen de mayor resolución" | Rosa sube "logo_hd.png" de 3000 × 2000 px y reenvía | responde 200 y el pedido vuelve a "Diseño en revisión"; el diseño queda en la versión 2 y la versión 1 se conserva en el historial | API |
| TC-152 | Qué se puede cambiar al corregir [cambio=sin cambiar archivo ni texto] | TD | el pedido de Rosa en "Diseño observado" | reenvía sin cambiar archivo ni texto | responde 422 SIN_CAMBIOS | API |
| TC-153 | Qué se puede cambiar al corregir [cambio=solo un texto nuevo de 30 caracteres] | TD | el pedido de Rosa en "Diseño observado" | reenvía solo un texto nuevo de 30 caracteres | responde 200 | API |
| TC-154 | Qué se puede cambiar al corregir [cambio=un archivo de 1499 px en su lado mayor] | TD | el pedido de Rosa en "Diseño observado" | reenvía un archivo de 1499 px en su lado mayor | responde 422 RESOLUCION_INSUFICIENTE | API |
| TC-155 | Qué se puede cambiar al corregir [cambio=la cantidad de 12 a 20] | TD | el pedido de Rosa en "Diseño observado" | reenvía la cantidad de 12 a 20 | responde 422 CAMPO_NO_EDITABLE | API |
| TC-156 | Pedido que ya no está observado | EG | la administradora canceló el pedido observado | Rosa intenta reenviar su corrección | responde 409 ESTADO_CAMBIO | API |
| TC-157 | Doble reenvío | CONC | — | Rosa envía dos veces la misma corrección con version 6 | la primera responde 200 y la segunda 409 ESTADO_CAMBIO; existe una sola versión nueva del diseño | API |

### HU-020: Avance de producción y entrega

**Traza:** RF-007.03, RN-006, RNF-014 | **Hallazgos resueltos:** 6 | **Casos:** 7

| ID | Escenario | Técnica | Precondición | Pasos | Resultado esperado | Ej. |
|---|---|---|---|---|---|---|
| TC-158 | Llevar un pedido hasta Entregado | EP | el pedido "BLZ-2026-000001" en "En producción", pagado al 100 % | la administradora lo avanza a "Listo para entrega" y luego a "Entregado" | cada paso responde 200; el historial muestra ambos eventos con fecha, hora y usuaria; se guarda la fecha y hora real de entrega | API |
| TC-159 | Avances permitidos [desde=En producción, hacia=Listo para entrega] | TE | un pedido en "En producción" | la administradora intenta pasarlo a "Listo para entrega" | responde 200 | API |
| TC-160 | Avances permitidos [desde=En producción, hacia=Entregado] | TE | un pedido en "En producción" | la administradora intenta pasarlo a "Entregado" | responde 409 ESTADO_NO_PERMITE_AVANCE | API |
| TC-161 | Avances permitidos [desde=Listo para entrega, hacia=En producción] | TE | un pedido en "Listo para entrega" | la administradora intenta pasarlo a "En producción" | responde 409 ESTADO_NO_PERMITE_AVANCE | API |
| TC-162 | Avances permitidos [desde=Entregado, hacia=Listo para entrega] | TE | un pedido en "Entregado" | la administradora intenta pasarlo a "Listo para entrega" | responde 409 ESTADO_NO_PERMITE_AVANCE | API |
| TC-163 | Cliente que intenta avanzar su pedido | SEC | — | Rosa envía la petición de avanzar su pedido a "Entregado" | responde 403 SIN_PERMISO | API |
| TC-164 | Doble clic en "Avanzar" | CONC | el pedido en "En producción" con version 7 | la administradora pulsa "Avanzar" dos veces seguidas | el pedido queda en "Listo para entrega"; la segunda petición responde 409 ESTADO_CAMBIO, sin saltar a "Entregado" | API |

### HU-021: Consultar estado e historial del pedido

**Traza:** RF-008.01, RN-009, RNF-006, RNF-014, RNF-017 | **Hallazgos resueltos:** 6 | **Casos:** 6

| ID | Escenario | Técnica | Precondición | Pasos | Resultado esperado | Ej. |
|---|---|---|---|---|---|---|
| TC-165 | Ver la línea de tiempo | EP | el pedido "BLZ-2026-000001" de Rosa confirmado, pagado, observado, corregido y aprobado | Rosa abre su detalle | ve los eventos en orden con fecha y hora de Lima, cada uno con su comentario; ve el pago de S/ 126.30 "Validado" y el estado actual "En producción" | API |
| TC-166 | Paginación de "Mis pedidos" [total=0, pagina=1] | BVA | Rosa tiene 0 pedidos | abre la página 1 | ve 0, con "Aún no tienes pedidos" pedidos | API |
| TC-167 | Paginación de "Mis pedidos" [total=10, pagina=1] | BVA | Rosa tiene 10 pedidos | abre la página 1 | ve 10 pedidos | API |
| TC-168 | Paginación de "Mis pedidos" [total=11, pagina=2] | BVA | Rosa tiene 11 pedidos | abre la página 2 | ve 1 pedidos | API |
| TC-169 | Pedido ajeno y comentario con HTML | SEC | un comentario de observación "<script>alert(1)</script> revisa el logo" | 1) Carlos abre "BLZ-2026-000001" 2) Rosa abre el detalle | 1) responde 404 NO_ENCONTRADO 2) el comentario se muestra como texto y no se ejecuta ningún script | UI |
| TC-170 | Estado que cambia mientras se mira | CONC | Rosa abrió el detalle con el estado "Diseño en revisión" | la administradora aprueba el diseño y Rosa recarga la página | Rosa ve "En producción" | API |

### HU-022: Avisos por correo

**Traza:** RF-008.02, RF-008.03 | **Hallazgos resueltos:** 6 | **Casos:** 6

| ID | Escenario | Técnica | Precondición | Pasos | Resultado esperado | Ej. |
|---|---|---|---|---|---|---|
| TC-171 | Correo al validar un pago | EP | — | la administradora valida el pago del pedido "BLZ-2026-000001" | Rosa recibe un correo con asunto "Tu pedido BLZ-2026-000001 ahora está: Diseño en revisión"; el cuerpo tiene el código, el estado, la fecha estimada y un enlace, sin el comprobante | API |
| TC-172 | Reintentos del proveedor de correo [fallos=0] | EG | el proveedor de correo falla 0 veces seguidas | se envía el aviso de un cambio de estado | el correo se envía al primer intento | API |
| TC-173 | Reintentos del proveedor de correo [fallos=3] | EG | el proveedor de correo falla 3 veces seguidas | se envía el aviso de un cambio de estado | el correo se envía en el 4.º intento | API |
| TC-174 | Reintentos del proveedor de correo [fallos=4] | EG | el proveedor de correo falla 4 veces seguidas | se envía el aviso de un cambio de estado | el envío queda registrado como fallido tras 3 reintentos | API |
| TC-175 | Fallo de correo sin revertir la operación | EG | el proveedor de correo está caído | la administradora aprueba un diseño | responde 200 y el pedido queda "En producción" | API |
| TC-176 | Evento procesado dos veces | CONC | — | el aviso "pago validado" del pedido "BLZ-2026-000001" se procesa dos veces | Rosa recibe un solo correo | API |

### HU-023: Panel de pedidos

**Traza:** RF-009.01, RF-009.02, RNF-008 | **Hallazgos resueltos:** 6 | **Casos:** 7

| ID | Escenario | Técnica | Precondición | Pasos | Resultado esperado | Ej. |
|---|---|---|---|---|---|---|
| TC-177 | Filtrar los pedidos por validar | EP | 3 pedidos en "Pago por validar" y 5 en otros estados | la administradora filtra por "Pago por validar" | ve 3 pedidos, el más reciente primero; el resumen muestra 8 pedidos en total, repartidos por estado | API |
| TC-178 | Fronteras del rango de fechas [fecha=30/11/2026 23:59:59] | BVA | un pedido confirmado el 30/11/2026 23:59:59 hora de Lima | la administradora filtra del 01/12/2026 al 15/12/2026 | el pedido no aparece | API |
| TC-179 | Fronteras del rango de fechas [fecha=01/12/2026 00:00:00] | BVA | un pedido confirmado el 01/12/2026 00:00:00 hora de Lima | la administradora filtra del 01/12/2026 al 15/12/2026 | el pedido aparece | API |
| TC-180 | Fronteras del rango de fechas [fecha=15/12/2026 23:59:59] | BVA | un pedido confirmado el 15/12/2026 23:59:59 hora de Lima | la administradora filtra del 01/12/2026 al 15/12/2026 | el pedido aparece | API |
| TC-181 | Fronteras del rango de fechas [fecha=16/12/2026 00:00:00] | BVA | un pedido confirmado el 16/12/2026 00:00:00 hora de Lima | la administradora filtra del 01/12/2026 al 15/12/2026 | el pedido no aparece | API |
| TC-182 | Rango inválido y filtro sin resultados | EG | — | 1) filtra del 15/12/2026 al 01/12/2026 2) filtra por el cliente "zzzz" | 1) responde 422 RANGO_INVALIDO 2) ve "No hay pedidos con estos filtros" | API |
| TC-183 | Filtro parcial por cliente y paginación | BVA | 25 pedidos de "Rosa Díaz" | filtra por "ROSA" | la página 1 muestra 20 pedidos y la página 2 muestra 5 | API |

### HU-024: Zonas de delivery

**Traza:** RF-009.04, RN-007, RN-010 | **Hallazgos resueltos:** 6 | **Casos:** 7

| ID | Escenario | Técnica | Precondición | Pasos | Resultado esperado | Ej. |
|---|---|---|---|---|---|---|
| TC-184 | Crear una zona | EP | — | la administradora crea "Zona 4" con costo 25.00 y el distrito "Carabayllo" | responde 201; un cliente puede elegir delivery a "Carabayllo" por S/ 25.00 | API |
| TC-185 | Fronteras del costo [costo=-0.01] | BVA | — | la administradora guarda una zona con costo -0.01 | responde 422 COSTO_INVALIDO | API |
| TC-186 | Fronteras del costo [costo=0.00] | BVA | — | la administradora guarda una zona con costo 0.00 | responde 200 | API |
| TC-187 | Fronteras del costo [costo=100.00] | BVA | — | la administradora guarda una zona con costo 100.00 | responde 200 | API |
| TC-188 | Fronteras del costo [costo=100.01] | BVA | — | la administradora guarda una zona con costo 100.01 | responde 422 COSTO_INVALIDO | API |
| TC-189 | Distrito repetido, inexistente y zona desactivada | EG | — | 1) agrega "Miraflores" a "Zona 1" 2) agrega el distrito "Gotham" 3) desactiva "Zona 3" | 1) responde 409 DISTRITO_EN_OTRA_ZONA 2) responde 422 DISTRITO_INVALIDO 3) un cliente que elige "La Molina" recibe 422 DISTRITO_SIN_COBERTURA; los pedidos confirmados con Zona 3 conservan su costo | API |
| TC-190 | Cambio de costo mientras un cliente confirma | CONC | Rosa está por confirmar con delivery a "Lince" (Zona 1, S/ 10.00) y subtotal S/ 80.00 | la administradora cambia la Zona 1 a S/ 12.00 y luego Rosa confirma | el pedido guarda S/ 12.00; si Rosa confirmó antes del cambio, su pedido conserva S/ 10.00 | API |

## 5. Casos transversales

| ID | Escenario | Técnica | Precondición | Pasos | Resultado esperado | Ej. |
|---|---|---|---|---|---|---|
| TC-191 | Flujo completo con pago total y recojo | E2E | Visitante sin cuenta; catálogo de la tabla 5.1 con stock | 1) Se registra como "Lucía Ramos" (lucia.ramos@correo.test) 2) personaliza 3 llaveros rectangulares con "iniciales.png" 3) confirma con recojo 4) registra pago total por Yape 5) la administradora valida, aprueba el diseño y avanza a Listo para entrega y Entregado | Pedido "Entregado" con total S/ 24.00; 6 eventos en el historial; un correo a Lucía por cada cambio de estado (6) en el buzón de pruebas | API |
| TC-192 | Flujo con adelanto, observación, corrección, saldo y delivery | E2E | Rosa con sesión; stock suficiente | 1) Pide 12 tazas blancas con delivery a Miraflores 2) paga adelanto S/ 126.30 3) la administradora valida y observa el diseño 4) Rosa corrige 5) la administradora aprueba y avanza a Listo para entrega 6) Rosa paga el saldo S/ 126.30 7) la administradora lo valida y entrega | Pedido "Entregado"; dos pagos validados que suman S/ 252.60; diseño en versión 2; historial completo | API |
| TC-193 | Flujo con pago rechazado y cancelación automática | E2E | Rosa con sesión; reloj controlable | 1) Confirma 5 polos blancos M 2) paga 3) la administradora rechaza con "Comprobante ilegible" 4) pasan 48 h sin nuevo pago | Pedido "Cancelado" por el sistema; reembolso "No aplica"; stock de polo blanco M devuelto | API |
| TC-194 | XSS almacenado en el nombre del cliente | SEC | Visitante sin cuenta | Se registra con nombres "<img src=x onerror=alert(1)>" | 422 NOMBRE_INVALIDO; nada se ejecuta en el panel de la administradora | API |
| TC-195 | Inyección SQL en el filtro de cliente del panel | SEC | Administradora con sesión; 8 pedidos | Filtra por cliente "' OR '1'='1" | 200 con 0 resultados y "No hay pedidos con estos filtros"; no se devuelven todos los pedidos ni hay error 500 | API |
| TC-196 | Petición sin protección CSRF | SEC | Rosa con sesión iniciada | Se envía la confirmación de pedido desde otro origen, sin el token anti-CSRF | 403 CSRF_INVALIDO; no se crea el pedido | API |
| TC-197 | Contraseñas guardadas con hash (RNF-002) | SEC | Cuenta de Rosa creada con "Blz2026clave" | Se consulta el registro de Rosa en la base de datos | El campo de contraseña no contiene "Blz2026clave"; contiene un hash con sal | API |
| TC-198 | Historial inalterable (RNF-014) | SEC | Pedido con 3 eventos | La administradora intenta editar y borrar un evento por API | 405 en ambos casos; el historial no cambia | API |
| TC-199 | Interfaz en pantallas de 360 px (RNF-009) | EP | Navegador con ventana de 360 × 740 px | Se recorren catálogo, detalle, carrito, confirmación, Mis pedidos y panel | Ninguna pantalla tiene desplazamiento horizontal; todos los botones principales son visibles | UI |
| TC-200 | Rendimiento con 50 usuarios concurrentes (RNF-008) | Carga | Catálogo y 200 pedidos sembrados | 50 usuarios simulados recorren catálogo, cotizan y consultan sus pedidos durante 2 min | p95 ≤ 3 s en cada operación; 0 errores 5xx | API |
| TC-201 | HTTPS en todo el tráfico (RNF-001) | Inspección | Entorno publicado | Se accede por http:// | Redirección a https:// | NS |
| TC-202 | Compatibilidad con Safari, Edge y Firefox (RNF-010) | Inspección | Dos últimas versiones de cada navegador | Se repite el flujo E2E de pago total | Mismo resultado en todos los navegadores | NS |
| TC-203 | Respaldo diario con retención de 7 días (RNF-013) | Procedimiento | Entorno de producción | Se restaura el respaldo del día anterior | Datos y archivos recuperados | NS |

---

## 6. Matriz de trazabilidad

| HU | Título | Requerimientos | Hallazgos | Casos | IDs |
|---|---|---|---|---|---|
| HU-001 | Registro de cliente | RF-001.01, RF-001.05, RNF-002, RNF-006, RNF-015 | 7 | 12 | TC-001 a TC-012 |
| HU-002 | Inicio y cierre de sesión | RF-001.02, RF-001.04, RNF-006, RNF-007 | 7 | 9 | TC-013 a TC-021 |
| HU-003 | Recuperación de contraseña | RF-001.03 | 6 | 5 | TC-022 a TC-026 |
| HU-004 | Acceso según rol | RF-001.05, RNF-003, RNF-004, RNF-005, RN-009 | 6 | 9 | TC-027 a TC-035 |
| HU-005 | Ver catálogo y detalle de producto | RF-002.01, RF-002.02, RN-011, RNF-008 | 6 | 5 | TC-036 a TC-040 |
| HU-006 | Gestionar productos, variantes y precios | RF-002.03, RF-002.04, RN-001, RN-010, RNF-006 | 7 | 8 | TC-041 a TC-048 |
| HU-007 | Gestionar insumos y stock | RF-009.03, RN-011, RNF-014 | 6 | 6 | TC-049 a TC-054 |
| HU-008 | Subir diseño y texto personalizado | RF-003.01, RF-003.02, RN-003, RN-004, RNF-005, RNF-006 | 7 | 11 | TC-055 a TC-065 |
| HU-009 | Vista previa del producto personalizado | RF-003.03, RNF-006, RNF-009 | 6 | 6 | TC-066 a TC-071 |
| HU-010 | Cotizar con descuento por volumen | RF-004.01, RN-002, RNF-003, RNF-016 | 6 | 12 | TC-072 a TC-083 |
| HU-011 | Carrito de compras | RF-004.02, RNF-003 | 6 | 7 | TC-084 a TC-090 |
| HU-012 | Confirmar pedido | RF-005.01, RF-005.04, RF-005.06, RN-010, RN-011, RN-013 | 7 | 11 | TC-091 a TC-101 |
| HU-013 | Costo de delivery y fecha estimada | RF-005.02, RF-005.03, RN-006, RN-007, RN-010, RNF-017 | 7 | 7 | TC-102 a TC-108 |
| HU-014 | Cancelar pedido | RF-005.05, RN-008, RN-009 | 6 | 9 | TC-109 a TC-117 |
| HU-015 | Registrar pago | RF-006.01, RF-006.02, RN-005, RN-012, RNF-005 | 7 | 10 | TC-118 a TC-127 |
| HU-016 | Validar o rechazar pago | RF-006.03, RF-001.05, RNF-014 | 6 | 7 | TC-128 a TC-134 |
| HU-017 | Pagar el saldo | RF-006.04, RN-005 | 6 | 7 | TC-135 a TC-141 |
| HU-018 | Revisar diseño | RF-007.01, RN-006, RN-014 | 7 | 9 | TC-142 a TC-150 |
| HU-019 | Corregir diseño observado | RF-007.02, RN-003, RN-004 | 6 | 7 | TC-151 a TC-157 |
| HU-020 | Avance de producción y entrega | RF-007.03, RN-006, RNF-014 | 6 | 7 | TC-158 a TC-164 |
| HU-021 | Consultar estado e historial del pedido | RF-008.01, RN-009, RNF-006, RNF-014, RNF-017 | 6 | 6 | TC-165 a TC-170 |
| HU-022 | Avisos por correo | RF-008.02, RF-008.03 | 6 | 6 | TC-171 a TC-176 |
| HU-023 | Panel de pedidos | RF-009.01, RF-009.02, RNF-008 | 6 | 7 | TC-177 a TC-183 |
| HU-024 | Zonas de delivery | RF-009.04, RN-007, RN-010 | 6 | 7 | TC-184 a TC-190 |
| Transversal | E2E y no funcionales | RNF-001, RNF-002, RNF-006, RNF-008, RNF-009, RNF-010, RNF-013, RNF-014 | — | 13 | TC-191 a TC-203 |

---

## 7. Resumen de cobertura

| Indicador | Valor |
|---|---|
| Historias del MVP con casos | 24 de 24 |
| Escenarios Gherkin cubiertos | 98 de 98 (24 de ellos parametrizados) |
| Requerimientos funcionales P0 cubiertos | 34 de 34 |
| Hallazgos de la auditoría trazados | 152 de 152, a través de su historia |
| Casos de prueba | 203 |
| Ejecutables por API | 191 |
| Ejecutables en navegador (UI) | 9 |
| No simulables (BLOCKED) | 3 |

| Técnica | Casos |
|---|---|
| Valores límite (BVA) | 89 |
| Partición de equivalencia (EP) | 28 |
| Concurrencia e idempotencia (CONC) | 20 |
| Seguridad y control de acceso (SEC) | 17 |
| Adivinanza de errores (EG) | 16 |
| Transición de estados (TE) | 16 |
| Tabla de decisión (TD) | 10 |
| Extremo a extremo (E2E) | 3 |
| Inspección (Inspección) | 2 |
| Carga (Carga) | 1 |
| Procedimiento (Procedimiento) | 1 |
