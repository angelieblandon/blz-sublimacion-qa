# Fase 1 — Auditoría de historias de usuario (Shift-Left)

**Proyecto:** BLZ Sublimación — MVP
**Fecha:** 19 de diciembre de 2026
**Entradas:** `02_historias_usuario_base.md` (v1.0) contrastado con `01_lista_requerimientos.md` (v1.0) y `00_caso_de_negocio.md`
**Skill aplicada:** `auditar-hu` (rol "abogado del diablo", 4 pasos: INVEST, vacíos y ambigüedades, preguntas "Three Amigos" e historia mejorada)
**Alcance:** las 24 historias P0 del MVP (HU-001 a HU-024). Las historias P1 del backlog (HU-025 a HU-027) no se auditan.

---

## 1. Resumen

| Indicador | Valor |
|---|---|
| Historias auditadas | 24 |
| Hallazgos | 152 |
| — Ambigüedad / regla inexacta | 41 |
| — Flujo alternativo / excepción | 37 |
| — Concurrencia / idempotencia | 26 |
| — Fronteras de datos / seguridad | 48 |
| Preguntas para el refinamiento | 96 (48 para la dueña del negocio y 48 técnicas) |
| Decisiones que resuelven los hallazgos | 30 (D-01 a D-30, en las historias refinadas) |
| Promedio INVEST más bajo | Testeable: 2.3 de 5 |

**Conclusión:** las historias base son valiosas y negociables, pero **no son testeables ni estimables tal como están**. Usan adjetivos sin límite ("segura", "baja resolución", "un tiempo", "temporalmente"), no definen qué responde el sistema ante un error y no contemplan doble clic, cortes de red ni acciones simultáneas sobre un pedido. Los riesgos más serios para el negocio son:

1. **Dinero:** redondeo y fronteras del descuento, base del delivery gratis, cálculo del adelanto y comprobantes reutilizados (HU-010, HU-013, HU-015).
2. **Producir sin cobrar:** pedidos que avanzan sin pago validado o se entregan sin saldo (HU-016, HU-017, HU-020).
3. **Datos de clientes:** pedidos, diseños y comprobantes accesibles cambiando un número en la URL (HU-004, HU-021).
4. **Stock:** sobreventa por confirmaciones simultáneas y stock retenido por pedidos que nunca se pagan (HU-007, HU-012).
5. **Archivos:** archivos maliciosos con extensión falsa y diseños que no sirven para imprimir (HU-008, HU-015).

---

## 2. Paso 1 — Scorecard INVEST

Escala de 1 (deficiente) a 5 (óptimo).

| HU | Título | I | N | V | E | S | T | Promedio |
|---|---|---|---|---|---|---|---|---|
| HU-001 | Registro de cliente | 4 | 4 | 5 | 3 | 4 | 2 | 3.7 |
| HU-002 | Inicio y cierre de sesión | 4 | 4 | 5 | 3 | 4 | 2 | 3.7 |
| HU-003 | Recuperación de contraseña | 4 | 4 | 5 | 3 | 5 | 2 | 3.8 |
| HU-004 | Acceso según rol | 3 | 4 | 5 | 3 | 4 | 2 | 3.5 |
| HU-005 | Ver catálogo y detalle de producto | 5 | 4 | 5 | 4 | 5 | 3 | 4.3 |
| HU-006 | Gestionar productos, variantes y precios | 4 | 4 | 5 | 3 | 3 | 2 | 3.5 |
| HU-007 | Gestionar insumos y stock | 3 | 4 | 5 | 3 | 4 | 2 | 3.5 |
| HU-008 | Subir diseño y texto personalizado | 4 | 4 | 5 | 3 | 4 | 2 | 3.7 |
| HU-009 | Vista previa del producto personalizado | 3 | 4 | 4 | 3 | 5 | 1 | 3.3 |
| HU-010 | Cotizar con descuento por volumen | 4 | 4 | 5 | 4 | 5 | 3 | 4.2 |
| HU-011 | Carrito de compras | 3 | 4 | 5 | 4 | 5 | 3 | 4.0 |
| HU-012 | Confirmar pedido | 2 | 4 | 5 | 3 | 3 | 2 | 3.2 |
| HU-013 | Costo de delivery y fecha estimada | 3 | 4 | 5 | 3 | 4 | 2 | 3.5 |
| HU-014 | Cancelar pedido | 4 | 4 | 5 | 3 | 5 | 2 | 3.8 |
| HU-015 | Registrar pago | 3 | 4 | 5 | 3 | 4 | 2 | 3.5 |
| HU-016 | Validar o rechazar pago | 3 | 4 | 5 | 4 | 5 | 2 | 3.8 |
| HU-017 | Pagar el saldo | 2 | 4 | 4 | 3 | 5 | 2 | 3.3 |
| HU-018 | Revisar diseño | 3 | 4 | 5 | 3 | 4 | 2 | 3.5 |
| HU-019 | Corregir diseño observado | 2 | 4 | 5 | 4 | 5 | 3 | 3.8 |
| HU-020 | Avance de producción y entrega | 3 | 4 | 5 | 4 | 5 | 3 | 4.0 |
| HU-021 | Consultar estado e historial del pedido | 3 | 4 | 5 | 4 | 5 | 3 | 4.0 |
| HU-022 | Avisos por correo | 3 | 4 | 4 | 3 | 4 | 2 | 3.3 |
| HU-023 | Panel de pedidos | 3 | 4 | 5 | 4 | 4 | 3 | 3.8 |
| HU-024 | Zonas de delivery | 3 | 4 | 5 | 4 | 5 | 3 | 4.0 |
| | **Promedio** | **3.2** | **4.0** | **4.9** | **3.4** | **4.4** | **2.3** | **3.7** |

Las historias con independencia baja (HU-012, HU-017 y HU-019) dependen de otras para poder probarse de punta a punta; se ordenan en la sección "Depende de" de las historias refinadas.

---

## 3. Pasos 2 y 3 — Hallazgos y preguntas por historia

Categorías: **AMB** = ambigüedad léxica o regla inexacta; **ALT** = flujo alternativo o excepción omitida; **CON** = concurrencia e idempotencia; **FRO** = fronteras de datos y seguridad.

En las preguntas, **PO** = dueña del negocio (Product Owner) y **TL** = líder técnico. La columna "Supuesto propuesto" es la respuesta que se usa en las historias refinadas mientras no haya otra.

### HU-001: Registro de cliente

**INVEST:** I 4 · N 4 · V 5 · E 3 · S 4 · T 2

- **Estimable (3):** "Contraseña segura" no define longitud ni composición, y el celular no tiene formato: el equipo no puede estimar las validaciones.
- **Testeable (2):** "El correo no puede estar registrado" no dice qué responde el sistema (código, mensaje, estado); no hay oráculo.

