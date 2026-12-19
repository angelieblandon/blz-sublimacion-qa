# Fase 3 — Estrategia de pruebas basada en riesgos (RBT)

**Proyecto:** BLZ Sublimación — MVP
**Fecha:** 19 de diciembre de 2026
**Entradas:** `05_casos_de_prueba_fase2.md` (203 casos), `04_historias_usuario_refinadas.md` y los hallazgos críticos de `03_auditoria_historias_fase1.md`.
**Modelo:** `R = I × P`, con impacto (I) y probabilidad (P) de 1 a 5.

---

## 1. Supuestos

| ID | Supuesto |
|---|---|
| A-01 | Presupuesto de **80 horas** de QA para el MVP `[SUPUESTO]`; si cambia, las horas se reescalan en proporción. |
| A-02 | Impacto y probabilidad los asigna QA con la especificación aprobada; se revisan con la dueña del negocio. |
| A-03 | El sistema bajo prueba es un entorno simulado con reloj controlable, buzón de correo de pruebas y fallos inyectables. Los casos no simulables no reducen el riesgo hasta verificarse en producción. |

## 2. Escalas

| Valor | Impacto (I) | Probabilidad (P) |
|---|---|---|
| 5 | Pérdida de dinero, datos personales expuestos o sistema comprometido | Muchas reglas que interactúan, con tiempo o concurrencia |
| 4 | Función central inutilizable o pedido que no se puede fabricar | Reglas de tiempo o concurrencia, o varias reglas juntas |
| 3 | Función secundaria afectada, con alternativa | Reglas moderadas con algún caso límite |
| 2 | Molestia; el negocio sigue operando | Comportamiento estándar con pocas reglas |
| 1 | Cosmético | Trivial |

| Nivel | Puntaje R | Significado | Profundidad |
|---|---|---|---|
| P1 | 15 a 25 | Crítico | Todos los casos, exploratorio y regresión en cada cambio |
| P2 | 10 a 14 | Alto | Todos los casos, exploratorio y regresión antes de publicar |
| P3 | 5 a 9 | Medio | Todos los casos y regresión antes de publicar |
| P4 | 1 a 4 | Bajo | Casos básicos |

---

## 3. Matriz de riesgos

| Riesgo | Área | Historias | I | P | R | Nivel | Casos | Horas |
|---|---|---|---|---|---|---|---|---|
| R-01 | Cálculo de precios, descuentos y totales | HU-010, HU-011, HU-013 | 5 | 4 | **20** | P1 Crítico | 26 | 7 |
| R-02 | Pagos, adelantos, saldos y comprobantes | HU-015, HU-016, HU-017 | 5 | 4 | **20** | P1 Crítico | 25 | 7.5 |
| R-04 | Flujo de estados del pedido | HU-014, HU-018, HU-019, HU-020 | 4 | 4 | **16** | P1 Crítico | 34 | 7.5 |
| R-05 | Confirmación del pedido y stock | HU-012, HU-007 | 4 | 4 | **16** | P1 Crítico | 18 | 5 |
| R-03 | Privacidad y control de acceso | HU-004, HU-021 | 5 | 3 | **15** | P1 Crítico | 17 | 4.5 |
| R-06 | Cuentas, sesión y contraseñas | HU-001, HU-002, HU-003 | 4 | 3 | **12** | P2 Alto | 28 | 5 |
| R-07 | Archivos de diseño | HU-008 | 4 | 3 | **12** | P2 Alto | 11 | 2.5 |
| R-08 | Catálogo, precios y zonas administrados | HU-005, HU-006, HU-024 | 4 | 3 | **12** | P2 Alto | 20 | 4 |
| R-09 | Avisos por correo | HU-022 | 3 | 3 | **9** | P3 Medio | 6 | 1.5 |
| R-12 | Operación y requisitos no funcionales | Transversal | 4 | 2 | **8** | P3 Medio | 5 | 1.5 |
| R-10 | Panel de pedidos | HU-023 | 3 | 2 | **6** | P3 Medio | 7 | 1 |
| R-11 | Vista previa | HU-009 | 2 | 3 | **6** | P3 Medio | 6 | 1 |
| | **Total** | 24 | | | | | **203** | **48** |

