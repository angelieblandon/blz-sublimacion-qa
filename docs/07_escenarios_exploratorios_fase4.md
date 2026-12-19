# Fase 4 — Escenarios exploratorios (SBTM)

**Proyecto:** BLZ Sublimación — MVP
**Fecha:** 19 de diciembre de 2026
**Entradas:** riesgos P1 y P2 de `06_estrategia_rbt_fase3.md` y sus edge cases críticos.
**Método:** *Session-Based Test Management*: sesiones con tiempo fijo, una misión por sesión, hoja de sesión y debrief.

---

## 1. Reglas

| Tema | Definición |
|---|---|
| Riesgos cubiertos | Los 8 riesgos P1 y P2: R-01 a R-08 |
| Sesiones | 8 sesiones de 90 min (12 h, el presupuesto de la Fase 3) |
| Reparto | Preparación 15 min, pruebas 60 min, investigación y reporte de defectos 15 min |
| Debrief | 15 min por sesión con quien lidera QA |
| Fin de sesión | Se acaba el tiempo o se cumple la misión; un hallazgo grave detiene la sesión |
| Salidas | Defectos con severidad, casos nuevos para la Fase 2 y preguntas para la dueña |
| Relación con la Fase 2 | Las sesiones no reemplazan los casos: buscan lo que ellos no previeron |

## 2. Personas de prueba

| Persona | Cuenta | Comportamiento |
|---|---|---|
| Rosa, clienta apurada | rosa.diaz@correo.test | Pide desde el celular con la red inestable, hace doble clic y deja pestañas abiertas. |
| Jorge, comprador corporativo | cuenta nueva | Pide 150 tomatodos y 60 polos con el logo de su empresa; paga adelanto y saldo; compara cada céntimo con su orden de compra. |
| Carlos, cliente malicioso | carlos.quispe@correo.test | Cambia números en la URL, edita peticiones, sube archivos falsos y reutiliza comprobantes. |
| Lucía, clienta nueva | lucia.ramos@correo.test | Es su primera compra: se equivoca en formularios, olvida su contraseña y lee cada mensaje. |
| La dueña multitarea | admin@blzsublimacion.test | Valida pagos y revisa diseños desde dos pestañas mientras atiende el taller; a veces se equivoca de pedido. |

---

## 3. Cartas de prueba

| Carta | Riesgo | Nivel | R | Persona | Tiempo | Misión |
|---|---|---|---|---|---|---|
| CH-01 | R-01 Cálculo de precios, descuentos y totales | P1 | 20 | Jorge | 90 min | Explorar la cotización, el carrito y el delivery con cantidades y montos en las fronteras, para descubrir cobros incorrectos. |
| CH-02 | R-02 Pagos, adelantos, saldos y comprobantes | P1 | 20 | Carlos | 90 min | Explorar el registro y la validación de pagos, adelantos y saldos, para descubrir formas de producir o entregar sin cobrar. |
| CH-03 | R-04 Flujo de estados del pedido | P1 | 16 | La dueña multitarea | 90 min | Explorar el ciclo del pedido con acciones cruzadas entre la dueña y el cliente, para descubrir pedidos que saltan, repiten o pierden estados. |
| CH-04 | R-05 Confirmación del pedido y stock | P1 | 16 | Rosa | 90 min | Explorar la confirmación de pedidos con stock escaso, reintentos y cortes de red, para descubrir pedidos duplicados o ventas sin insumos. |
| CH-05 | R-03 Privacidad y control de acceso | P1 | 15 | Carlos | 90 min | Explorar todo lo que un cliente puede alcanzar de otro cliente o del panel, para descubrir fugas de datos personales. |
| CH-06 | R-06 Cuentas, sesión y contraseñas | P2 | 12 | Lucía | 90 min | Explorar el registro, el inicio de sesión y la recuperación de contraseña como clienta nueva, para descubrir cuentas duplicadas, bloqueos injustos o mensajes que revelan datos. |
| CH-07 | R-07 Archivos de diseño | P2 | 12 | Carlos | 90 min | Explorar la carga de diseños con archivos raros y hostiles, para descubrir archivos peligrosos aceptados o diseños inservibles. |
| CH-08 | R-08 Catálogo, precios y zonas administrados | P2 | 12 | La dueña multitarea | 90 min | Explorar la gestión de catálogo, precios y zonas con pedidos en curso, para descubrir cambios que alteran pedidos ya confirmados. |