| ID hallazgo | Categoría | Criterio original afectado | Riesgo en producción / impacto | Regla o RF omitido |
|---|---|---|---|---|
| H-001-01 | AMB | "La contraseña debe ser segura" | Cada desarrollador aplica una regla distinta; se aceptan contraseñas débiles | Longitud y composición exactas (RNF-002) |
| H-001-02 | AMB | "El formulario pide … celular" | Se registran celulares inválidos y fallan los avisos de entrega | Formato: 9 dígitos que empiezan con 9 (RF-001.01) |
| H-001-03 | FRO | "El correo no puede estar registrado previamente" | Duplicados por mayúsculas (Rosa@ y rosa@) y cuentas cruzadas | Comparación sin distinguir mayúsculas (RF-001.01) |
| H-001-04 | FRO | Nombres y apellidos sin límites | XSS almacenado en nombres que luego ve la administradora; textos de miles de caracteres | Longitud 2–50, recorte de espacios y escape de HTML (RNF-006) |
| H-001-05 | CON | Envío del formulario | Doble clic crea dos cuentas con el mismo correo | Restricción única en base de datos; la segunda petición recibe 409 (RF-001.01) |
| H-001-06 | ALT | "Debe aceptar el tratamiento de sus datos" | Registro sin consentimiento enviando la petición directo al API | Validación del consentimiento en el servidor y registro de su fecha (RNF-015) |
| H-001-07 | FRO | "Queda con el rol cliente" | Un atacante envía `rol: administradora` en el cuerpo y entra al panel | El rol lo fija el servidor; los campos extra se ignoran (RF-001.05, RNF-003) |

| # | Para | Pregunta | Supuesto propuesto |
|---|---|---|---|
| Q-001-1 | PO | ¿Qué reglas exactas debe cumplir la contraseña? | De 8 a 64 caracteres, con al menos una letra y un número |
| Q-001-2 | PO | ¿Hay que verificar el correo antes de poder pedir? | No en el MVP: al registrarse entra directo |
| Q-001-3 | TL | ¿Qué responde el API si el correo ya existe? | `409 CORREO_REGISTRADO` con el mensaje "Ese correo ya tiene una cuenta. Inicia sesión o recupera tu contraseña" |
| Q-001-4 | TL | ¿Cómo se evita el doble registro por doble clic? | Índice único sobre el correo en minúsculas; la segunda petición recibe 409 |

### HU-002: Inicio y cierre de sesión

**INVEST:** I 4 · N 4 · V 5 · E 3 · S 4 · T 2

- **Estimable (3):** No se define la duración del bloqueo ni el tiempo de inactividad: no se puede dimensionar la lógica de sesión.
- **Testeable (2):** "Se muestra un mensaje de error" y "se bloquea temporalmente" no tienen oráculo (código, mensaje, duración).

| ID hallazgo | Categoría | Criterio original afectado | Riesgo en producción / impacto | Regla o RF omitido |
|---|---|---|---|---|
| H-002-01 | AMB | "La cuenta se bloquea temporalmente" | Bloqueos eternos o de segundos; reclamos de clientes | Duración exacta: 15 min (RF-001.04) |
| H-002-02 | AMB | "La sesión se cierra sola por inactividad" | Sesiones abiertas en equipos compartidos | Tiempo exacto: 30 min (RNF-007) |
| H-002-03 | FRO | "Ante datos incorrectos se muestra un mensaje" | Un mensaje distinto para correo inexistente permite saber quién es cliente | Mismo código y mensaje para correo inexistente y contraseña errónea (RNF-004) |
| H-002-04 | FRO | "Tras 5 intentos fallidos" | No está claro si el 5.º ya bloquea ni si un acceso correcto reinicia el conteo | Valores límite 4, 5 y 6 intentos consecutivos; reinicio tras acceso correcto |
| H-002-05 | CON | Sesiones en varios dispositivos | Cerrar sesión en el celular cierra o no la computadora; comportamiento impredecible | Política de sesiones simultáneas |
| H-002-06 | ALT | Cuenta bloqueada | El cliente queda 15 min sin salida | Recuperar la contraseña desbloquea la cuenta (RF-001.03) |
| H-002-07 | FRO | Cookie de sesión | Robo de sesión por XSS | Cookie `HttpOnly`, `Secure` y `SameSite` (RNF-006) |

| # | Para | Pregunta | Supuesto propuesto |
|---|---|---|---|
| Q-002-1 | PO | ¿Cuánto dura el bloqueo y qué mensaje ve el cliente? | 15 min; "Tu cuenta está bloqueada por 15 minutos. Puedes recuperar tu contraseña para entrar ahora" |
| Q-002-2 | PO | ¿Se permite tener la sesión abierta en varios dispositivos? | Sí; cerrar sesión solo cierra la del dispositivo actual |
| Q-002-3 | TL | ¿Qué códigos devuelve el API? | `401 CREDENCIALES_INVALIDAS`; `423 CUENTA_BLOQUEADA` |
| Q-002-4 | TL | ¿Cómo se mide la inactividad? | En el servidor, desde la última petición; a los 30:00 min la sesión vence y responde 401 |

### HU-003: Recuperación de contraseña

**INVEST:** I 4 · N 4 · V 5 · E 3 · S 5 · T 2

- **Estimable (3):** "Vence después de un tiempo" no permite estimar ni configurar el vencimiento.
- **Testeable (2):** No define qué ocurre con un correo inexistente, con un enlace usado ni con un enlace vencido.

| ID hallazgo | Categoría | Criterio original afectado | Riesgo en producción / impacto | Regla o RF omitido |
|---|---|---|---|---|
| H-003-01 | AMB | "El enlace vence después de un tiempo" | Enlaces válidos durante días; riesgo si el correo del cliente es comprometido | Vigencia exacta: 30 min |
| H-003-02 | FRO | "El cliente ingresa su correo" | Una respuesta distinta para correos inexistentes revela quién es cliente | Respuesta idéntica exista o no el correo |
| H-003-03 | ALT | Enlace usado dos veces | Un enlace interceptado sirve para cambiar la contraseña otra vez | Enlace de un solo uso |
| H-003-04 | CON | Varios enlaces pedidos seguidos | Hay varios enlaces válidos al mismo tiempo | Solo vale el último; pedir uno nuevo invalida los anteriores |
| H-003-05 | ALT | Servicio de correo caído | El cliente espera un correo que nunca llega | Envío con reintentos y registro del fallo (RF-008.02) |
| H-003-06 | FRO | Después de cambiar la contraseña | Las sesiones abiertas en otros equipos siguen activas | Cerrar todas las sesiones y desbloquear la cuenta |

| # | Para | Pregunta | Supuesto propuesto |
|---|---|---|---|
| Q-003-1 | PO | ¿Qué mensaje ve el cliente después de pedir el enlace? | "Si el correo está registrado, te enviamos un enlace. Revisa tu bandeja" |
| Q-003-2 | PO | ¿Recuperar la contraseña desbloquea una cuenta bloqueada? | Sí |
| Q-003-3 | TL | ¿Cuánto dura el enlace y cómo se guarda? | 30 min, un solo uso, guardado con hash; uno nuevo invalida los anteriores |
| Q-003-4 | TL | ¿Qué pasa con las sesiones abiertas al cambiar la contraseña? | Se revocan todas |

### HU-004: Acceso según rol

**INVEST:** I 3 · N 4 · V 5 · E 3 · S 4 · T 2

- **Estimable (3):** No indica qué responde el sistema en cada caso ni qué pasa con los archivos privados.
- **Testeable (2):** "No puede abrir" y "no puede ver" no tienen código de respuesta; no se puede escribir un oráculo.

| ID hallazgo | Categoría | Criterio original afectado | Riesgo en producción / impacto | Regla o RF omitido |
|---|---|---|---|---|
| H-004-01 | AMB | "Un cliente no puede abrir el panel" | Cada pantalla responde distinto y algunas devuelven datos antes de bloquear | 401 sin sesión; 403 para un cliente en el panel (RNF-003) |
| H-004-02 | FRO | "No puede ver pedidos de otro cliente" | Cambiar el número en la URL muestra el pedido de otra persona (IDOR) | 404 para recursos de otro cliente, sin revelar que existen (RN-009) |
| H-004-03 | FRO | Diseños y comprobantes | Un enlace directo al archivo funciona sin sesión | Enlaces temporales emitidos tras validar el permiso (RNF-005) |
| H-004-04 | ALT | Sesión vencida con el panel abierto | Una acción de la administradora queda a medias | 401 y retorno al inicio de sesión |
| H-004-05 | CON | Dos pestañas: en una se cierra sesión | La otra pestaña sigue operando con la sesión revocada | Revocación inmediata en el servidor |
| H-004-06 | ALT | "El visitante solo accede al catálogo y a la cotización" | No dice qué pasa si el visitante intenta agregar al carrito | Se pide iniciar sesión y se vuelve al producto |