### 3.1 Justificación por riesgo

**R-01 — Cálculo de precios, descuentos y totales** (R = 20, P1)
- Impacto 5: Un error de céntimos o de descuento se repite en cada venta: pérdida de dinero o reclamos del cliente.
- Probabilidad 4: Tres umbrales de descuento, redondeo mitad hacia arriba, delivery gratis desde S/ 250.00 y fecha en días hábiles.
- Edge cases críticos: Cantidades 11/12 y 49/50; 0, 200 y 201; subtotal S/ 249.99 y S/ 250.00; redondeo de 9.045; 49 y 50 unidades para el plazo; precio manipulado desde el navegador.
- Enfoque: Valores límite y cálculo en el servidor; comparación contra la tabla 5.3.
- Casos (26): TC-072 a 090, TC-102 a 108

**R-02 — Pagos, adelantos, saldos y comprobantes** (R = 20, P1)
- Impacto 5: Producir o entregar sin cobrar, o aceptar un comprobante usado en otro pedido, es pérdida directa.
- Probabilidad 4: Tipos de pago (total, adelanto, saldo), validación manual, estados cruzados y doble clic.
- Edge cases críticos: Adelanto con 11 y 12 unidades; operación de 5, 6, 20 y 21 caracteres; comprobante de 5 242 880 y 5 242 881 bytes; operación repetida; entrega con saldo por validar.
- Enfoque: Valores límite, tabla de estados y concurrencia; flujos de extremo a extremo.
- Casos (25): TC-118 a 141, TC-192

**R-04 — Flujo de estados del pedido** (R = 16, P1)
- Impacto 4: Un pedido que salta estados se produce sin diseño aprobado o se cancela ya producido.
- Probabilidad 4: Ocho estados, tres actores y acciones casi simultáneas sobre el mismo pedido.
- Edge cases críticos: Cancelar en cada estado; 3 y 4 observaciones; comentario de 9, 10, 500 y 501 caracteres; avance doble; reenvío sin cambios.
- Enfoque: Transición de estados completa, concurrencia por versión y flujos de extremo a extremo.
- Casos (34): TC-109 a 117, TC-142 a 164, TC-191, TC-198

**R-05 — Confirmación del pedido y stock** (R = 16, P1)
- Impacto 4: Pedidos duplicados o venta sin insumos generan pedidos que no se pueden fabricar.
- Probabilidad 4: Transacción con stock, idempotencia, correlativo anual y cancelación automática a las 48 h.
- Edge cases críticos: Doble clic con la misma clave; últimas unidades pedidas a la vez; stock 10 y 9 frente al mínimo; cambio de año a las 00:00:00 de Lima; 48 h sin pago.
- Enfoque: Concurrencia, valores límite y reloj controlable.
- Casos (18): TC-049 a 054, TC-091 a 101, TC-193

**R-03 — Privacidad y control de acceso** (R = 15, P1)
- Impacto 5: Que un cliente vea el pedido, el diseño o el comprobante de otro expone datos personales (Ley N.º 29733) y la confianza del negocio.
- Probabilidad 3: Varias rutas (pedidos, pagos, archivos, panel) y enlaces de descarga con vencimiento.
- Edge cases críticos: Pedido ajeno (404 igual que inexistente); cliente en el panel (403); enlace a los 5:01 min; inyección SQL y CSRF.
- Enfoque: Tablas de decisión de rol y dueño; casos de seguridad en cada recurso.
- Casos (17): TC-027 a 035, TC-165 a 170, TC-195 a 196