### CH-01 — Cálculo de precios, descuentos y totales (P1, R = 20)

**Misión:** Explorar la cotización, el carrito y el delivery con cantidades y montos en las fronteras, para descubrir cobros incorrectos.

**Persona:** Jorge | **Tiempo:** 90 min

**Qué probar:**
- Cantidades 11, 12, 49, 50, 199 y 200 en distintos productos y en varias líneas
- Combinar líneas con y sin descuento hasta rozar S/ 250.00 de subtotal
- Cambiar de distrito, de zona y de recojo a delivery antes de confirmar
- Comparar unitario, descuento, delivery, adelanto y saldo con un cálculo manual
- Cambiar cantidades en el carrito y volver a la cotización

**Datos:** Catálogo de la tabla 5.1; zonas de la tabla 5.2; Jorge con cuenta nueva.

**Oráculos:** Cada monto coincide con la tabla 5.3 y con un cálculo manual; ningún total cambia entre carrito, confirmación y detalle del pedido.

**Edge cases de la Fase 3:** Cantidades 11/12 y 49/50; 0, 200 y 201; subtotal S/ 249.99 y S/ 250.00; redondeo de 9.045; 49 y 50 unidades para el plazo; precio manipulado desde el navegador.

**Casos relacionados:** TC-072 a 090, TC-102 a 108

### CH-02 — Pagos, adelantos, saldos y comprobantes (P1, R = 20)

**Misión:** Explorar el registro y la validación de pagos, adelantos y saldos, para descubrir formas de producir o entregar sin cobrar.

**Persona:** Carlos | **Tiempo:** 90 min

**Qué probar:**
- Reutilizar un número de operación en otro pedido, con otro medio y después de un rechazo
- Registrar pagos en estados no permitidos y desde dos pestañas
- Pagar adelanto con 11 unidades editando la petición
- Pedir la entrega mientras el saldo está por validar
- Subir comprobantes de otros formatos o de 5 MB + 1 byte

**Datos:** Pedidos de Rosa y Carlos en cada estado; comprobantes de la sección 3 de la Fase 2.

**Oráculos:** Ningún pedido llega a En producción sin pago validado ni a Entregado sin saldo validado; ningún número de operación vale dos veces.

**Edge cases de la Fase 3:** Adelanto con 11 y 12 unidades; operación de 5, 6, 20 y 21 caracteres; comprobante de 5 242 880 y 5 242 881 bytes; operación repetida; entrega con saldo por validar.

**Casos relacionados:** TC-118 a 141, TC-192

### CH-03 — Flujo de estados del pedido (P1, R = 16)

**Misión:** Explorar el ciclo del pedido con acciones cruzadas entre la dueña y el cliente, para descubrir pedidos que saltan, repiten o pierden estados.

**Persona:** La dueña multitarea | **Tiempo:** 90 min

**Qué probar:**
- Observar 3 veces y luego intentar una 4.ª
- Aprobar mientras el cliente cancela o reenvía
- Avanzar con doble clic y desde dos pestañas
- Rechazar un diseño de un pedido pagado y revisar el reembolso
- Revisar que cada paso deje su evento en el historial

**Datos:** Pedidos en cada estado de la tabla 4.1; versiones de diseño 1 y 2.

**Oráculos:** Solo existen las transiciones de la tabla 4.1; cada acción deja un único evento; ningún pedido cancelado avanza.

**Edge cases de la Fase 3:** Cancelar en cada estado; 3 y 4 observaciones; comentario de 9, 10, 500 y 501 caracteres; avance doble; reenvío sin cambios.

**Casos relacionados:** TC-109 a 117, TC-142 a 164, TC-191, TC-198

### CH-04 — Confirmación del pedido y stock (P1, R = 16)

**Misión:** Explorar la confirmación de pedidos con stock escaso, reintentos y cortes de red, para descubrir pedidos duplicados o ventas sin insumos.

**Persona:** Rosa | **Tiempo:** 90 min

**Qué probar:**
- Confirmar con doble clic y con la red cortada
- Competir por las últimas unidades con otra cuenta
- Dejar un pedido sin pagar 48 h y revisar el stock
- Confirmar a las 23:59:59 del 31/12 y a las 00:00:00 del 01/01
- Confirmar con una línea que se desactivó en otra pestaña

**Datos:** Insumos con stock 3, 9, 10 y 11; reloj controlable.

**Oráculos:** Un pedido por intento; el stock nunca es negativo; los códigos no se repiten y reinician cada año.