| # | Para | Pregunta | Supuesto propuesto |
|---|---|---|---|
| Q-004-1 | PO | ¿El visitante puede armar un carrito antes de registrarse? | No; al agregar al carrito se le pide iniciar sesión |
| Q-004-2 | PO | ¿Qué ve un cliente que abre un pedido ajeno? | La misma página "Pedido no encontrado" que para un código inexistente |
| Q-004-3 | TL | ¿Qué códigos se usan? | 401 sin sesión; 403 cliente en operación de administradora; 404 recurso de otro cliente |
| Q-004-4 | TL | ¿Cómo se protegen los archivos? | Almacenamiento privado; descarga por enlace firmado de 5 min, emitido tras validar el permiso |

### HU-005: Ver catálogo y detalle de producto

**INVEST:** I 5 · N 4 · V 5 · E 4 · S 5 · T 3

- **Estimable (4):** Estimable en lo general, pero "precio base" y "disponibilidad" admiten varias lecturas.
- **Testeable (3):** No define qué precio se muestra con variantes de distinto precio ni qué es "disponible".

| ID hallazgo | Categoría | Criterio original afectado | Riesgo en producción / impacto | Regla o RF omitido |
|---|---|---|---|---|
| H-005-01 | AMB | "Precio base" en la tarjeta | Con variantes de distinto precio no se sabe cuál mostrar | "Desde S/ X" con el menor precio de las variantes activas (RF-002.01) |
| H-005-02 | AMB | "Disponibilidad" | El cliente intenta pedir un producto agotado | Disponible si alguna variante tiene stock ≥ 1; si ninguna, "Agotado" (RN-011) |
| H-005-03 | ALT | Producto sin variantes activas | Se muestra un producto que no se puede pedir | No se muestra |
| H-005-04 | FRO | "Los productos desactivados no se muestran" | Por URL directa se puede abrir y cotizar un producto desactivado | 404 también por URL |
| H-005-05 | CON | El stock cambia mientras el cliente mira | Ve "disponible" y al pedir falla sin explicación | Se revalida al agregar al carrito y al confirmar (RN-011) |
| H-005-06 | FRO | Catálogo sin paginación | Página lenta con muchos productos | 12 por página; respuesta ≤ 3 s (RNF-008) |

| # | Para | Pregunta | Supuesto propuesto |
|---|---|---|---|
| Q-005-1 | PO | ¿Qué precio se muestra en la tarjeta? | "Desde" y el menor precio de sus variantes activas |
| Q-005-2 | PO | ¿Se muestran productos agotados? | Sí, con la etiqueta "Agotado" y sin botón "Personalizar" |
| Q-005-3 | TL | ¿Qué responde el API para un producto desactivado? | 404 |
| Q-005-4 | TL | ¿Cómo se pagina? | 12 por página, ordenados por categoría y nombre |

### HU-006: Gestionar productos, variantes y precios

**INVEST:** I 4 · N 4 · V 5 · E 3 · S 3 · T 2

- **Estimable (3):** "Apta para sublimación" no es medible y la historia junta productos, variantes y precios.
- **Testeable (2):** No hay límites de precio, nombre ni atributos; no se puede escribir un oráculo para "variante apta".

| ID hallazgo | Categoría | Criterio original afectado | Riesgo en producción / impacto | Regla o RF omitido |
|---|---|---|---|---|
| H-006-01 | AMB | "Solo variantes aptas para sublimación" | El sistema no puede validar algo subjetivo | Lista cerrada de materiales y colores por categoría (RN-001) |
| H-006-02 | FRO | "Cada variante tiene precio base" | Precio 0, negativo o con 3 decimales | De S/ 0.01 a S/ 9 999.99, con 2 decimales (RNF-016) |
| H-006-03 | ALT | Desactivar con carritos abiertos | Carritos con productos que ya no se venden | La línea del carrito se marca "No disponible" |
| H-006-04 | ALT | Eliminar un producto | Se pierde el historial de pedidos | No se elimina; solo se desactiva |
| H-006-05 | CON | La administradora cambia un precio mientras un cliente confirma | El cliente paga un precio distinto del que vio | Se congela el precio vigente al confirmar (RN-010) |
| H-006-06 | FRO | Nombre y descripción | XSS en la descripción que ven los clientes | Nombre 3–80, descripción hasta 1 000, sin HTML (RNF-006) |
| H-006-07 | FRO | Variantes repetidas | Dos "Polo blanco M" con stock distinto | Combinación de atributos única por producto |

| # | Para | Pregunta | Supuesto propuesto |
|---|---|---|---|
| Q-006-1 | PO | ¿Cuáles son los materiales y colores aptos por producto? | Los de la tabla 7.1 de requerimientos |
| Q-006-2 | PO | ¿Qué pasa con un producto en el carrito si se desactiva? | Se marca "No disponible" y no se puede confirmar |
| Q-006-3 | TL | ¿Qué responde el API al registrar una variante no apta? | `422 VARIANTE_NO_SUBLIMABLE` |
| Q-006-4 | TL | ¿Cómo se garantiza el precio al confirmar? | Se lee dentro de la transacción de confirmación y se copia a la línea del pedido |

### HU-007: Gestionar insumos y stock

**INVEST:** I 3 · N 4 · V 5 · E 3 · S 4 · T 2

- **Estimable (3):** No dice en qué momento se descuenta el stock ni cómo se compara con el mínimo.
- **Testeable (2):** "Baja del mínimo" no tiene operador; no hay oráculo para la alerta ni para la venta simultánea.

| ID hallazgo | Categoría | Criterio original afectado | Riesgo en producción / impacto | Regla o RF omitido |
|---|---|---|---|---|
| H-007-01 | AMB | "Cuando un insumo baja del mínimo" | Alertas tardías o repetidas | Alerta cuando stock < mínimo, una sola vez hasta reponer |
| H-007-02 | AMB | "Al confirmar un pedido se descuenta" | Duda entre descontar al agregar al carrito, al confirmar o al producir | Se descuenta al confirmar el pedido |
| H-007-03 | CON | Dos clientes confirman las últimas unidades a la vez | Stock negativo: se vende lo que no hay | Descuento atómico; el segundo recibe `409 STOCK_INSUFICIENTE` |
| H-007-04 | ALT | Pedido que nunca se paga | El stock queda reservado para siempre | Cancelación automática a las 48 h y devolución del stock |
| H-007-05 | FRO | Stock y mínimo | Negativos, decimales o cantidades enormes | Enteros de 0 a 99 999 |
| H-007-06 | ALT | Ajuste manual | No queda registro de quién cambió el stock | Motivo obligatorio y registro inalterable (RNF-014) |

| # | Para | Pregunta | Supuesto propuesto |
|---|---|---|---|
| Q-007-1 | PO | ¿Cuándo se reserva el stock? | Al confirmar el pedido |
| Q-007-2 | PO | ¿Qué pasa con un pedido que no se paga? | Se cancela solo a las 48 h y devuelve el stock |
| Q-007-3 | TL | ¿Cómo se evita la sobreventa? | Actualización condicional (stock ≥ cantidad) dentro de la transacción |
| Q-007-4 | TL | ¿La alerta se repite? | No; una alerta por cada vez que el stock cruza el mínimo |