**R-06 — Cuentas, sesión y contraseñas** (R = 12, P2)
- Impacto 4: Una cuenta tomada permite ver pedidos y datos de un cliente.
- Probabilidad 3: Reglas de tiempo (15 min, 30 min, 30 min de enlace) y mensajes que no deben revelar cuentas.
- Edge cases críticos: Intentos 4, 5 y 6; 14:59 y 15:00 min; 29:59 y 30:00 min; contraseña de 7, 8, 64 y 65 caracteres; enlace a los 29:59 y 30:00.
- Enfoque: Valores límite con reloj controlable; casos de seguridad.
- Casos (28): TC-001 a 026, TC-194, TC-197

**R-07 — Archivos de diseño** (R = 12, P2)
- Impacto 4: Un archivo malicioso compromete el sistema; un diseño inservible genera reimpresiones y merma.
- Probabilidad 3: Validación del contenido real, tamaño y resolución.
- Edge cases críticos: Ejecutable renombrado; 0 bytes; 10 485 760 y 10 485 761 bytes; 1499 y 1500 px; texto de 30 y 31 caracteres y con emoji.
- Enfoque: Valores límite y adivinanza de errores con archivos preparados.
- Casos (11): TC-055 a 065

**R-08 — Catálogo, precios y zonas administrados** (R = 12, P2)
- Impacto 4: Un precio o un costo de delivery mal registrado se cobra en cada pedido.
- Probabilidad 3: Pocas reglas, pero con efecto sobre pedidos en curso.
- Edge cases críticos: Precio 0.00, 0.01, 9 999.99 y 10 000.00; variante no sublimable; costo -0.01 y 100.01; distrito en dos zonas; cambio de precio mientras un cliente confirma.
- Enfoque: Valores límite y verificación del congelamiento de precios.
- Casos (20): TC-036 a 048, TC-184 a 190

**R-09 — Avisos por correo** (R = 9, P3)
- Impacto 3: Un cliente sin aviso escribe por WhatsApp; un aviso duplicado o con datos de más genera desconfianza.
- Probabilidad 3: Envío en segundo plano, reintentos y proveedor externo.
- Edge cases críticos: Proveedor caído 3 y 4 veces; evento procesado dos veces; correo sin comprobante ni datos de pago.
- Enfoque: Fallos inyectados y revisión del buzón de pruebas.
- Casos (6): TC-171 a 176

**R-12 — Operación y requisitos no funcionales** (R = 8, P3)
- Impacto 4: Lentitud, fallas en celulares o pérdida de datos afectan a todos los clientes.
- Probabilidad 2: Requisitos estándar, varios de ellos no verificables en un entorno simulado.
- Edge cases críticos: 50 usuarios concurrentes con p95 de 3 s; pantallas de 360 px; HTTPS; navegadores; respaldo diario.
- Enfoque: Prueba de carga, pruebas en navegador y verificaciones en producción.
- Casos (5): TC-199 a 203

**R-10 — Panel de pedidos** (R = 6, P3)
- Impacto 3: Un filtro que oculta pedidos hace que la dueña olvide uno.
- Probabilidad 2: Filtros y paginación estándar.
- Edge cases críticos: Rango del 30/11 23:59:59 al 16/12 00:00:00; rango invertido; filtro parcial en mayúsculas; 20 y 25 pedidos.
- Enfoque: Valores límite de fechas y paginación.
- Casos (7): TC-177 a 183

**R-11 — Vista previa** (R = 6, P3)
- Impacto 2: Una vista previa engañosa genera reclamos, pero el diseño igual se revisa antes de producir.
- Probabilidad 3: Escalado proporcional y cambios rápidos en el navegador.
- Edge cases críticos: Imágenes de 1600 × 800, 3000 × 1500 y 1500 × 1500 px; PDF; texto con HTML.
- Enfoque: Pruebas en navegador con capturas.
- Casos (6): TC-066 a 071

---

## 4. Orden de ejecución

La Fase 5 ejecuta de mayor a menor riesgo; dentro de un nivel, primero el riesgo con mayor R.