**Edge cases de la Fase 3:** Doble clic con la misma clave; últimas unidades pedidas a la vez; stock 10 y 9 frente al mínimo; cambio de año a las 00:00:00 de Lima; 48 h sin pago.

**Casos relacionados:** TC-049 a 054, TC-091 a 101, TC-193

### CH-05 — Privacidad y control de acceso (P1, R = 15)

**Misión:** Explorar todo lo que un cliente puede alcanzar de otro cliente o del panel, para descubrir fugas de datos personales.

**Persona:** Carlos | **Tiempo:** 90 min

**Qué probar:**
- Cambiar el código del pedido en la URL y en la API
- Pedir el comprobante y el diseño de otro cliente
- Reusar un enlace de descarga vencido o compartido
- Llamar a las operaciones del panel con su sesión
- Inyectar texto en búsquedas y filtros

**Datos:** Pedidos de Rosa; enlaces firmados; Carlos con sesión.

**Oráculos:** Todo recurso ajeno responde 404 igual que uno inexistente; el panel responde 403; ningún archivo se descarga sin enlace vigente.

**Edge cases de la Fase 3:** Pedido ajeno (404 igual que inexistente); cliente en el panel (403); enlace a los 5:01 min; inyección SQL y CSRF.

**Casos relacionados:** TC-027 a 035, TC-165 a 170, TC-195 a 196

### CH-06 — Cuentas, sesión y contraseñas (P2, R = 12)

**Misión:** Explorar el registro, el inicio de sesión y la recuperación de contraseña como clienta nueva, para descubrir cuentas duplicadas, bloqueos injustos o mensajes que revelan datos.

**Persona:** Lucía | **Tiempo:** 90 min

**Qué probar:**
- Registrarse con mayúsculas, espacios y datos al límite
- Equivocarse de contraseña 4, 5 y 6 veces
- Recuperar la contraseña estando bloqueada
- Pedir dos enlaces y usar el primero
- Dejar la sesión quieta 30 min

**Datos:** Lucía sin cuenta; Rosa existente; reloj controlable.

**Oráculos:** Los mensajes no revelan si un correo existe; el bloqueo dura exactamente 15 min; ningún enlace sirve dos veces.

**Edge cases de la Fase 3:** Intentos 4, 5 y 6; 14:59 y 15:00 min; 29:59 y 30:00 min; contraseña de 7, 8, 64 y 65 caracteres; enlace a los 29:59 y 30:00.

**Casos relacionados:** TC-001 a 026, TC-194, TC-197

### CH-07 — Archivos de diseño (P2, R = 12)

**Misión:** Explorar la carga de diseños con archivos raros y hostiles, para descubrir archivos peligrosos aceptados o diseños inservibles.

**Persona:** Carlos | **Tiempo:** 90 min

**Qué probar:**
- Ejecutable renombrado, ZIP renombrado como PDF, PNG corrupto
- Imágenes de 1499 y 1500 px, muy alargadas y con transparencia
- PDF de exactamente 10 MB y 10 MB + 1 byte
- Texto con emoji, HTML y 31 caracteres
- Reemplazar el archivo varias veces seguidas

**Datos:** Archivos de la sección 3 de la Fase 2 y variantes creadas en la sesión.

**Oráculos:** Ningún archivo peligroso queda guardado; cada rechazo trae su código; la línea siempre queda con el último archivo válido.

**Edge cases de la Fase 3:** Ejecutable renombrado; 0 bytes; 10 485 760 y 10 485 761 bytes; 1499 y 1500 px; texto de 30 y 31 caracteres y con emoji.

**Casos relacionados:** TC-055 a 065

### CH-08 — Catálogo, precios y zonas administrados (P2, R = 12)

**Misión:** Explorar la gestión de catálogo, precios y zonas con pedidos en curso, para descubrir cambios que alteran pedidos ya confirmados.

**Persona:** La dueña multitarea | **Tiempo:** 90 min

**Qué probar:**
- Cambiar precios y costos mientras un cliente confirma
- Crear variantes no sublimables y repetidas
- Desactivar productos y zonas con carritos abiertos
- Mover un distrito de zona
- Precios y costos en las fronteras

**Datos:** Catálogo y zonas de referencia; Rosa con carrito abierto.

**Oráculos:** Los pedidos confirmados nunca cambian de precio ni de costo; el catálogo solo ofrece variantes sublimables.