### HU-008: Subir diseño y texto personalizado

**INVEST:** I 4 · N 4 · V 5 · E 3 · S 4 · T 2

- **Estimable (3):** "Baja resolución" es subjetivo; no se sabe qué validar.
- **Testeable (2):** No hay límites exactos de resolución, tamaño ni caracteres; tampoco códigos de rechazo.

| ID hallazgo | Categoría | Criterio original afectado | Riesgo en producción / impacto | Regla o RF omitido |
|---|---|---|---|---|
| H-008-01 | AMB | "Las imágenes de baja resolución se rechazan" | Rechazos arbitrarios o impresiones pixeladas | Al menos 1500 px en el lado mayor (RN-003) |
| H-008-02 | AMB | "Hasta 10 MB" | 10 000 000 o 10 485 760 bytes | 10 MB = 10 485 760 bytes |
| H-008-03 | FRO | "PNG, JPG o PDF" | Un ejecutable renombrado como .png pasa el filtro | Validar el contenido real del archivo, no la extensión |
| H-008-04 | FRO | "Máximo 30 caracteres" | No se sabe si cuentan los espacios, si se aceptan emojis o HTML | De 0 a 30 caracteres tras recortar espacios; sin emojis ni HTML (RN-004) |
| H-008-05 | ALT | Carga interrumpida | Archivos huérfanos o líneas sin diseño | El diseño es obligatorio para agregar al carrito; la carga es atómica |
| H-008-06 | CON | Reemplazar el archivo dos veces seguidas | Queda asociado un archivo distinto del último | Vale el último archivo subido |
| H-008-07 | FRO | Archivo de 0 bytes o imagen corrupta | Error 500 | `422 ARCHIVO_INVALIDO` |

| # | Para | Pregunta | Supuesto propuesto |
|---|---|---|---|
| Q-008-1 | PO | ¿Se puede pedir solo con texto, sin imagen? | No; el diseño es obligatorio en el MVP |
| Q-008-2 | PO | ¿Qué caracteres admite el texto? | Letras con tildes y ñ, números, espacios y . , ! ? - & ' ; sin emojis |
| Q-008-3 | TL | ¿Cómo se valida el formato? | Por la firma del archivo; códigos `422 FORMATO_NO_PERMITIDO`, `ARCHIVO_MUY_GRANDE`, `RESOLUCION_INSUFICIENTE` |
| Q-008-4 | TL | ¿Dónde se guarda el archivo? | Almacenamiento privado con nombre aleatorio |

### HU-009: Vista previa del producto personalizado

**INVEST:** I 3 · N 4 · V 4 · E 3 · S 5 · T 1

- **Estimable (3):** No dice cómo se ubica el diseño en el área ni qué pasa con un PDF.
- **Testeable (1):** Es visual y sin oráculo: "muestra el diseño" no se puede verificar de forma objetiva.

| ID hallazgo | Categoría | Criterio original afectado | Riesgo en producción / impacto | Regla o RF omitido |
|---|---|---|---|---|
| H-009-01 | AMB | "Dentro del área de impresión" | El diseño se sale del área y se imprime cortado | Escalar el diseño de forma proporcional hasta caber en el área |
| H-009-02 | AMB | "Se actualiza al cambiar" | No dice en cuánto tiempo | Se actualiza en 2 s o menos |
| H-009-03 | ALT | Diseño en PDF | No se sabe qué mostrar | Se muestra un ícono de PDF con el aviso "La vista previa no está disponible para PDF" |
| H-009-04 | FRO | Imagen muy alargada o con transparencia | La vista previa distorsiona el diseño | Mantener la proporción original |
| H-009-05 | CON | Cambiar varias veces de variante rápido | Se muestra la vista de una variante con los datos de otra | Solo se muestra la última selección |
| H-009-06 | FRO | Texto con caracteres especiales | XSS en la vista previa | Texto escapado (RNF-006) |

| # | Para | Pregunta | Supuesto propuesto |
|---|---|---|---|
| Q-009-1 | PO | ¿La vista previa es exacta o referencial? | Referencial, con la nota "Vista previa referencial; los colores pueden variar ligeramente" |
| Q-009-2 | PO | ¿Dónde va el texto? | Debajo del diseño, centrado |
| Q-009-3 | TL | ¿Se genera en el navegador o en el servidor? | En el navegador; el servidor no la guarda |
| Q-009-4 | TL | ¿Cómo se prueba? | Con capturas de pantalla y verificando que el diseño quede dentro del área |

### HU-010: Cotizar con descuento por volumen

**INVEST:** I 4 · N 4 · V 5 · E 4 · S 5 · T 3

- **Estimable (4):** Estimable, salvo el redondeo y si el descuento es por línea o por pedido.
- **Testeable (3):** "Desde 12" no aclara el operador ni el redondeo; los totales esperados no se pueden calcular con certeza.

| ID hallazgo | Categoría | Criterio original afectado | Riesgo en producción / impacto | Regla o RF omitido |
|---|---|---|---|---|
| H-010-01 | AMB | "Desde 12 unidades" | No se sabe si es ≥ 12 o > 12, ni si cuenta la línea o el pedido | ≥ 12 unidades por línea (RN-002) |
| H-010-02 | AMB | Sin regla de redondeo | Diferencias de céntimos entre pantalla y pedido | Precio unitario con descuento redondeado a 2 decimales, mitad hacia arriba; total = unitario × cantidad (RNF-016) |
| H-010-03 | FRO | "La cantidad va de 1 a 200" | 0, 201, negativos, decimales o texto | Entero de 1 a 200; fuera de rango `422 CANTIDAD_FUERA_DE_RANGO` |
| H-010-04 | FRO | Fronteras de descuento | Errores típicos en 11/12 y 49/50 | Valores límite 11, 12, 49 y 50 |
| H-010-05 | ALT | El precio cambia mientras cotiza | El total mostrado difiere del confirmado | Se recalcula al confirmar con el precio vigente |
| H-010-06 | CON | Cálculo en el navegador | El cliente manipula el precio enviado | El servidor recalcula y no acepta precios del cliente (RNF-003) |

| # | Para | Pregunta | Supuesto propuesto |
|---|---|---|---|
| Q-010-1 | PO | ¿El descuento es por línea o por todo el pedido? | Por línea (misma variante y diseño) |
| Q-010-2 | PO | ¿Qué pasa si piden más de 200? | Mensaje "Para más de 200 unidades, escríbenos"; fuera del MVP |
| Q-010-3 | TL | ¿Qué redondeo se usa? | Mitad hacia arriba a 2 decimales sobre el precio unitario |
| Q-010-4 | TL | ¿Dónde se calcula el precio? | En el servidor; el navegador solo lo muestra |

### HU-011: Carrito de compras

**INVEST:** I 3 · N 4 · V 5 · E 4 · S 5 · T 3

- **Estimable (4):** Estimable, pero no define límites ni el caso de productos no disponibles.
- **Testeable (3):** No hay oráculo para una línea no disponible ni para una cantidad inválida.