| Nivel | Riesgos | Casos | API | UI | No simulables |
|---|---|---|---|---|---|
| P1 Crítico | R-01, R-02, R-04, R-05, R-03 | 120 | 119 | 1 | 0 |
| P2 Alto | R-06, R-07, R-08 | 59 | 59 | 0 | 0 |
| P3 Medio | R-09, R-12, R-10, R-11 | 24 | 14 | 7 | 3 |
| P4 Bajo | — | 0 | 0 | 0 | 0 |

El orden caso por caso está en el Anexo A.

---

## 5. Asignación de horas

| Concepto | Horas | Criterio |
|---|---|---|
| Ejecución de casos | 48 | Proporcional a `R × (casos + 10)`; los 10 casos equivalentes cubren la preparación de datos de cada riesgo |
| Pruebas exploratorias (Fase 4) | 12 | 8 sesiones de 90 min sobre los riesgos P1 y P2 |
| Regresión y reprueba de defectos | 12 | 15 % del total |
| Contingencia | 8 | 10 % del total |
| **Total** | **80** | |

---

## 6. Riesgo residual

Regla: tras ejecutar todos los casos, P baja 2 puntos si era 3 o más, y 1 punto si era menor. Si 20 % o más de los casos del riesgo no son simulables, P sube 1 punto. P nunca baja de 1.

| Riesgo | R inicial | P residual | R residual | Estado | No simulables / casos |
|---|---|---|---|---|---|
| R-01 Cálculo de precios, descuentos y totales | 20 | 2 | 10 | Tolerable con monitoreo | 0 / 26 |
| R-02 Pagos, adelantos, saldos y comprobantes | 20 | 2 | 10 | Tolerable con monitoreo | 0 / 25 |
| R-04 Flujo de estados del pedido | 16 | 2 | 8 | Aceptable | 0 / 34 |
| R-05 Confirmación del pedido y stock | 16 | 2 | 8 | Aceptable | 0 / 18 |
| R-03 Privacidad y control de acceso | 15 | 1 | 5 | Aceptable | 0 / 17 |
| R-06 Cuentas, sesión y contraseñas | 12 | 1 | 4 | Aceptable | 0 / 28 |
| R-07 Archivos de diseño | 12 | 1 | 4 | Aceptable | 0 / 11 |
| R-08 Catálogo, precios y zonas administrados | 12 | 1 | 4 | Aceptable | 0 / 20 |
| R-09 Avisos por correo | 9 | 1 | 3 | Aceptable | 0 / 6 |
| R-12 Operación y requisitos no funcionales | 8 | 2 | 8 | Aceptable | 3 / 5 |
| R-10 Panel de pedidos | 6 | 1 | 3 | Aceptable | 0 / 7 |
| R-11 Vista previa | 6 | 1 | 2 | Aceptable | 0 / 6 |

"Aceptable": R residual de 9 o menos; "Tolerable con monitoreo": de 10 a 14; "No aceptable": 15 o más.

---

## 7. Criterios Go / No-Go

**Criterios de entrada:** historias refinadas aprobadas; datos de la sección 3 de la Fase 2 cargados; entorno con reloj controlable, buzón de pruebas y fallos inyectables.

**Criterios de salida para un Go**

| # | Criterio | Umbral |
|---|---|---|
| 1 | Casos P1 aprobados (120) | 100 % de los ejecutables |
| 2 | Casos P2 aprobados (59) | 95 % o más |
| 3 | Casos P3 aprobados (24) | 90 % o más |
| 4 | Defectos abiertos críticos y altos | 0 |
| 5 | Defectos de cálculo de dinero o de acceso a datos de otro cliente, de cualquier severidad | 0 |
| 6 | Defectos medios abiertos | 3 o menos, con alternativa documentada |
| 7 | Escenarios Gherkin con al menos un caso ejecutado | 100 % |
| 8 | Casos no simulables | Cada uno con responsable y fecha de verificación en producción |

**No-Go automático:** un defecto crítico abierto; un total, descuento, adelanto o delivery mal calculado; un cliente que accede a datos de otro; un pedido que llega a En producción sin pago validado.