**Edge cases de la Fase 3:** Precio 0.00, 0.01, 9 999.99 y 10 000.00; variante no sublimable; costo -0.01 y 100.01; distrito en dos zonas; cambio de precio mientras un cliente confirma.

**Casos relacionados:** TC-036 a 048, TC-184 a 190

---

## 4. Matriz SFDPOT

S = estructura, F = función, D = datos, P = plataforma, O = operaciones, T = tiempo. Cada celda es lo que se explora en esa dimensión.

| Carta | S | F | D | P | O | T |
|---|---|---|---|---|---|---|
| CH-01 | Línea, carrito, pedido y pago | Cotizar, sumar, aplicar descuento y delivery | Cantidades, precios, céntimos y distritos | Celular y computadora | Cambios en el carrito antes de confirmar | Fecha estimada en sábado, domingo y fin de año |
| CH-02 | Pago, comprobante, pedido | Registrar, validar, rechazar, pagar saldo | Números de operación, montos, archivos | API directa y navegador | Validaciones y cancelaciones simultáneas | 48 h de espera y reinicio tras un rechazo |
| CH-03 | Pedido, diseño, eventos | Aprobar, observar, rechazar, cancelar, avanzar | Comentarios, versiones, motivos | Dos pestañas y celular | Acciones casi simultáneas | Orden de los eventos en el historial |
| CH-04 | Pedido, líneas, stock, código | Confirmar, reintentar, cancelar automáticamente | Claves de idempotencia, cantidades | Red inestable | Confirmaciones simultáneas | Cambio de año y 48 h |
| CH-05 | Pedidos, pagos, archivos, panel | Consultar, descargar, filtrar | Códigos, enlaces firmados, textos | Navegador y API directa | Dos sesiones de clientes distintos | Enlaces de 5 min |
| CH-06 | Cuenta, sesión, enlace | Registrarse, entrar, salir, recuperar | Correos, contraseñas, celulares | Celular y computadora | Varios dispositivos | 15 min, 30 min y 30 min de enlace |
| CH-07 | Archivo, diseño, línea | Subir, reemplazar, previsualizar | Formato, tamaño, resolución, texto | Navegador y API | Cargas seguidas o interrumpidas | Tiempo de carga y de vista previa |
| CH-08 | Producto, variante, zona | Crear, editar, desactivar | Precios, costos, distritos | Panel en computadora | Cambios con pedidos en curso | Instante de la confirmación |

---

## 5. Hoja de sesión SBTM

```text
HOJA DE SESIÓN SBTM

Carta: CH-__   Riesgo: R-__   Nivel: P_
Tester: ______________   Fecha: ____-__-__
Inicio / Fin: __:__ / __:__   Duración real: ___ min
Versión y entorno: ______________________
Persona usada: __________________

MISIÓN
  (copiar de la carta)

REPARTO DEL TIEMPO
  Preparación ___ %   Pruebas ___ %   Defectos ___ %   Fuera de la misión ___ %

ÁREAS PROBADAS
  [ ] S  [ ] F  [ ] D  [ ] P  [ ] O  [ ] T

NOTAS (qué hice y qué observé, en orden)

DEFECTOS
  ID | Resumen | Severidad | Evidencia

IMPEDIMENTOS

OPORTUNIDADES (casos nuevos, pruebas por automatizar)

PREGUNTAS PARA LA DUEÑA DEL NEGOCIO

COBERTURA DE LA CARTA: ___ %   ¿Misión cumplida? [ ] Sí [ ] Parcial [ ] No

DEBRIEF: decisiones y siguientes pasos
```

### 5.1 Registro de sesiones

| Sesión | Carta | Riesgo | Tester | Fecha | Duración | Defectos | Estado |
|---|---|---|---|---|---|---|---|
| S-01 | CH-01 | R-01 | | | 90 min | | Planificada |
| S-02 | CH-02 | R-02 | | | 90 min | | Planificada |
| S-03 | CH-03 | R-04 | | | 90 min | | Planificada |
| S-04 | CH-04 | R-05 | | | 90 min | | Planificada |
| S-05 | CH-05 | R-03 | | | 90 min | | Planificada |
| S-06 | CH-06 | R-06 | | | 90 min | | Planificada |
| S-07 | CH-07 | R-07 | | | 90 min | | Planificada |
| S-08 | CH-08 | R-08 | | | 90 min | | Planificada |

> Las sesiones quedan **definidas**, como pide el proyecto final. Su ejecución la hace una persona explorando el sistema con criterio propio.