| ID hallazgo | Categoría | Criterio original afectado | Riesgo en producción / impacto | Regla o RF omitido |
|---|---|---|---|---|
| H-011-01 | AMB | "Productos personalizados" | No se sabe si la misma variante con dos diseños es una línea o dos | Líneas separadas |
| H-011-02 | FRO | Sin límite de líneas | Carritos enormes que degradan el sistema | Máximo 10 líneas |
| H-011-03 | ALT | Producto desactivado o sin stock en el carrito | La confirmación falla sin aviso | La línea se marca "No disponible" y no suma al total |
| H-011-04 | CON | Dos pestañas editan el mismo carrito | Cambios perdidos | Carrito en el servidor; vale la última edición |
| H-011-05 | FRO | Cantidad editada a 0 | No se sabe si se quita o es error | 0 → `422 CANTIDAD_FUERA_DE_RANGO`; para quitar se usa "Quitar" |
| H-011-06 | ALT | Visitante sin sesión | No se sabe si puede tener carrito | Debe iniciar sesión (ver HU-004) |

| # | Para | Pregunta | Supuesto propuesto |
|---|---|---|---|
| Q-011-1 | PO | ¿Cuántas líneas puede tener el carrito? | 10 |
| Q-011-2 | PO | ¿Se muestra el carrito con productos no disponibles? | Sí, marcados, para que el cliente los quite |
| Q-011-3 | TL | ¿El carrito vive en el servidor o en el navegador? | En el servidor, por cliente |
| Q-011-4 | TL | ¿Se recalcula el descuento al cambiar la cantidad? | Sí, en el servidor |

### HU-012: Confirmar pedido

**INVEST:** I 2 · N 4 · V 5 · E 3 · S 3 · T 2

- **Estimable (3):** Junta confirmación, stock, código y congelamiento de precios; depende de HU-007, HU-011 y HU-013.
- **Testeable (2):** No define idempotencia, qué pasa con stock parcial ni el formato exacto del correlativo.

| ID hallazgo | Categoría | Criterio original afectado | Riesgo en producción / impacto | Regla o RF omitido |
|---|---|---|---|---|
| H-012-01 | CON | Doble clic en "Confirmar" | Dos pedidos y doble descuento de stock | `Idempotency-Key`; un solo pedido (RF-005.04) |
| H-012-02 | CON | Corte de red tras confirmar | El cliente reintenta y duplica | La misma clave devuelve el mismo pedido |
| H-012-03 | AMB | "No se puede confirmar si falta stock" | No se sabe si se confirma lo disponible o nada | Todo o nada: `409 STOCK_INSUFICIENTE` indicando la línea |
| H-012-04 | FRO | Celular y nombre de quien recibe | Datos inválidos impiden la entrega | Celular de 9 dígitos que empieza con 9; nombre de 2 a 100 caracteres |
| H-012-05 | FRO | Dirección | Vacía o de cientos de caracteres | De 5 a 200 caracteres; obligatoria con delivery |
| H-012-06 | ALT | Pedido que no se paga | Stock y código bloqueados | Cancelación automática a las 48 h (ver HU-007) |
| H-012-07 | AMB | Código `BLZ-AAAA-NNNNNN` | No dice si reinicia cada año ni con qué zona horaria | Correlativo anual según la hora de Lima, sin reutilizar números (RN-013) |

| # | Para | Pregunta | Supuesto propuesto |
|---|---|---|---|
| Q-012-1 | PO | ¿Cuánto espera un pedido sin pago antes de cancelarse? | 48 h |
| Q-012-2 | PO | ¿Se puede confirmar solo lo que tiene stock? | No; todo o nada |
| Q-012-3 | TL | ¿Cómo funciona la idempotencia? | Cabecera `Idempotency-Key`; la misma clave devuelve el mismo pedido; la misma clave con otro contenido recibe 422 |
| Q-012-4 | TL | ¿Qué va en la transacción? | Stock, pedido, líneas y código en una sola transacción |

### HU-013: Costo de delivery y fecha estimada

**INVEST:** I 3 · N 4 · V 5 · E 3 · S 4 · T 2

- **Estimable (3):** No dice desde cuándo se cuentan los días, ni si sábados y feriados son hábiles.
- **Testeable (2):** "Gratis desde S/ 250.00" no aclara sobre qué monto ni con qué operador; no se puede calcular el oráculo.

| ID hallazgo | Categoría | Criterio original afectado | Riesgo en producción / impacto | Regla o RF omitido |
|---|---|---|---|---|
| H-013-01 | AMB | "Gratis desde S/ 250.00" | No se sabe si es sobre el subtotal o el total, ni si 250.00 exacto ya es gratis | Subtotal con descuentos ≥ S/ 250.00, sin contar el delivery (RN-007) |
| H-013-02 | AMB | "3 días hábiles" | No dice desde cuándo, ni si sábados o feriados cuentan | Desde el día siguiente a la confirmación; hábiles de lunes a sábado; feriados no considerados en el MVP (RN-006) |
| H-013-03 | AMB | "5 desde 50 unidades" | No dice si son 50 por línea o en todo el pedido | 50 unidades o más en todo el pedido |
| H-013-04 | FRO | Fronteras de monto y unidades | Errores en S/ 249.99 y S/ 250.00, en 49 y 50 unidades | Valores límite |
| H-013-05 | ALT | La zona cambia de costo después de confirmar | Se cobra distinto de lo confirmado | El costo se congela al confirmar (RN-010) |
| H-013-06 | FRO | Distrito inexistente o sin cobertura enviado por API | Delivery con costo 0 | `422 DISTRITO_SIN_COBERTURA` |
| H-013-07 | CON | El cliente cambia de distrito varias veces y confirma enseguida | Se confirma con el costo del distrito anterior | El servidor recalcula el costo con el distrito enviado al confirmar |

| # | Para | Pregunta | Supuesto propuesto |
|---|---|---|---|
| Q-013-1 | PO | ¿Qué distritos y costos tiene cada zona? | La tabla de zonas propuesta en las historias refinadas |
| Q-013-2 | PO | ¿Los feriados cuentan como días hábiles? | En el MVP sí se cuentan; solo se excluyen los domingos |
| Q-013-3 | TL | ¿Dónde se calcula la fecha? | En el servidor, con la zona horaria America/Lima |
| Q-013-4 | TL | ¿Cuándo se recalcula la fecha? | Al pasar a En producción, contando desde ese día |

### HU-014: Cancelar pedido

**INVEST:** I 4 · N 4 · V 5 · E 3 · S 5 · T 2

- **Estimable (3):** No dice qué pasa con el dinero ni con el stock.
- **Testeable (2):** "Antes de En producción" no lista los estados permitidos ni el código de rechazo.

| ID hallazgo | Categoría | Criterio original afectado | Riesgo en producción / impacto | Regla o RF omitido |
|---|---|---|---|---|
| H-014-01 | ALT | Cancelar un pedido con pago validado | Dinero sin devolver y sin registro | Marca "Reembolso pendiente" para la administradora |
| H-014-02 | ALT | Stock reservado | No se devuelve al cancelar | Devolver el stock al cancelar (HU-007) |
| H-014-03 | CON | El cliente cancela mientras la administradora aprueba el diseño | El pedido queda en producción y cancelado a la vez | Prospera lo primero; lo otro recibe `409 ESTADO_CAMBIO` |
| H-014-04 | AMB | "Antes de que el pedido esté En producción" | No lista los estados exactos | Pendiente de pago, Pago por validar, Diseño en revisión y Diseño observado (RN-008) |
| H-014-05 | FRO | Sin motivo | No se puede analizar por qué cancelan | Motivo obligatorio de una lista |
| H-014-06 | FRO | Cancelar un pedido ajeno por API | Sabotaje entre clientes | 404 (RN-009) |