**Go condicionado:** se cumplen los criterios 1 a 7 y quedan pendientes los casos no simulables (HTTPS, navegadores y respaldo), que se verifican al publicar en producción.

---

## 8. Mensaje ejecutivo

> La tienda web de BLZ Sublimación tiene **203 casos de prueba** que cubren las 24 historias del MVP. Los riesgos más altos son **cobrar mal** (precios, descuentos, delivery, adelantos y saldos) y **producir sin cobrar**, seguidos por la privacidad de los pedidos, el flujo de estados y el stock: son 120 casos de prioridad crítica y se prueban primero. Con 80 horas, esos riesgos bajan a un nivel aceptable o tolerable con monitoreo. Quedan 3 verificaciones que solo se pueden hacer en producción (HTTPS, navegadores y respaldo). La recomendación es **Go** si se cumplen los criterios de la sección 7; cualquier error de cobro o fuga de datos entre clientes es **No-Go**.

---

## Anexo A. Orden de ejecución

| Orden | Caso | HU | Riesgo | Nivel | Ej. |
|---|---|---|---|---|---|
| 1 | TC-072 | HU-010 | R-01 | P1 | API |
| 2 | TC-073 | HU-010 | R-01 | P1 | API |
| 3 | TC-074 | HU-010 | R-01 | P1 | API |
| 4 | TC-075 | HU-010 | R-01 | P1 | API |
| 5 | TC-076 | HU-010 | R-01 | P1 | API |
| 6 | TC-077 | HU-010 | R-01 | P1 | API |
| 7 | TC-078 | HU-010 | R-01 | P1 | API |
| 8 | TC-079 | HU-010 | R-01 | P1 | API |
| 9 | TC-080 | HU-010 | R-01 | P1 | API |
| 10 | TC-081 | HU-010 | R-01 | P1 | API |
| 11 | TC-082 | HU-010 | R-01 | P1 | API |
| 12 | TC-083 | HU-010 | R-01 | P1 | API |
| 13 | TC-084 | HU-011 | R-01 | P1 | API |
| 14 | TC-085 | HU-011 | R-01 | P1 | API |
| 15 | TC-086 | HU-011 | R-01 | P1 | API |
| 16 | TC-087 | HU-011 | R-01 | P1 | API |
| 17 | TC-088 | HU-011 | R-01 | P1 | API |
| 18 | TC-089 | HU-011 | R-01 | P1 | API |
| 19 | TC-090 | HU-011 | R-01 | P1 | API |
| 20 | TC-102 | HU-013 | R-01 | P1 | API |
| 21 | TC-103 | HU-013 | R-01 | P1 | API |
| 22 | TC-104 | HU-013 | R-01 | P1 | API |
| 23 | TC-105 | HU-013 | R-01 | P1 | API |
| 24 | TC-106 | HU-013 | R-01 | P1 | API |
| 25 | TC-107 | HU-013 | R-01 | P1 | API |
| 26 | TC-108 | HU-013 | R-01 | P1 | API |
| 27 | TC-118 | HU-015 | R-02 | P1 | API |
| 28 | TC-119 | HU-015 | R-02 | P1 | API |
| 29 | TC-120 | HU-015 | R-02 | P1 | API |
| 30 | TC-121 | HU-015 | R-02 | P1 | API |
| 31 | TC-122 | HU-015 | R-02 | P1 | API |
| 32 | TC-123 | HU-015 | R-02 | P1 | API |
| 33 | TC-124 | HU-015 | R-02 | P1 | API |
| 34 | TC-125 | HU-015 | R-02 | P1 | API |
| 35 | TC-126 | HU-015 | R-02 | P1 | API |
| 36 | TC-127 | HU-015 | R-02 | P1 | API |
| 37 | TC-128 | HU-016 | R-02 | P1 | API |
| 38 | TC-129 | HU-016 | R-02 | P1 | API |
| 39 | TC-130 | HU-016 | R-02 | P1 | API |
| 40 | TC-131 | HU-016 | R-02 | P1 | API |
| 41 | TC-132 | HU-016 | R-02 | P1 | API |
| 42 | TC-133 | HU-016 | R-02 | P1 | API |
| 43 | TC-134 | HU-016 | R-02 | P1 | API |
| 44 | TC-135 | HU-017 | R-02 | P1 | API |
| 45 | TC-136 | HU-017 | R-02 | P1 | API |
| 46 | TC-137 | HU-017 | R-02 | P1 | API |
| 47 | TC-138 | HU-017 | R-02 | P1 | API |
| 48 | TC-139 | HU-017 | R-02 | P1 | API |
| 49 | TC-140 | HU-017 | R-02 | P1 | API |
| 50 | TC-141 | HU-017 | R-02 | P1 | API |
| 51 | TC-192 | TRANSVERSAL | R-02 | P1 | API |
| 52 | TC-109 | HU-014 | R-04 | P1 | API |
| 53 | TC-110 | HU-014 | R-04 | P1 | API |
| 54 | TC-111 | HU-014 | R-04 | P1 | API |
| 55 | TC-112 | HU-014 | R-04 | P1 | API |
| 56 | TC-113 | HU-014 | R-04 | P1 | API |
| 57 | TC-114 | HU-014 | R-04 | P1 | API |
| 58 | TC-115 | HU-014 | R-04 | P1 | API |
| 59 | TC-116 | HU-014 | R-04 | P1 | API |
| 60 | TC-117 | HU-014 | R-04 | P1 | API |
| 61 | TC-142 | HU-018 | R-04 | P1 | API |
| 62 | TC-143 | HU-018 | R-04 | P1 | API |
| 63 | TC-144 | HU-018 | R-04 | P1 | API |
| 64 | TC-145 | HU-018 | R-04 | P1 | API |
| 65 | TC-146 | HU-018 | R-04 | P1 | API |
| 66 | TC-147 | HU-018 | R-04 | P1 | API |
| 67 | TC-148 | HU-018 | R-04 | P1 | API |
| 68 | TC-149 | HU-018 | R-04 | P1 | API |
| 69 | TC-150 | HU-018 | R-04 | P1 | API |
| 70 | TC-151 | HU-019 | R-04 | P1 | API |
| 71 | TC-152 | HU-019 | R-04 | P1 | API |
| 72 | TC-153 | HU-019 | R-04 | P1 | API |
| 73 | TC-154 | HU-019 | R-04 | P1 | API |
| 74 | TC-155 | HU-019 | R-04 | P1 | API |
| 75 | TC-156 | HU-019 | R-04 | P1 | API |
| 76 | TC-157 | HU-019 | R-04 | P1 | API |
| 77 | TC-158 | HU-020 | R-04 | P1 | API |
| 78 | TC-159 | HU-020 | R-04 | P1 | API |
| 79 | TC-160 | HU-020 | R-04 | P1 | API |
| 80 | TC-161 | HU-020 | R-04 | P1 | API |
| 81 | TC-162 | HU-020 | R-04 | P1 | API |
| 82 | TC-163 | HU-020 | R-04 | P1 | API |
| 83 | TC-164 | HU-020 | R-04 | P1 | API |
| 84 | TC-191 | TRANSVERSAL | R-04 | P1 | API |
| 85 | TC-198 | TRANSVERSAL | R-04 | P1 | API |
| 86 | TC-049 | HU-007 | R-05 | P1 | API |
| 87 | TC-050 | HU-007 | R-05 | P1 | API |
| 88 | TC-051 | HU-007 | R-05 | P1 | API |
| 89 | TC-052 | HU-007 | R-05 | P1 | API |
| 90 | TC-053 | HU-007 | R-05 | P1 | API |
| 91 | TC-054 | HU-007 | R-05 | P1 | API |
| 92 | TC-091 | HU-012 | R-05 | P1 | API |
| 93 | TC-092 | HU-012 | R-05 | P1 | API |
| 94 | TC-093 | HU-012 | R-05 | P1 | API |
| 95 | TC-094 | HU-012 | R-05 | P1 | API |
| 96 | TC-095 | HU-012 | R-05 | P1 | API |
| 97 | TC-096 | HU-012 | R-05 | P1 | API |
| 98 | TC-097 | HU-012 | R-05 | P1 | API |
| 99 | TC-098 | HU-012 | R-05 | P1 | API |
| 100 | TC-099 | HU-012 | R-05 | P1 | API |
| 101 | TC-100 | HU-012 | R-05 | P1 | API |
| 102 | TC-101 | HU-012 | R-05 | P1 | API |
| 103 | TC-193 | TRANSVERSAL | R-05 | P1 | API |
| 104 | TC-027 | HU-004 | R-03 | P1 | API |
| 105 | TC-028 | HU-004 | R-03 | P1 | API |
| 106 | TC-029 | HU-004 | R-03 | P1 | API |
| 107 | TC-030 | HU-004 | R-03 | P1 | API |
| 108 | TC-031 | HU-004 | R-03 | P1 | API |
| 109 | TC-032 | HU-004 | R-03 | P1 | API |
| 110 | TC-033 | HU-004 | R-03 | P1 | API |
| 111 | TC-034 | HU-004 | R-03 | P1 | API |
| 112 | TC-035 | HU-004 | R-03 | P1 | UI |
| 113 | TC-165 | HU-021 | R-03 | P1 | API |
| 114 | TC-166 | HU-021 | R-03 | P1 | API |
| 115 | TC-167 | HU-021 | R-03 | P1 | API |
| 116 | TC-168 | HU-021 | R-03 | P1 | API |
| 117 | TC-169 | HU-021 | R-03 | P1 | API |
| 118 | TC-170 | HU-021 | R-03 | P1 | API |
| 119 | TC-195 | TRANSVERSAL | R-03 | P1 | API |
| 120 | TC-196 | TRANSVERSAL | R-03 | P1 | API |
| 121 | TC-001 | HU-001 | R-06 | P2 | API |
| 122 | TC-002 | HU-001 | R-06 | P2 | API |
| 123 | TC-003 | HU-001 | R-06 | P2 | API |
| 124 | TC-004 | HU-001 | R-06 | P2 | API |
| 125 | TC-005 | HU-001 | R-06 | P2 | API |
| 126 | TC-006 | HU-001 | R-06 | P2 | API |
| 127 | TC-007 | HU-001 | R-06 | P2 | API |
| 128 | TC-008 | HU-001 | R-06 | P2 | API |
| 129 | TC-009 | HU-001 | R-06 | P2 | API |
| 130 | TC-010 | HU-001 | R-06 | P2 | API |
| 131 | TC-011 | HU-001 | R-06 | P2 | API |
| 132 | TC-012 | HU-001 | R-06 | P2 | API |
| 133 | TC-013 | HU-002 | R-06 | P2 | API |
| 134 | TC-014 | HU-002 | R-06 | P2 | API |
| 135 | TC-015 | HU-002 | R-06 | P2 | API |
| 136 | TC-016 | HU-002 | R-06 | P2 | API |
| 137 | TC-017 | HU-002 | R-06 | P2 | API |
| 138 | TC-018 | HU-002 | R-06 | P2 | API |
| 139 | TC-019 | HU-002 | R-06 | P2 | API |
| 140 | TC-020 | HU-002 | R-06 | P2 | API |
| 141 | TC-021 | HU-002 | R-06 | P2 | API |
| 142 | TC-022 | HU-003 | R-06 | P2 | API |
| 143 | TC-023 | HU-003 | R-06 | P2 | API |
| 144 | TC-024 | HU-003 | R-06 | P2 | API |
| 145 | TC-025 | HU-003 | R-06 | P2 | API |
| 146 | TC-026 | HU-003 | R-06 | P2 | API |
| 147 | TC-194 | TRANSVERSAL | R-06 | P2 | API |
| 148 | TC-197 | TRANSVERSAL | R-06 | P2 | API |
| 149 | TC-055 | HU-008 | R-07 | P2 | API |
| 150 | TC-056 | HU-008 | R-07 | P2 | API |
| 151 | TC-057 | HU-008 | R-07 | P2 | API |
| 152 | TC-058 | HU-008 | R-07 | P2 | API |
| 153 | TC-059 | HU-008 | R-07 | P2 | API |
| 154 | TC-060 | HU-008 | R-07 | P2 | API |
| 155 | TC-061 | HU-008 | R-07 | P2 | API |
| 156 | TC-062 | HU-008 | R-07 | P2 | API |
| 157 | TC-063 | HU-008 | R-07 | P2 | API |
| 158 | TC-064 | HU-008 | R-07 | P2 | API |
| 159 | TC-065 | HU-008 | R-07 | P2 | API |
| 160 | TC-036 | HU-005 | R-08 | P2 | API |
| 161 | TC-037 | HU-005 | R-08 | P2 | API |
| 162 | TC-038 | HU-005 | R-08 | P2 | API |
| 163 | TC-039 | HU-005 | R-08 | P2 | API |
| 164 | TC-040 | HU-005 | R-08 | P2 | API |
| 165 | TC-041 | HU-006 | R-08 | P2 | API |
| 166 | TC-042 | HU-006 | R-08 | P2 | API |
| 167 | TC-043 | HU-006 | R-08 | P2 | API |
| 168 | TC-044 | HU-006 | R-08 | P2 | API |
| 169 | TC-045 | HU-006 | R-08 | P2 | API |
| 170 | TC-046 | HU-006 | R-08 | P2 | API |
| 171 | TC-047 | HU-006 | R-08 | P2 | API |
| 172 | TC-048 | HU-006 | R-08 | P2 | API |
| 173 | TC-184 | HU-024 | R-08 | P2 | API |
| 174 | TC-185 | HU-024 | R-08 | P2 | API |
| 175 | TC-186 | HU-024 | R-08 | P2 | API |
| 176 | TC-187 | HU-024 | R-08 | P2 | API |
| 177 | TC-188 | HU-024 | R-08 | P2 | API |
| 178 | TC-189 | HU-024 | R-08 | P2 | API |
| 179 | TC-190 | HU-024 | R-08 | P2 | API |
| 180 | TC-171 | HU-022 | R-09 | P3 | API |
| 181 | TC-172 | HU-022 | R-09 | P3 | API |
| 182 | TC-173 | HU-022 | R-09 | P3 | API |
| 183 | TC-174 | HU-022 | R-09 | P3 | API |
| 184 | TC-175 | HU-022 | R-09 | P3 | API |
| 185 | TC-176 | HU-022 | R-09 | P3 | API |
| 186 | TC-199 | TRANSVERSAL | R-12 | P3 | UI |
| 187 | TC-200 | TRANSVERSAL | R-12 | P3 | API |
| 188 | TC-201 | TRANSVERSAL | R-12 | P3 | NS |
| 189 | TC-202 | TRANSVERSAL | R-12 | P3 | NS |
| 190 | TC-203 | TRANSVERSAL | R-12 | P3 | NS |
| 191 | TC-177 | HU-023 | R-10 | P3 | API |
| 192 | TC-178 | HU-023 | R-10 | P3 | API |
| 193 | TC-179 | HU-023 | R-10 | P3 | API |
| 194 | TC-180 | HU-023 | R-10 | P3 | API |
| 195 | TC-181 | HU-023 | R-10 | P3 | API |
| 196 | TC-182 | HU-023 | R-10 | P3 | API |
| 197 | TC-183 | HU-023 | R-10 | P3 | API |
| 198 | TC-066 | HU-009 | R-11 | P3 | UI |
| 199 | TC-067 | HU-009 | R-11 | P3 | UI |
| 200 | TC-068 | HU-009 | R-11 | P3 | UI |
| 201 | TC-069 | HU-009 | R-11 | P3 | UI |
| 202 | TC-070 | HU-009 | R-11 | P3 | UI |
| 203 | TC-071 | HU-009 | R-11 | P3 | UI |