| # | Para | Pregunta | Supuesto propuesto |
|---|---|---|---|
| Q-014-1 | PO | ¿Qué pasa con el dinero de un pedido pagado que se cancela? | Se devuelve fuera del sistema; el pedido muestra "Reembolso pendiente" hasta que la administradora lo marca como realizado |
| Q-014-2 | PO | ¿La administradora también puede cancelar? | Sí, con motivo, en los mismos estados |
| Q-014-3 | TL | ¿Cómo se resuelve la cancelación simultánea a otra acción? | Control de versión del pedido; la segunda recibe 409 |
| Q-014-4 | TL | ¿Qué código recibe una cancelación no permitida? | `409 ESTADO_NO_PERMITE_CANCELAR` |

### HU-015: Registrar pago

**INVEST:** I 3 · N 4 · V 5 · E 3 · S 4 · T 2

- **Estimable (3):** No dice cómo se calcula el adelanto ni qué datos valida el número de operación.
- **Testeable (2):** No hay oráculo para un comprobante repetido ni para un pago doble.

| ID hallazgo | Categoría | Criterio original afectado | Riesgo en producción / impacto | Regla o RF omitido |
|---|---|---|---|---|
| H-015-01 | AMB | "Adelanto del 50 %" | No dice si es sobre productos o sobre el total con delivery, ni cómo se redondea | 50 % del total con delivery, redondeado a 2 decimales, mitad hacia arriba (RN-005) |
| H-015-02 | AMB | "Indica si debe pagar el total o el adelanto" | No dice si quien califica puede pagar todo igual | El cliente elige total o adelanto si califica |
| H-015-03 | FRO | Número de operación | Un mismo comprobante se usa para dos pedidos | Único por medio de pago entre pagos no rechazados: `409 OPERACION_DUPLICADA` |
| H-015-04 | FRO | Monto del pago | El cliente registra menos de lo que debe | El monto lo calcula el sistema; el cliente no lo edita |
| H-015-05 | FRO | "JPG, PNG o PDF de hasta 5 MB" | Archivos maliciosos o mayores | 5 MB = 5 242 880 bytes; validación del contenido real (RN-012) |
| H-015-06 | CON | Doble clic en "Registrar pago" | Dos pagos por validar | Un solo pago por validar por pedido; idempotencia |
| H-015-07 | ALT | Pedido cancelado o ya pagado | Se registra un pago que no corresponde | `409 ESTADO_NO_PERMITE_PAGO` |

| # | Para | Pregunta | Supuesto propuesto |
|---|---|---|---|
| Q-015-1 | PO | ¿Quien califica para adelanto puede pagar el total? | Sí |
| Q-015-2 | PO | ¿Qué formato tiene el número de operación? | De 6 a 20 letras o números |
| Q-015-3 | TL | ¿Cómo se garantiza que el número de operación no se repita? | Índice único por medio y número entre pagos no rechazados |
| Q-015-4 | TL | ¿Quién define el monto? | El servidor |

### HU-016: Validar o rechazar pago

**INVEST:** I 3 · N 4 · V 5 · E 4 · S 5 · T 2

- **Estimable (4):** Estimable, salvo los límites del motivo y el caso del saldo.
- **Testeable (2):** No hay oráculo para validar dos veces ni para la acción simultánea del cliente.

| ID hallazgo | Categoría | Criterio original afectado | Riesgo en producción / impacto | Regla o RF omitido |
|---|---|---|---|---|
| H-016-01 | AMB | "Se indica el motivo" | Motivos vacíos o de una letra | Motivo de 10 a 300 caracteres |
| H-016-02 | ALT | Pago rechazado varias veces | Ciclo sin fin | Sin límite; cada rechazo queda en el historial |
| H-016-03 | CON | El cliente cancela mientras se valida | Estados cruzados | La segunda acción recibe 409 |
| H-016-04 | CON | Doble clic en "Validar" | Dos transiciones y dos correos | Una sola transición |
| H-016-05 | ALT | Validar el saldo | Validar el saldo no debe mover el pedido a Diseño en revisión | El saldo validado solo marca "Saldo pagado" |
| H-016-06 | FRO | Un cliente intenta validar su propio pago por API | Fraude | 403 (RF-001.05) |

| # | Para | Pregunta | Supuesto propuesto |
|---|---|---|---|
| Q-016-1 | PO | ¿Hay motivos predefinidos? | Sí: "Monto no coincide", "Comprobante ilegible", "Operación no encontrada" y "Otro" con texto |
| Q-016-2 | PO | ¿Hay límite de rechazos? | No |
| Q-016-3 | TL | ¿Qué responde si un cliente llama a validar? | 403 |
| Q-016-4 | TL | ¿Cómo se evita la doble validación? | Transición con el estado esperado; la segunda recibe 409 |

### HU-017: Pagar el saldo

**INVEST:** I 2 · N 4 · V 4 · E 3 · S 5 · T 2

- **Estimable (3):** Depende de HU-015 y HU-020; no dice en qué estados se puede pagar el saldo.
- **Testeable (2):** "No se entrega sin el saldo validado" no tiene código ni estado esperado.

| ID hallazgo | Categoría | Criterio original afectado | Riesgo en producción / impacto | Regla o RF omitido |
|---|---|---|---|---|
| H-017-01 | AMB | "Antes de la entrega" | No dice desde qué estado se puede pagar el saldo | Desde que el adelanto está validado hasta Listo para entrega |
| H-017-02 | ALT | Saldo rechazado | No dice si bloquea la entrega | Sí, hasta validar un saldo |
| H-017-03 | FRO | "Total menos el adelanto" | Diferencias de céntimos | Saldo = total − adelanto, sin redondeo adicional |
| H-017-04 | CON | La administradora marca Entregado mientras el saldo está por validar | Se entrega sin cobrar | `409 SALDO_PENDIENTE` |
| H-017-05 | ALT | Pago en efectivo contra entrega | No está contemplado | Fuera del MVP |
| H-017-06 | FRO | Registrar saldo en un pedido pagado al 100 % | Pago duplicado | `409 SIN_SALDO_PENDIENTE` |

| # | Para | Pregunta | Supuesto propuesto |
|---|---|---|---|
| Q-017-1 | PO | ¿Se acepta efectivo contra entrega? | No en el MVP |
| Q-017-2 | PO | ¿Desde cuándo se puede pagar el saldo? | Desde que se valida el adelanto |
| Q-017-3 | TL | ¿Cómo se bloquea la entrega? | La transición a Entregado exige saldo validado; si no, 409 |
| Q-017-4 | TL | ¿Cómo se distingue el tipo de pago? | Campo tipo: total, adelanto o saldo |

### HU-018: Revisar diseño

**INVEST:** I 3 · N 4 · V 5 · E 3 · S 4 · T 2

- **Estimable (3):** No dice si se revisa por línea o el pedido completo, ni qué pasa con el dinero al rechazar.
- **Testeable (2):** No hay límites del comentario ni oráculo para observaciones repetidas.

| ID hallazgo | Categoría | Criterio original afectado | Riesgo en producción / impacto | Regla o RF omitido |
|---|---|---|---|---|
| H-018-01 | AMB | "Se escribe un comentario" | Comentarios vacíos o de una letra | De 10 a 500 caracteres (RN-014) |
| H-018-02 | ALT | Rechazar un pedido pagado | Dinero sin devolver | Cancelado con "Reembolso pendiente" |
| H-018-03 | ALT | Observar sin límite | El pedido nunca avanza | Máximo 3 observaciones; después solo aprobar o rechazar |
| H-018-04 | CON | Aprobar mientras el cliente cancela | Ver HU-014 | La segunda acción recibe 409 |
| H-018-05 | AMB | Pedido con varias líneas | No dice si se aprueba por línea | Se revisa el pedido completo; la observación indica la línea |
| H-018-06 | FRO | Aprobar en un estado incorrecto | Producción sin pago | Solo en Diseño en revisión; si no, `409 ESTADO_NO_PERMITE_REVISION` |
| H-018-07 | ALT | Fecha estimada al aprobar | Queda la fecha calculada al confirmar | Se recalcula al pasar a En producción |

| # | Para | Pregunta | Supuesto propuesto |
|---|---|---|---|
| Q-018-1 | PO | ¿Se revisa por línea o el pedido completo? | El pedido completo |
| Q-018-2 | PO | ¿Cuántas veces se puede observar? | 3 |
| Q-018-3 | TL | ¿Qué código recibe una revisión fuera de estado? | `409 ESTADO_NO_PERMITE_REVISION` |
| Q-018-4 | TL | ¿Cuándo se recalcula la fecha? | Al pasar a En producción |

### HU-019: Corregir diseño observado

**INVEST:** I 2 · N 4 · V 5 · E 4 · S 5 · T 3

- **Estimable (4):** Estimable, pero depende de HU-018 y no dice qué se puede cambiar.
- **Testeable (3):** No hay oráculo para un reenvío sin cambios ni para cambios de cantidad.

| ID hallazgo | Categoría | Criterio original afectado | Riesgo en producción / impacto | Regla o RF omitido |
|---|---|---|---|---|
| H-019-01 | ALT | "Sube un nuevo archivo o cambia el texto" | El cliente cambia cantidad o variante y altera el precio | Solo se cambian archivo y texto |
| H-019-02 | FRO | Archivo del reenvío | Archivo inválido en la corrección | Mismas reglas de RN-003 |
| H-019-03 | AMB | Reenvío | No dice si debe cambiar algo | Al menos un cambio en archivo o texto: si no, `422 SIN_CAMBIOS` |
| H-019-04 | CON | Doble reenvío | Dos versiones del diseño | Un solo reenvío; el segundo recibe 409 |
| H-019-05 | ALT | Historial de versiones | Se pierde el diseño anterior | Se conservan las versiones numeradas |
| H-019-06 | ALT | El cliente no corrige nunca | Pedido detenido | La administradora puede cancelarlo con motivo |

| # | Para | Pregunta | Supuesto propuesto |
|---|---|---|---|
| Q-019-1 | PO | ¿Qué puede cambiar el cliente al corregir? | Solo el archivo y el texto |
| Q-019-2 | PO | ¿Hay plazo para corregir? | No; la administradora puede cancelar |
| Q-019-3 | TL | ¿Se guardan versiones? | Sí, numeradas |
| Q-019-4 | TL | ¿Qué pasa si el pedido ya no está observado? | 409 |

### HU-020: Avance de producción y entrega

**INVEST:** I 3 · N 4 · V 5 · E 4 · S 5 · T 3

- **Estimable (4):** Estimable; falta aclarar si se puede retroceder.
- **Testeable (3):** "No puede saltarse estados" no tiene código esperado.

| ID hallazgo | Categoría | Criterio original afectado | Riesgo en producción / impacto | Regla o RF omitido |
|---|---|---|---|---|
| H-020-01 | AMB | "No puede saltarse estados" | No dice si se puede retroceder | Solo avanza; no hay retroceso en el MVP |
| H-020-02 | ALT | Entregado con saldo pendiente | Se entrega sin cobrar | `409 SALDO_PENDIENTE` (HU-017) |
| H-020-03 | CON | Doble clic en "Avanzar" | Salta dos estados | Transición con el estado esperado; la segunda recibe 409 |
| H-020-04 | ALT | Recojo y delivery | No dice si el flujo cambia | Mismo flujo; cambia el texto del aviso |
| H-020-05 | FRO | Un cliente cambia el estado por API | Fraude | 403 |
| H-020-06 | AMB | Fecha de entrega real | No se registra | Se guarda fecha y hora de Entregado |

| # | Para | Pregunta | Supuesto propuesto |
|---|---|---|---|
| Q-020-1 | PO | ¿Se puede retroceder un estado? | No en el MVP |
| Q-020-2 | PO | ¿Se avisa al cliente en Listo para entrega? | Sí, por correo |
| Q-020-3 | TL | ¿Cómo se evita saltar estados? | Transición con estado esperado y control de versión |
| Q-020-4 | TL | ¿Dónde queda el registro? | En el historial inalterable del pedido (RNF-014) |

### HU-021: Consultar estado e historial del pedido

**INVEST:** I 3 · N 4 · V 5 · E 4 · S 5 · T 3

- **Estimable (4):** Estimable; faltan orden, paginación y formato de fechas.
- **Testeable (3):** No hay oráculo para un pedido ajeno ni para una lista vacía.

| ID hallazgo | Categoría | Criterio original afectado | Riesgo en producción / impacto | Regla o RF omitido |
|---|---|---|---|---|
| H-021-01 | FRO | Pedido ajeno por URL | Un cliente ve el pedido de otro (IDOR) | 404 (RN-009) |
| H-021-02 | AMB | Orden de la lista | No dice el orden | Más reciente primero; 10 por página |
| H-021-03 | AMB | Fechas | No dice zona ni formato | Hora de Lima, `dd/mm/aaaa hh:mm` (RNF-017) |
| H-021-04 | ALT | Sin pedidos | Pantalla vacía confusa | Mensaje y enlace al catálogo |
| H-021-05 | FRO | Comentarios con HTML | XSS en el historial | Texto escapado (RNF-006) |
| H-021-06 | CON | El estado cambia mientras se ve | Datos desactualizados | Se actualiza al recargar; no hay tiempo real en el MVP |

| # | Para | Pregunta | Supuesto propuesto |
|---|---|---|---|
| Q-021-1 | PO | ¿Qué datos del pago ve el cliente? | Tipo, medio, monto, estado y motivo de rechazo |
| Q-021-2 | PO | ¿Puede buscar por código? | Sí |
| Q-021-3 | TL | ¿Qué responde un pedido ajeno? | 404 |
| Q-021-4 | TL | ¿Cómo se pagina? | 10 por página |

### HU-022: Avisos por correo

**INVEST:** I 3 · N 4 · V 4 · E 3 · S 4 · T 2

- **Estimable (3):** No define reintentos, contenido exacto ni canal del aviso a la administradora.
- **Testeable (2):** No hay oráculo para fallos del proveedor ni para duplicados.

| ID hallazgo | Categoría | Criterio original afectado | Riesgo en producción / impacto | Regla o RF omitido |
|---|---|---|---|---|
| H-022-01 | ALT | Proveedor de correo caído | Se revierte el cambio de estado o se pierde el aviso | Envío en segundo plano, 3 reintentos, sin revertir la operación |
| H-022-02 | CON | Evento procesado dos veces | Dos correos iguales | Un correo por evento |
| H-022-03 | AMB | "La administradora recibe aviso" | No dice si es correo, panel o ambos | Correo y contador en el panel |
| H-022-04 | FRO | Contenido del correo | Datos de más por correo | Solo código, estado, fecha estimada y enlace |
| H-022-05 | FRO | Entorno de pruebas | Correos a clientes reales | Buzón de pruebas en entornos que no son producción |
| H-022-06 | AMB | "Cada cambio de estado" | No dice si incluye la cancelación automática | Todos los cambios, incluida la automática |

| # | Para | Pregunta | Supuesto propuesto |
|---|---|---|---|
| Q-022-1 | PO | ¿Qué dice el correo? | Asunto "Tu pedido BLZ-… ahora está: <estado>" y un enlace al pedido |
| Q-022-2 | PO | ¿La administradora recibe un correo por cada pago? | Sí |
| Q-022-3 | TL | ¿Cómo se reintenta? | 3 reintentos con espera creciente; el fallo queda registrado |
| Q-022-4 | TL | ¿Cómo se evitan duplicados? | Clave única por evento y destinatario |

### HU-023: Panel de pedidos

**INVEST:** I 3 · N 4 · V 5 · E 4 · S 4 · T 3

- **Estimable (4):** Estimable; faltan reglas de filtros y paginación.
- **Testeable (3):** No hay oráculo para rangos de fechas ni para la relación entre resumen y listado.

| ID hallazgo | Categoría | Criterio original afectado | Riesgo en producción / impacto | Regla o RF omitido |
|---|---|---|---|---|
| H-023-01 | AMB | "Rango de fechas" | No dice qué fecha se filtra ni si incluye el último día | Fecha de confirmación; ambos extremos incluidos; hora de Lima |
| H-023-02 | AMB | "Filtro por cliente" | No dice si es exacto o parcial | Parcial por nombre o correo, sin distinguir mayúsculas |
| H-023-03 | FRO | Fecha de inicio posterior a la de fin | Error 500 | `422 RANGO_INVALIDO` |
| H-023-04 | ALT | Sin resultados | Pantalla vacía | "No hay pedidos con estos filtros" |
| H-023-05 | AMB | Resumen y listado | Cifras que no cuadran | El resumen cuenta todos los pedidos, sin filtros |
| H-023-06 | CON | Muchos pedidos | Panel lento | 20 por página; respuesta ≤ 3 s (RNF-008) |

| # | Para | Pregunta | Supuesto propuesto |
|---|---|---|---|
| Q-023-1 | PO | ¿El resumen cambia con los filtros? | No; muestra todos los pedidos |
| Q-023-2 | PO | ¿En qué orden se listan? | Más reciente primero |
| Q-023-3 | TL | ¿Cómo se pagina? | 20 por página |
| Q-023-4 | TL | ¿Qué responde un rango inválido? | `422 RANGO_INVALIDO` |

### HU-024: Zonas de delivery

**INVEST:** I 3 · N 4 · V 5 · E 4 · S 5 · T 3

- **Estimable (4):** Estimable; faltan límites del costo y la lista de distritos.
- **Testeable (3):** No hay oráculo para un distrito repetido ni para desactivar una zona.

| ID hallazgo | Categoría | Criterio original afectado | Riesgo en producción / impacto | Regla o RF omitido |
|---|---|---|---|---|
| H-024-01 | FRO | Costo | Costos negativos o absurdos | De S/ 0.00 a S/ 100.00 con 2 decimales |
| H-024-02 | FRO | "Un distrito pertenece a una sola zona" | Costo ambiguo | `409 DISTRITO_EN_OTRA_ZONA` |
| H-024-03 | ALT | Desactivar una zona | No dice qué pasa con pedidos abiertos | Los confirmados se conservan; los nuevos no pueden elegir esos distritos |
| H-024-04 | AMB | Nombre de zona | Zonas repetidas | Único, de 3 a 40 caracteres |
| H-024-05 | CON | Se edita un costo mientras un cliente confirma | Cobro distinto | Se congela al confirmar (RN-010) |
| H-024-06 | FRO | Distritos inexistentes | Coberturas falsas | Lista cerrada de distritos de Lima Metropolitana |

| # | Para | Pregunta | Supuesto propuesto |
|---|---|---|---|
| Q-024-1 | PO | ¿Qué distritos y costos tiene cada zona? | La propuesta de las historias refinadas |
| Q-024-2 | PO | ¿Puede haber una zona sin costo? | Sí |
| Q-024-3 | TL | ¿Qué responde un distrito repetido? | `409 DISTRITO_EN_OTRA_ZONA` |
| Q-024-4 | TL | ¿Cómo se congela el costo? | Se copia al pedido al confirmar |

---

## 4. Paso 4 — Historias mejoradas

Las 24 historias reescritas están en `04_historias_usuario_refinadas.md` (v2.0). Cada una trae:

1. Narrativa refinada (Como / Quiero / Para).
2. Reglas de negocio con límites exactos, códigos de respuesta y trazabilidad a RF, RN y RNF.
3. Criterios de aceptación en Gherkin: camino feliz, `Scenario Outline` con valores límite, flujo negativo con oráculo exacto y concurrencia o idempotencia.
4. Los IDs de los hallazgos que resuelve.

Los hallazgos se resuelven con las decisiones D-01 a D-30 (sección 1 de ese documento), todas marcadas `[SUPUESTO]` hasta la confirmación del Quality Gate 1.

---

## 5. Observaciones sobre la lista de requerimientos

| ID | Observación | Tratamiento |
|---|---|---|
| OR-01 | RF-001.06, RF-002.05 y RF-004.03 son P1 y no tienen historia en el backlog. | Crear sus historias cuando entren a una versión |
| OR-02 | La decisión pendiente 1 (dinero de un pedido cancelado) afecta HU-014 y HU-018. | Resuelta con D-24 (marca de reembolso) |
| OR-03 | Las decisiones pendientes 2, 3 y 4 (efectivo contra entrega, número de observaciones, feriados). | Resueltas con D-27, D-28 y D-23 |
| OR-04 | La decisión pendiente 5 (retención de diseños de pedidos entregados) no afecta al MVP. | Sigue abierta |
| OR-05 | RN-001 ("variantes aptas") no es verificable sin una lista cerrada. | Resuelta con D-12 y la tabla 5.1 |
| OR-06 | El caso de negocio no define qué pasa con pedidos que nunca se pagan. | Resuelta con D-14 (cancelación a las 48 h) |

---

## 6. Quality Gate 1

La auditoría se detiene aquí. Antes de diseñar los casos de prueba (Fase 2), la dueña del negocio confirma o corrige las decisiones de negocio que más afectan las pruebas:

| # | Decisión | Propuesta `[SUPUESTO]` |
|---|---|---|
| 1 | Precios base | Tabla 5.1 de las historias refinadas (polo S/ 35.00, taza blanca S/ 22.00, etc.) |
| 2 | Descuento por volumen | 10 % de 12 a 49 unidades por línea; 15 % de 50 a 200 |
| 3 | Adelanto | 50 % del total si el pedido suma 12 unidades o más; el cliente puede pagar todo |
| 4 | Delivery | 3 zonas de S/ 10.00, S/ 15.00 y S/ 20.00 (tabla 5.2); gratis desde S/ 250.00 de subtotal |
| 5 | Plazo de producción | 3 días hábiles (5 desde 50 unidades), de lunes a sábado, sin considerar feriados |
| 6 | Pedido sin pago | Se cancela solo a las 48 h y devuelve el stock |
| 7 | Dinero de pedidos cancelados | Se devuelve fuera del sistema; el pedido queda con "Reembolso pendiente" |
| 8 | Observaciones del diseño | Máximo 3; después solo aprobar o rechazar |
| 9 | Diseño obligatorio | No se aceptan pedidos solo con texto |
| 10 | Archivo de diseño | PNG, JPG o PDF de hasta 10 MB; imágenes de al menos 1500 px en el lado mayor |

Las decisiones técnicas (códigos de respuesta, idempotencia, transacciones, reintentos) se toman tal como están propuestas.

**Resultado del Quality Gate 1 (19/12/2026):** la dueña del negocio aprobó las 10 decisiones sin cambios. Las historias refinadas pasan a la versión 2.0 aprobada.
