# Reporte de ejecución de casos de prueba — BLZ Sublimación

| Campo | Valor |
|---|---|
| Proyecto | Proyecto final — Especialización QA & Testing Engineering con IA (DMC Institute) |
| Autora | Angelie Gissela Blandón Zárate |
| Sistema bajo prueba | MVP simulado de la tienda web BLZ Sublimación (`app/`), construido según `docs/04_historias_usuario_refinadas.md` v2.0 |
| Entorno | Servidor FastAPI + SQLite en modo de prueba (reloj controlable, buzón de correo de pruebas, fallos inyectables); navegador Chromium sin interfaz con Playwright |
| Pruebas automatizadas | `qa/pruebas/` (Python: requests + Playwright); ejecutor `ejecutar.py` |
| Casos | 203 (`docs/05_casos_de_prueba_fase2.md`), ejecutados en el orden de riesgo de `docs/06_estrategia_rbt_fase3.md` |
| Ciclos | Ciclo 1 (ejecución inicial) y ciclo 2 (regresión completa tras corregir) — 19/12/2026 |
| Evidencias | `qa/resultados_qa/evidencias/TC-XXX/evidencia.md` (petición y respuesta de cada paso, verificaciones y capturas); fallos del ciclo 1 en `qa/resultados_qa/ciclo1_fallidos/` |

---

## 1. Resumen ejecutivo

Se ejecutaron los **203 casos** en dos ciclos. En el ciclo 1 se aprobaron 195, fallaron 5 y 3 quedaron bloqueados por no ser simulables. Los 5 fallos se analizaron: **3 se debieron a un defecto real de la web** (DEF-01, vista previa) y **2 a errores de los scripts de prueba** (AUT-01). Tras corregir ambos, el ciclo 2 de regresión completa terminó con **200 casos aprobados (100.0 % de los ejecutables), 0 fallidos y 3 bloqueados**.

| Indicador | Ciclo 1 | Ciclo 2 |
|---|---|---|
| Casos aprobados (PASSED) | 195 | **200** |
| Casos fallidos (FAILED) | 5 | **0** |
| Casos bloqueados (BLOCKED) | 3 | **3** |
| Aprobación sobre casos ejecutables | 97.5 % | **100.0 %** |
| Verificaciones automáticas | 319 | 325 |
| Tiempo de ejecución acumulado | 2.9 min | 2.9 min |

**Defectos:** 1 encontrado (DEF-01, severidad baja), corregido y verificado. **Defectos abiertos: 0.**

**Decisión recomendada: GO CONDICIONADO.** Se cumplen todos los criterios de salida de la Fase 3 para los casos ejecutables. Quedan 3 verificaciones que solo se pueden hacer al publicar en producción (HTTPS, navegadores Safari, Edge y Firefox, y respaldo diario).

---

## 2. Resultados por nivel de riesgo

| Nivel | Casos | Aprobados | Fallidos | Bloqueados | Aprobación (ejecutables) | Criterio de salida | ¿Cumple? |
|---|---|---|---|---|---|---|---|
| P1 | 120 | 120 | 0 | 0 | 100.0 % | 100 % | Sí |
| P2 | 59 | 59 | 0 | 0 | 100.0 % | 95 % o más | Sí |
| P3 | 24 | 21 | 0 | 3 | 100.0 % | 90 % o más | Sí |

Los 3 casos bloqueados pertenecen a R-12 (P3) y no son simulables; se tratan en la sección 6.

| Riesgo | Área | Nivel | Casos | Aprobados ciclo 1 | Aprobados ciclo 2 | Bloqueados |
|---|---|---|---|---|---|---|
| R-01 | Cálculo de precios, descuentos y totales | P1 | 26 | 26 | 26 | 0 |
| R-02 | Pagos, adelantos, saldos y comprobantes | P1 | 25 | 25 | 25 | 0 |
| R-04 | Flujo de estados del pedido | P1 | 34 | 34 | 34 | 0 |
| R-05 | Confirmación del pedido y stock | P1 | 18 | 16 | 18 | 0 |
| R-03 | Privacidad y control de acceso | P1 | 17 | 17 | 17 | 0 |
| R-06 | Cuentas, sesión y contraseñas | P2 | 28 | 28 | 28 | 0 |
| R-07 | Archivos de diseño | P2 | 11 | 11 | 11 | 0 |
| R-08 | Catálogo, precios y zonas administrados | P2 | 20 | 20 | 20 | 0 |
| R-09 | Avisos por correo | P3 | 6 | 6 | 6 | 0 |
| R-12 | Operación y requisitos no funcionales | P3 | 5 | 2 | 2 | 3 |
| R-10 | Panel de pedidos | P3 | 7 | 7 | 7 | 0 |
| R-11 | Vista previa | P3 | 6 | 3 | 6 | 0 |

---

## 3. Resultados por historia de usuario

| HU | Título | Casos | Ciclo 1 (A / F / B) | Ciclo 2 (A / F / B) |
|---|---|---|---|---|
| HU-001 | Registro de cliente | 12 | 12 / 0 / 0 | 12 / 0 / 0 |
| HU-002 | Inicio y cierre de sesión | 9 | 9 / 0 / 0 | 9 / 0 / 0 |
| HU-003 | Recuperación de contraseña | 5 | 5 / 0 / 0 | 5 / 0 / 0 |
| HU-004 | Acceso según rol | 9 | 9 / 0 / 0 | 9 / 0 / 0 |
| HU-005 | Ver catálogo y detalle de producto | 5 | 5 / 0 / 0 | 5 / 0 / 0 |
| HU-006 | Gestionar productos, variantes y precios | 8 | 8 / 0 / 0 | 8 / 0 / 0 |
| HU-007 | Gestionar insumos y stock | 6 | 5 / 1 / 0 | 6 / 0 / 0 |
| HU-008 | Subir diseño y texto personalizado | 11 | 11 / 0 / 0 | 11 / 0 / 0 |
| HU-009 | Vista previa del producto personalizado | 6 | 3 / 3 / 0 | 6 / 0 / 0 |
| HU-010 | Cotizar con descuento por volumen | 12 | 12 / 0 / 0 | 12 / 0 / 0 |
| HU-011 | Carrito de compras | 7 | 7 / 0 / 0 | 7 / 0 / 0 |
| HU-012 | Confirmar pedido | 11 | 11 / 0 / 0 | 11 / 0 / 0 |
| HU-013 | Costo de delivery y fecha estimada | 7 | 7 / 0 / 0 | 7 / 0 / 0 |
| HU-014 | Cancelar pedido | 9 | 9 / 0 / 0 | 9 / 0 / 0 |
| HU-015 | Registrar pago | 10 | 10 / 0 / 0 | 10 / 0 / 0 |
| HU-016 | Validar o rechazar pago | 7 | 7 / 0 / 0 | 7 / 0 / 0 |
| HU-017 | Pagar el saldo | 7 | 7 / 0 / 0 | 7 / 0 / 0 |
| HU-018 | Revisar diseño | 9 | 9 / 0 / 0 | 9 / 0 / 0 |
| HU-019 | Corregir diseño observado | 7 | 7 / 0 / 0 | 7 / 0 / 0 |
| HU-020 | Avance de producción y entrega | 7 | 7 / 0 / 0 | 7 / 0 / 0 |
| HU-021 | Consultar estado e historial del pedido | 6 | 6 / 0 / 0 | 6 / 0 / 0 |
| HU-022 | Avisos por correo | 6 | 6 / 0 / 0 | 6 / 0 / 0 |
| HU-023 | Panel de pedidos | 7 | 7 / 0 / 0 | 7 / 0 / 0 |
| HU-024 | Zonas de delivery | 7 | 7 / 0 / 0 | 7 / 0 / 0 |
| TRANSVERSAL | Flujos de extremo a extremo y requisitos no funcionales | 13 | 9 / 1 / 3 | 10 / 0 / 3 |

---

## 4. Resultados por técnica

| Técnica | Casos | Aprobados (ciclo 2) |
|---|---|---|
| BVA | 89 | 89 |
| EP | 28 | 28 |
| CONC | 20 | 20 |
| SEC | 17 | 17 |
| EG | 16 | 16 |
| TE | 16 | 16 |
| TD | 10 | 10 |
| E2E | 3 | 3 |
| Inspección | 2 | 0 |
| Carga | 1 | 1 |
| Procedimiento | 1 | 0 |

---

## 5. Defectos y fallos del ciclo 1

### DEF-01 — El área de impresión de la vista previa no respeta su tamaño en pantallas de 1280 px

| Campo | Detalle |
|---|---|
| Historia y criterio | HU-009, escenario "Proporción dentro del área" (área de 800 × 400 px) |
| Casos que lo detectaron | TC-067, TC-068 y TC-069 (ciclo 1) |
| Severidad / prioridad | Baja / Media: la vista previa se veía 2 px más angosta y la imagen se escalaba a 798 px en vez de 800 px |
| Resultado esperado | Área de 800 × 400 px; imagen de 1600 × 800 px mostrada a 800 × 400 px |
| Resultado obtenido | Área de 798 × 400 px; imagen a 798 × 399 px |
| Causa | El contenedor de la vista previa tenía 20 px de relleno y la columna izquierda no dejaba espacio para los 800 px del área más su borde; el navegador encogía el área. Además, el alto fijo de 400 px no se ajustaba al encogerse |
| Corrección | Relleno del contenedor a 16 px y alto calculado por proporción (`aspect-ratio`) en vez de fijo (`app/static/estilos.css`, `app/static/app.js`) |
| Verificación | Ciclo 2: TC-066 a TC-071 y TC-199 (pantallas de 360 px) aprobados |
| Estado | **Cerrado** |
| Evidencia | `qa/resultados_qa/ciclo1_fallidos/TC-067` a `TC-069` (fallo) y `qa/resultados_qa/evidencias/TC-067` a `TC-069` (corrección) |

### AUT-01 — Error en dos scripts de prueba (no es un defecto del sistema)

| Campo | Detalle |
|---|---|
| Casos | TC-053 (cancelación automática a las 48 h) y TC-193 (flujo con pago rechazado) |
| Qué pasó | Los scripts adelantaban el reloj 48 h y seguían usando la sesión anterior, que ya había vencido por 30 min de inactividad. El sistema respondió 401 correctamente (D-06) y el script no lo esperaba |
| Corrección | Los scripts vuelven a iniciar sesión después de adelantar el reloj, como lo haría una persona |
| Verificación | Ciclo 2: TC-053 y TC-193 aprobados |
| Lección | El fallo confirmó, sin buscarlo, que la sesión vence por inactividad aun cuando se mueve el reloj del servidor |

---

## 6. Casos bloqueados

| Caso | Requisito | Motivo | Cómo se cierra |
|---|---|---|---|
| TC-201 | RNF-001 HTTPS | El entorno simulado corre en http://localhost, sin certificado | Verificar la redirección a https:// al publicar |
| TC-202 | RNF-010 Navegadores | Solo hay Chromium en el entorno de ejecución | Repetir TC-191 en Safari, Edge y Firefox (equipos reales o una granja de navegadores) |
| TC-203 | RNF-013 Respaldo | No existe un entorno de producción con respaldos programados | Restaurar el respaldo del día anterior antes del lanzamiento |

---

## 7. Rendimiento (TC-200)

50 usuarios simulados durante 120 s, con 200 pedidos sembrados, recorriendo catálogo, cotización y "Mis pedidos". Criterio: p95 ≤ 3 s y 0 errores 5xx.

| Operación | Resultado |
|---|---|
| catalogo | 27748 peticiones; p50 0.066 s; p95 0.085 s |
| cotizar | 27748 peticiones; p50 0.081 s; p95 0.102 s |
| mis pedidos | 27748 peticiones; p50 0.067 s; p95 0.087 s |

> El servidor de prueba corre en la misma máquina que el generador de carga; en producción los tiempos dependerán de la red y del alojamiento.

---

## 8. Evaluación Go / No-Go

| # | Criterio de la Fase 3 | Umbral | Resultado | ¿Cumple? |
|---|---|---|---|---|
| 1 | Casos P1 aprobados | 100 % de los ejecutables | 120 de 120 (100.0 %) | Sí |
| 2 | Casos P2 aprobados | 95 % o más | 59 de 59 (100.0 %) | Sí |
| 3 | Casos P3 aprobados | 90 % o más | 21 de 21 ejecutables (100.0 %); 3 bloqueados | Sí |
| 4 | Defectos abiertos críticos y altos | 0 | 0 | Sí |
| 5 | Defectos de cálculo de dinero o de acceso a datos de otro cliente | 0 | 0 (los 43 casos de R-01 y R-03 aprobados) | Sí |
| 6 | Defectos medios abiertos | 3 o menos | 0 | Sí |
| 7 | Escenarios Gherkin con al menos un caso ejecutado | 100 % | 100 % (190 casos de historias ejecutados) | Sí |
| 8 | Casos no simulables | Con responsable y fecha | Ver sección 6; se cierran al publicar | Pendiente |

**No-Go automático:** no se presentó ninguno (sin defectos críticos, sin errores de cobro, sin acceso a datos de otro cliente, sin pedidos en producción sin pago validado).

**Decisión: GO CONDICIONADO** a cerrar TC-201, TC-202 y TC-203 en el entorno publicado.

---

## 9. Limitaciones

1. El sistema bajo prueba es una simulación construida para este proyecto: los resultados validan las reglas de las historias refinadas, no una tienda en producción.
2. Las 8 sesiones exploratorias (`docs/07_escenarios_exploratorios_fase4.md`) quedaron definidas, como pide el enunciado; no forman parte de esta ejecución.
3. Los correos se verificaron en un buzón de pruebas; no se usó un proveedor de correo real.
4. Los datos de prueba (clientes, catálogo, precios y zonas) son los aprobados en el Quality Gate 1.

---

## 10. Detalle caso por caso

A = PASSED, F = FAILED, B = BLOCKED.

| Caso | HU | Riesgo | Nivel | Técnica | Ej. | Escenario | Ciclo 1 | Ciclo 2 | Evidencia |
|---|---|---|---|---|---|---|---|---|---|
| TC-001 | HU-001 | R-06 | P2 | EP | API | Registro exitoso | A | A | [ver](evidencias/TC-001/evidencia.md) |
| TC-002 | HU-001 | R-06 | P2 | BVA | API | Fronteras de la contraseña y del celular [contrasena=Blz2026, celular=987654321] | A | A | [ver](evidencias/TC-002/evidencia.md) |
| TC-003 | HU-001 | R-06 | P2 | BVA | API | Fronteras de la contraseña y del celular [contrasena=Blz20260, celular=987654321] | A | A | [ver](evidencias/TC-003/evidencia.md) |
| TC-004 | HU-001 | R-06 | P2 | BVA | API | Fronteras de la contraseña y del celular [contrasena=abcdefgh, celular=987654321] | A | A | [ver](evidencias/TC-004/evidencia.md) |
| TC-005 | HU-001 | R-06 | P2 | BVA | API | Fronteras de la contraseña y del celular [contrasena=B1aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa | A | A | [ver](evidencias/TC-005/evidencia.md) |
| TC-006 | HU-001 | R-06 | P2 | BVA | API | Fronteras de la contraseña y del celular [contrasena=B1aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa | A | A | [ver](evidencias/TC-006/evidencia.md) |
| TC-007 | HU-001 | R-06 | P2 | BVA | API | Fronteras de la contraseña y del celular [contrasena=Blz2026clave, celular=98765432] | A | A | [ver](evidencias/TC-007/evidencia.md) |
| TC-008 | HU-001 | R-06 | P2 | BVA | API | Fronteras de la contraseña y del celular [contrasena=Blz2026clave, celular=9876543210] | A | A | [ver](evidencias/TC-008/evidencia.md) |
| TC-009 | HU-001 | R-06 | P2 | BVA | API | Fronteras de la contraseña y del celular [contrasena=Blz2026clave, celular=887654321] | A | A | [ver](evidencias/TC-009/evidencia.md) |
| TC-010 | HU-001 | R-06 | P2 | EG | API | Correo ya registrado, con otras mayúsculas | A | A | [ver](evidencias/TC-010/evidencia.md) |
| TC-011 | HU-001 | R-06 | P2 | CONC | API | Doble envío y rol manipulado | A | A | [ver](evidencias/TC-011/evidencia.md) |
| TC-012 | HU-001 | R-06 | P2 | EG | API | Registro sin consentimiento | A | A | [ver](evidencias/TC-012/evidencia.md) |
| TC-013 | HU-002 | R-06 | P2 | EP | API | Inicio y cierre exitosos | A | A | [ver](evidencias/TC-013/evidencia.md) |
| TC-014 | HU-002 | R-06 | P2 | BVA | API | Fronteras del bloqueo y de la inactividad [accion=falla 4 veces seguidas y luego usa la co | A | A | [ver](evidencias/TC-014/evidencia.md) |
| TC-015 | HU-002 | R-06 | P2 | BVA | API | Fronteras del bloqueo y de la inactividad [accion=falla 5 veces seguidas y luego usa la co | A | A | [ver](evidencias/TC-015/evidencia.md) |
| TC-016 | HU-002 | R-06 | P2 | BVA | API | Fronteras del bloqueo y de la inactividad [accion=quedó bloqueada y reintenta a los 14:59  | A | A | [ver](evidencias/TC-016/evidencia.md) |
| TC-017 | HU-002 | R-06 | P2 | BVA | API | Fronteras del bloqueo y de la inactividad [accion=quedó bloqueada y reintenta a los 15:00  | A | A | [ver](evidencias/TC-017/evidencia.md) |
| TC-018 | HU-002 | R-06 | P2 | BVA | API | Fronteras del bloqueo y de la inactividad [accion=inicia sesión y hace una petición a los  | A | A | [ver](evidencias/TC-018/evidencia.md) |
| TC-019 | HU-002 | R-06 | P2 | BVA | API | Fronteras del bloqueo y de la inactividad [accion=inicia sesión y hace una petición a los  | A | A | [ver](evidencias/TC-019/evidencia.md) |
| TC-020 | HU-002 | R-06 | P2 | SEC | API | Mismo mensaje para correo inexistente y contraseña errónea | A | A | [ver](evidencias/TC-020/evidencia.md) |
| TC-021 | HU-002 | R-06 | P2 | CONC | API | Sesiones en dos dispositivos | A | A | [ver](evidencias/TC-021/evidencia.md) |
| TC-022 | HU-003 | R-06 | P2 | EP | API | Recuperación exitosa | A | A | [ver](evidencias/TC-022/evidencia.md) |
| TC-023 | HU-003 | R-06 | P2 | BVA | API | Vigencia del enlace [hora=10:29:59] | A | A | [ver](evidencias/TC-023/evidencia.md) |
| TC-024 | HU-003 | R-06 | P2 | BVA | API | Vigencia del enlace [hora=10:30:00] | A | A | [ver](evidencias/TC-024/evidencia.md) |
| TC-025 | HU-003 | R-06 | P2 | EG | API | Correo inexistente, enlace reutilizado y enlace anterior | A | A | [ver](evidencias/TC-025/evidencia.md) |
| TC-026 | HU-003 | R-06 | P2 | TE | API | Cuenta bloqueada que recupera su contraseña | A | A | [ver](evidencias/TC-026/evidencia.md) |
| TC-027 | HU-004 | R-03 | P1 | EP | API | Cada rol accede a lo suyo | A | A | [ver](evidencias/TC-027/evidencia.md) |
| TC-028 | HU-004 | R-03 | P1 | TD | API | Respuestas por rol y por dueño del recurso [quien=un visitante sin sesión, recurso="Mis pe | A | A | [ver](evidencias/TC-028/evidencia.md) |
| TC-029 | HU-004 | R-03 | P1 | TD | API | Respuestas por rol y por dueño del recurso [quien=la clienta Rosa, recurso=el panel de ped | A | A | [ver](evidencias/TC-029/evidencia.md) |
| TC-030 | HU-004 | R-03 | P1 | TD | API | Respuestas por rol y por dueño del recurso [quien=la clienta Rosa, recurso=validar un pago | A | A | [ver](evidencias/TC-030/evidencia.md) |
| TC-031 | HU-004 | R-03 | P1 | TD | API | Respuestas por rol y por dueño del recurso [quien=el cliente Carlos, recurso=el pedido "BL | A | A | [ver](evidencias/TC-031/evidencia.md) |
| TC-032 | HU-004 | R-03 | P1 | TD | API | Respuestas por rol y por dueño del recurso [quien=el cliente Carlos, recurso=el pedido ine | A | A | [ver](evidencias/TC-032/evidencia.md) |
| TC-033 | HU-004 | R-03 | P1 | TD | API | Respuestas por rol y por dueño del recurso [quien=el cliente Carlos, recurso=el comprobant | A | A | [ver](evidencias/TC-033/evidencia.md) |
| TC-034 | HU-004 | R-03 | P1 | SEC | API | Enlace de archivo vencido o sin sesión | A | A | [ver](evidencias/TC-034/evidencia.md) |
| TC-035 | HU-004 | R-03 | P1 | SEC | UI | Visitante que intenta agregar al carrito | A | A | [ver](evidencias/TC-035/evidencia.md) |
| TC-036 | HU-005 | R-08 | P2 | EP | API | Ver catálogo y detalle | A | A | [ver](evidencias/TC-036/evidencia.md) |
| TC-037 | HU-005 | R-08 | P2 | BVA | API | Disponibilidad según stock [stock=0] | A | A | [ver](evidencias/TC-037/evidencia.md) |
| TC-038 | HU-005 | R-08 | P2 | BVA | API | Disponibilidad según stock [stock=1] | A | A | [ver](evidencias/TC-038/evidencia.md) |
| TC-039 | HU-005 | R-08 | P2 | SEC | API | Producto desactivado por URL | A | A | [ver](evidencias/TC-039/evidencia.md) |
| TC-040 | HU-005 | R-08 | P2 | CONC | API | El stock se acaba mientras el cliente mira | A | A | [ver](evidencias/TC-040/evidencia.md) |
| TC-041 | HU-006 | R-08 | P2 | EP | API | Crear variante y cambiar precio | A | A | [ver](evidencias/TC-041/evidencia.md) |
| TC-042 | HU-006 | R-08 | P2 | BVA | API | Fronteras del precio [precio=0.00] | A | A | [ver](evidencias/TC-042/evidencia.md) |
| TC-043 | HU-006 | R-08 | P2 | BVA | API | Fronteras del precio [precio=0.01] | A | A | [ver](evidencias/TC-043/evidencia.md) |
| TC-044 | HU-006 | R-08 | P2 | BVA | API | Fronteras del precio [precio=9999.99] | A | A | [ver](evidencias/TC-044/evidencia.md) |
| TC-045 | HU-006 | R-08 | P2 | BVA | API | Fronteras del precio [precio=10000.00] | A | A | [ver](evidencias/TC-045/evidencia.md) |
| TC-046 | HU-006 | R-08 | P2 | BVA | API | Fronteras del precio [precio=12.345] | A | A | [ver](evidencias/TC-046/evidencia.md) |
| TC-047 | HU-006 | R-08 | P2 | EG | API | Variante no sublimable o repetida | A | A | [ver](evidencias/TC-047/evidencia.md) |
| TC-048 | HU-006 | R-08 | P2 | CONC | API | Cambio de precio mientras un cliente confirma | A | A | [ver](evidencias/TC-048/evidencia.md) |
| TC-049 | HU-007 | R-05 | P1 | EP | API | Descuento y devolución de stock | A | A | [ver](evidencias/TC-049/evidencia.md) |
| TC-050 | HU-007 | R-05 | P1 | BVA | API | Fronteras de la alerta de stock mínimo [inicial=21, cantidad=11] | A | A | [ver](evidencias/TC-050/evidencia.md) |
| TC-051 | HU-007 | R-05 | P1 | BVA | API | Fronteras de la alerta de stock mínimo [inicial=21, cantidad=12] | A | A | [ver](evidencias/TC-051/evidencia.md) |
| TC-052 | HU-007 | R-05 | P1 | BVA | API | Fronteras de la alerta de stock mínimo [inicial=9, cantidad=1] | A | A | [ver](evidencias/TC-052/evidencia.md) |
| TC-053 | HU-007 | R-05 | P1 | TE | API | Pedido sin pago que se cancela solo | F | A | [ver](evidencias/TC-053/evidencia.md) |
| TC-054 | HU-007 | R-05 | P1 | CONC | API | Últimas unidades pedidas a la vez | A | A | [ver](evidencias/TC-054/evidencia.md) |
| TC-055 | HU-008 | R-07 | P2 | EP | API | Subir diseño y texto válidos | A | A | [ver](evidencias/TC-055/evidencia.md) |
| TC-056 | HU-008 | R-07 | P2 | BVA | API | Fronteras del archivo y del texto [archivo=diseño.png de 1499 × 1000 px, texto=] | A | A | [ver](evidencias/TC-056/evidencia.md) |
| TC-057 | HU-008 | R-07 | P2 | BVA | API | Fronteras del archivo y del texto [archivo=diseño.png de 1500 × 1000 px, texto=] | A | A | [ver](evidencias/TC-057/evidencia.md) |
| TC-058 | HU-008 | R-07 | P2 | BVA | API | Fronteras del archivo y del texto [archivo=diseño.pdf de 10 485 760 bytes, texto=] | A | A | [ver](evidencias/TC-058/evidencia.md) |
| TC-059 | HU-008 | R-07 | P2 | BVA | API | Fronteras del archivo y del texto [archivo=diseño.pdf de 10 485 761 bytes, texto=] | A | A | [ver](evidencias/TC-059/evidencia.md) |
| TC-060 | HU-008 | R-07 | P2 | BVA | API | Fronteras del archivo y del texto [archivo=diseño.png de 1500 × 1000 px, texto=30 caracter | A | A | [ver](evidencias/TC-060/evidencia.md) |
| TC-061 | HU-008 | R-07 | P2 | BVA | API | Fronteras del archivo y del texto [archivo=diseño.png de 1500 × 1000 px, texto=31 caracter | A | A | [ver](evidencias/TC-061/evidencia.md) |
| TC-062 | HU-008 | R-07 | P2 | BVA | API | Fronteras del archivo y del texto [archivo=diseño.png de 1500 × 1000 px, texto="   Ana   " | A | A | [ver](evidencias/TC-062/evidencia.md) |
| TC-063 | HU-008 | R-07 | P2 | BVA | API | Fronteras del archivo y del texto [archivo=diseño.png de 1500 × 1000 px, texto="Ana 🎉"] | A | A | [ver](evidencias/TC-063/evidencia.md) |
| TC-064 | HU-008 | R-07 | P2 | SEC | API | Archivos maliciosos o inválidos | A | A | [ver](evidencias/TC-064/evidencia.md) |
| TC-065 | HU-008 | R-07 | P2 | CONC | API | Reemplazo seguido del archivo | A | A | [ver](evidencias/TC-065/evidencia.md) |
| TC-066 | HU-009 | R-11 | P3 | EP | UI | Vista previa de una taza | A | A | [ver](evidencias/TC-066/evidencia.md) |
| TC-067 | HU-009 | R-11 | P3 | EP | UI | Proporción dentro del área [ancho=1600, alto=800] | F | A | [ver](evidencias/TC-067/evidencia.md) |
| TC-068 | HU-009 | R-11 | P3 | EP | UI | Proporción dentro del área [ancho=3000, alto=1500] | F | A | [ver](evidencias/TC-068/evidencia.md) |
| TC-069 | HU-009 | R-11 | P3 | EP | UI | Proporción dentro del área [ancho=1500, alto=1500] | F | A | [ver](evidencias/TC-069/evidencia.md) |
| TC-070 | HU-009 | R-11 | P3 | SEC | UI | Diseño en PDF y texto con HTML | A | A | [ver](evidencias/TC-070/evidencia.md) |
| TC-071 | HU-009 | R-11 | P3 | CONC | UI | Cambios rápidos de variante | A | A | [ver](evidencias/TC-071/evidencia.md) |
| TC-072 | HU-010 | R-01 | P1 | EP | API | Cotizar 20 polos | A | A | [ver](evidencias/TC-072/evidencia.md) |
| TC-073 | HU-010 | R-01 | P1 | BVA | API | Fronteras de la cantidad y del descuento (polo de S/ 35.00) [cantidad=0] | A | A | [ver](evidencias/TC-073/evidencia.md) |
| TC-074 | HU-010 | R-01 | P1 | BVA | API | Fronteras de la cantidad y del descuento (polo de S/ 35.00) [cantidad=1] | A | A | [ver](evidencias/TC-074/evidencia.md) |
| TC-075 | HU-010 | R-01 | P1 | BVA | API | Fronteras de la cantidad y del descuento (polo de S/ 35.00) [cantidad=11] | A | A | [ver](evidencias/TC-075/evidencia.md) |
| TC-076 | HU-010 | R-01 | P1 | BVA | API | Fronteras de la cantidad y del descuento (polo de S/ 35.00) [cantidad=12] | A | A | [ver](evidencias/TC-076/evidencia.md) |
| TC-077 | HU-010 | R-01 | P1 | BVA | API | Fronteras de la cantidad y del descuento (polo de S/ 35.00) [cantidad=49] | A | A | [ver](evidencias/TC-077/evidencia.md) |
| TC-078 | HU-010 | R-01 | P1 | BVA | API | Fronteras de la cantidad y del descuento (polo de S/ 35.00) [cantidad=50] | A | A | [ver](evidencias/TC-078/evidencia.md) |
| TC-079 | HU-010 | R-01 | P1 | BVA | API | Fronteras de la cantidad y del descuento (polo de S/ 35.00) [cantidad=200] | A | A | [ver](evidencias/TC-079/evidencia.md) |
| TC-080 | HU-010 | R-01 | P1 | BVA | API | Fronteras de la cantidad y del descuento (polo de S/ 35.00) [cantidad=201] | A | A | [ver](evidencias/TC-080/evidencia.md) |
| TC-081 | HU-010 | R-01 | P1 | BVA | API | Fronteras de la cantidad y del descuento (polo de S/ 35.00) [cantidad=2.5] | A | A | [ver](evidencias/TC-081/evidencia.md) |
| TC-082 | HU-010 | R-01 | P1 | SEC | API | Precio manipulado desde el navegador | A | A | [ver](evidencias/TC-082/evidencia.md) |
| TC-083 | HU-010 | R-01 | P1 | BVA | API | Redondeo mitad hacia arriba | A | A | [ver](evidencias/TC-083/evidencia.md) |
| TC-084 | HU-011 | R-01 | P1 | EP | API | Armar un carrito con dos productos | A | A | [ver](evidencias/TC-084/evidencia.md) |
| TC-085 | HU-011 | R-01 | P1 | BVA | API | Fronteras de líneas y cantidades [lineas=9, accion=agrega una línea nueva] | A | A | [ver](evidencias/TC-085/evidencia.md) |
| TC-086 | HU-011 | R-01 | P1 | BVA | API | Fronteras de líneas y cantidades [lineas=10, accion=agrega una línea nueva] | A | A | [ver](evidencias/TC-086/evidencia.md) |
| TC-087 | HU-011 | R-01 | P1 | BVA | API | Fronteras de líneas y cantidades [lineas=1, accion=cambia la cantidad de la línea a 0] | A | A | [ver](evidencias/TC-087/evidencia.md) |
| TC-088 | HU-011 | R-01 | P1 | BVA | API | Fronteras de líneas y cantidades [lineas=1, accion=cambia la cantidad de 11 a 12] | A | A | [ver](evidencias/TC-088/evidencia.md) |
| TC-089 | HU-011 | R-01 | P1 | EG | API | Línea que deja de estar disponible | A | A | [ver](evidencias/TC-089/evidencia.md) |
| TC-090 | HU-011 | R-01 | P1 | CONC | API | Dos pestañas editan el carrito | A | A | [ver](evidencias/TC-090/evidencia.md) |
| TC-091 | HU-012 | R-05 | P1 | EP | API | Confirmar con delivery | A | A | [ver](evidencias/TC-091/evidencia.md) |
| TC-092 | HU-012 | R-05 | P1 | BVA | API | Fronteras de los datos de entrega [campo=dirección, valor="Av 1" (4 caracteres)] | A | A | [ver](evidencias/TC-092/evidencia.md) |
| TC-093 | HU-012 | R-05 | P1 | BVA | API | Fronteras de los datos de entrega [campo=dirección, valor="Av 12" (5 caracteres)] | A | A | [ver](evidencias/TC-093/evidencia.md) |
| TC-094 | HU-012 | R-05 | P1 | BVA | API | Fronteras de los datos de entrega [campo=dirección, valor=200 caracteres] | A | A | [ver](evidencias/TC-094/evidencia.md) |
| TC-095 | HU-012 | R-05 | P1 | BVA | API | Fronteras de los datos de entrega [campo=dirección, valor=201 caracteres] | A | A | [ver](evidencias/TC-095/evidencia.md) |
| TC-096 | HU-012 | R-05 | P1 | BVA | API | Fronteras de los datos de entrega [campo=nombre receptor, valor="A"] | A | A | [ver](evidencias/TC-096/evidencia.md) |
| TC-097 | HU-012 | R-05 | P1 | BVA | API | Fronteras de los datos de entrega [campo=celular, valor="98765432"] | A | A | [ver](evidencias/TC-097/evidencia.md) |
| TC-098 | HU-012 | R-05 | P1 | BVA | API | Fronteras de los datos de entrega [campo=distrito, valor="Ancón"] | A | A | [ver](evidencias/TC-098/evidencia.md) |
| TC-099 | HU-012 | R-05 | P1 | EG | API | Falta stock en una línea | A | A | [ver](evidencias/TC-099/evidencia.md) |
| TC-100 | HU-012 | R-05 | P1 | CONC | API | Doble clic y corte de red | A | A | [ver](evidencias/TC-100/evidencia.md) |
| TC-101 | HU-012 | R-05 | P1 | BVA | API | Reinicio anual del correlativo | A | A | [ver](evidencias/TC-101/evidencia.md) |
| TC-102 | HU-013 | R-01 | P1 | EP | API | Delivery con costo y fecha estimada | A | A | [ver](evidencias/TC-102/evidencia.md) |
| TC-103 | HU-013 | R-01 | P1 | BVA | API | Fronteras del delivery gratis y del plazo [subtotal=249.99, unidades=10] | A | A | [ver](evidencias/TC-103/evidencia.md) |
| TC-104 | HU-013 | R-01 | P1 | BVA | API | Fronteras del delivery gratis y del plazo [subtotal=250.00, unidades=10] | A | A | [ver](evidencias/TC-104/evidencia.md) |
| TC-105 | HU-013 | R-01 | P1 | BVA | API | Fronteras del delivery gratis y del plazo [subtotal=1543.50, unidades=49] | A | A | [ver](evidencias/TC-105/evidencia.md) |
| TC-106 | HU-013 | R-01 | P1 | BVA | API | Fronteras del delivery gratis y del plazo [subtotal=1487.50, unidades=50] | A | A | [ver](evidencias/TC-106/evidencia.md) |
| TC-107 | HU-013 | R-01 | P1 | EG | API | Distrito sin cobertura y recojo en tienda | A | A | [ver](evidencias/TC-107/evidencia.md) |
| TC-108 | HU-013 | R-01 | P1 | CONC | API | Cambios de distrito y de costo antes de confirmar | A | A | [ver](evidencias/TC-108/evidencia.md) |
| TC-109 | HU-014 | R-04 | P1 | EP | API | Cancelar un pedido sin pagar | A | A | [ver](evidencias/TC-109/evidencia.md) |
| TC-110 | HU-014 | R-04 | P1 | TE | API | Estados en los que se puede cancelar [estado=Pendiente de pago] | A | A | [ver](evidencias/TC-110/evidencia.md) |
| TC-111 | HU-014 | R-04 | P1 | TE | API | Estados en los que se puede cancelar [estado=Pago por validar] | A | A | [ver](evidencias/TC-111/evidencia.md) |
| TC-112 | HU-014 | R-04 | P1 | TE | API | Estados en los que se puede cancelar [estado=Diseño en revisión] | A | A | [ver](evidencias/TC-112/evidencia.md) |
| TC-113 | HU-014 | R-04 | P1 | TE | API | Estados en los que se puede cancelar [estado=Diseño observado] | A | A | [ver](evidencias/TC-113/evidencia.md) |
| TC-114 | HU-014 | R-04 | P1 | TE | API | Estados en los que se puede cancelar [estado=En producción] | A | A | [ver](evidencias/TC-114/evidencia.md) |
| TC-115 | HU-014 | R-04 | P1 | TE | API | Estados en los que se puede cancelar [estado=Entregado] | A | A | [ver](evidencias/TC-115/evidencia.md) |
| TC-116 | HU-014 | R-04 | P1 | SEC | API | Pedido ajeno y motivo faltante | A | A | [ver](evidencias/TC-116/evidencia.md) |
| TC-117 | HU-014 | R-04 | P1 | CONC | API | Cancelación simultánea a la aprobación del diseño | A | A | [ver](evidencias/TC-117/evidencia.md) |
| TC-118 | HU-015 | R-02 | P1 | EP | API | Pagar el adelanto con Yape | A | A | [ver](evidencias/TC-118/evidencia.md) |
| TC-119 | HU-015 | R-02 | P1 | BVA | API | Fronteras del pago [unidades=11, tipo=adelanto, operacion=YP845123, bytes=300000] | A | A | [ver](evidencias/TC-119/evidencia.md) |
| TC-120 | HU-015 | R-02 | P1 | BVA | API | Fronteras del pago [unidades=12, tipo=adelanto, operacion=YP845123, bytes=300000] | A | A | [ver](evidencias/TC-120/evidencia.md) |
| TC-121 | HU-015 | R-02 | P1 | BVA | API | Fronteras del pago [unidades=12, tipo=total, operacion=YP845123, bytes=300000] | A | A | [ver](evidencias/TC-121/evidencia.md) |
| TC-122 | HU-015 | R-02 | P1 | BVA | API | Fronteras del pago [unidades=12, tipo=total, operacion=YP845, bytes=300000] | A | A | [ver](evidencias/TC-122/evidencia.md) |
| TC-123 | HU-015 | R-02 | P1 | BVA | API | Fronteras del pago [unidades=12, tipo=total, operacion=YP8451230000000000000, bytes=300000 | A | A | [ver](evidencias/TC-123/evidencia.md) |
| TC-124 | HU-015 | R-02 | P1 | BVA | API | Fronteras del pago [unidades=12, tipo=total, operacion=YP845123, bytes=5242880] | A | A | [ver](evidencias/TC-124/evidencia.md) |
| TC-125 | HU-015 | R-02 | P1 | BVA | API | Fronteras del pago [unidades=12, tipo=total, operacion=YP845123, bytes=5242881] | A | A | [ver](evidencias/TC-125/evidencia.md) |
| TC-126 | HU-015 | R-02 | P1 | SEC | API | Comprobante reutilizado y pedido no pagable | A | A | [ver](evidencias/TC-126/evidencia.md) |
| TC-127 | HU-015 | R-02 | P1 | CONC | API | Doble clic en "Registrar pago" | A | A | [ver](evidencias/TC-127/evidencia.md) |
| TC-128 | HU-016 | R-02 | P1 | EP | API | Validar un adelanto | A | A | [ver](evidencias/TC-128/evidencia.md) |
| TC-129 | HU-016 | R-02 | P1 | BVA | API | Fronteras del motivo de rechazo [largo=9] | A | A | [ver](evidencias/TC-129/evidencia.md) |
| TC-130 | HU-016 | R-02 | P1 | BVA | API | Fronteras del motivo de rechazo [largo=10] | A | A | [ver](evidencias/TC-130/evidencia.md) |
| TC-131 | HU-016 | R-02 | P1 | BVA | API | Fronteras del motivo de rechazo [largo=300] | A | A | [ver](evidencias/TC-131/evidencia.md) |
| TC-132 | HU-016 | R-02 | P1 | BVA | API | Fronteras del motivo de rechazo [largo=301] | A | A | [ver](evidencias/TC-132/evidencia.md) |
| TC-133 | HU-016 | R-02 | P1 | SEC | API | Rechazo y cliente que intenta validar | A | A | [ver](evidencias/TC-133/evidencia.md) |
| TC-134 | HU-016 | R-02 | P1 | CONC | API | Doble clic en "Validar" | A | A | [ver](evidencias/TC-134/evidencia.md) |
| TC-135 | HU-017 | R-02 | P1 | EP | API | Pagar y validar el saldo | A | A | [ver](evidencias/TC-135/evidencia.md) |
| TC-136 | HU-017 | R-02 | P1 | TE | API | Estados en los que se acepta el saldo [estado=Pago por validar] | A | A | [ver](evidencias/TC-136/evidencia.md) |
| TC-137 | HU-017 | R-02 | P1 | TE | API | Estados en los que se acepta el saldo [estado=Diseño en revisión] | A | A | [ver](evidencias/TC-137/evidencia.md) |
| TC-138 | HU-017 | R-02 | P1 | TE | API | Estados en los que se acepta el saldo [estado=Listo para entrega] | A | A | [ver](evidencias/TC-138/evidencia.md) |
| TC-139 | HU-017 | R-02 | P1 | TE | API | Estados en los que se acepta el saldo [estado=Entregado] | A | A | [ver](evidencias/TC-139/evidencia.md) |
| TC-140 | HU-017 | R-02 | P1 | EG | API | Entrega sin saldo y pedido pagado al 100 % | A | A | [ver](evidencias/TC-140/evidencia.md) |
| TC-141 | HU-017 | R-02 | P1 | CONC | API | Entrega y validación del saldo al mismo tiempo | A | A | [ver](evidencias/TC-141/evidencia.md) |
| TC-142 | HU-018 | R-04 | P1 | EP | API | Aprobar el diseño | A | A | [ver](evidencias/TC-142/evidencia.md) |
| TC-143 | HU-018 | R-04 | P1 | BVA | API | Fronteras del comentario y de las observaciones [previas=0, largo=9] | A | A | [ver](evidencias/TC-143/evidencia.md) |
| TC-144 | HU-018 | R-04 | P1 | BVA | API | Fronteras del comentario y de las observaciones [previas=0, largo=10] | A | A | [ver](evidencias/TC-144/evidencia.md) |
| TC-145 | HU-018 | R-04 | P1 | BVA | API | Fronteras del comentario y de las observaciones [previas=0, largo=500] | A | A | [ver](evidencias/TC-145/evidencia.md) |
| TC-146 | HU-018 | R-04 | P1 | BVA | API | Fronteras del comentario y de las observaciones [previas=0, largo=501] | A | A | [ver](evidencias/TC-146/evidencia.md) |
| TC-147 | HU-018 | R-04 | P1 | BVA | API | Fronteras del comentario y de las observaciones [previas=2, largo=50] | A | A | [ver](evidencias/TC-147/evidencia.md) |
| TC-148 | HU-018 | R-04 | P1 | BVA | API | Fronteras del comentario y de las observaciones [previas=3, largo=50] | A | A | [ver](evidencias/TC-148/evidencia.md) |
| TC-149 | HU-018 | R-04 | P1 | EG | API | Rechazar el diseño de un pedido pagado | A | A | [ver](evidencias/TC-149/evidencia.md) |
| TC-150 | HU-018 | R-04 | P1 | CONC | API | Doble clic en "Aprobar" | A | A | [ver](evidencias/TC-150/evidencia.md) |
| TC-151 | HU-019 | R-04 | P1 | EP | API | Corregir y reenviar | A | A | [ver](evidencias/TC-151/evidencia.md) |
| TC-152 | HU-019 | R-04 | P1 | TD | API | Qué se puede cambiar al corregir [cambio=sin cambiar archivo ni texto] | A | A | [ver](evidencias/TC-152/evidencia.md) |
| TC-153 | HU-019 | R-04 | P1 | TD | API | Qué se puede cambiar al corregir [cambio=solo un texto nuevo de 30 caracteres] | A | A | [ver](evidencias/TC-153/evidencia.md) |
| TC-154 | HU-019 | R-04 | P1 | TD | API | Qué se puede cambiar al corregir [cambio=un archivo de 1499 px en su lado mayor] | A | A | [ver](evidencias/TC-154/evidencia.md) |
| TC-155 | HU-019 | R-04 | P1 | TD | API | Qué se puede cambiar al corregir [cambio=la cantidad de 12 a 20] | A | A | [ver](evidencias/TC-155/evidencia.md) |
| TC-156 | HU-019 | R-04 | P1 | EG | API | Pedido que ya no está observado | A | A | [ver](evidencias/TC-156/evidencia.md) |
| TC-157 | HU-019 | R-04 | P1 | CONC | API | Doble reenvío | A | A | [ver](evidencias/TC-157/evidencia.md) |
| TC-158 | HU-020 | R-04 | P1 | EP | API | Llevar un pedido hasta Entregado | A | A | [ver](evidencias/TC-158/evidencia.md) |
| TC-159 | HU-020 | R-04 | P1 | TE | API | Avances permitidos [desde=En producción, hacia=Listo para entrega] | A | A | [ver](evidencias/TC-159/evidencia.md) |
| TC-160 | HU-020 | R-04 | P1 | TE | API | Avances permitidos [desde=En producción, hacia=Entregado] | A | A | [ver](evidencias/TC-160/evidencia.md) |
| TC-161 | HU-020 | R-04 | P1 | TE | API | Avances permitidos [desde=Listo para entrega, hacia=En producción] | A | A | [ver](evidencias/TC-161/evidencia.md) |
| TC-162 | HU-020 | R-04 | P1 | TE | API | Avances permitidos [desde=Entregado, hacia=Listo para entrega] | A | A | [ver](evidencias/TC-162/evidencia.md) |
| TC-163 | HU-020 | R-04 | P1 | SEC | API | Cliente que intenta avanzar su pedido | A | A | [ver](evidencias/TC-163/evidencia.md) |
| TC-164 | HU-020 | R-04 | P1 | CONC | API | Doble clic en "Avanzar" | A | A | [ver](evidencias/TC-164/evidencia.md) |
| TC-165 | HU-021 | R-03 | P1 | EP | API | Ver la línea de tiempo | A | A | [ver](evidencias/TC-165/evidencia.md) |
| TC-166 | HU-021 | R-03 | P1 | BVA | API | Paginación de "Mis pedidos" [total=0, pagina=1] | A | A | [ver](evidencias/TC-166/evidencia.md) |
| TC-167 | HU-021 | R-03 | P1 | BVA | API | Paginación de "Mis pedidos" [total=10, pagina=1] | A | A | [ver](evidencias/TC-167/evidencia.md) |
| TC-168 | HU-021 | R-03 | P1 | BVA | API | Paginación de "Mis pedidos" [total=11, pagina=2] | A | A | [ver](evidencias/TC-168/evidencia.md) |
| TC-169 | HU-021 | R-03 | P1 | SEC | UI | Pedido ajeno y comentario con HTML | A | A | [ver](evidencias/TC-169/evidencia.md) |
| TC-170 | HU-021 | R-03 | P1 | CONC | API | Estado que cambia mientras se mira | A | A | [ver](evidencias/TC-170/evidencia.md) |
| TC-171 | HU-022 | R-09 | P3 | EP | API | Correo al validar un pago | A | A | [ver](evidencias/TC-171/evidencia.md) |
| TC-172 | HU-022 | R-09 | P3 | EG | API | Reintentos del proveedor de correo [fallos=0] | A | A | [ver](evidencias/TC-172/evidencia.md) |
| TC-173 | HU-022 | R-09 | P3 | EG | API | Reintentos del proveedor de correo [fallos=3] | A | A | [ver](evidencias/TC-173/evidencia.md) |
| TC-174 | HU-022 | R-09 | P3 | EG | API | Reintentos del proveedor de correo [fallos=4] | A | A | [ver](evidencias/TC-174/evidencia.md) |
| TC-175 | HU-022 | R-09 | P3 | EG | API | Fallo de correo sin revertir la operación | A | A | [ver](evidencias/TC-175/evidencia.md) |
| TC-176 | HU-022 | R-09 | P3 | CONC | API | Evento procesado dos veces | A | A | [ver](evidencias/TC-176/evidencia.md) |
| TC-177 | HU-023 | R-10 | P3 | EP | API | Filtrar los pedidos por validar | A | A | [ver](evidencias/TC-177/evidencia.md) |
| TC-178 | HU-023 | R-10 | P3 | BVA | API | Fronteras del rango de fechas [fecha=30/11/2026 23:59:59] | A | A | [ver](evidencias/TC-178/evidencia.md) |
| TC-179 | HU-023 | R-10 | P3 | BVA | API | Fronteras del rango de fechas [fecha=01/12/2026 00:00:00] | A | A | [ver](evidencias/TC-179/evidencia.md) |
| TC-180 | HU-023 | R-10 | P3 | BVA | API | Fronteras del rango de fechas [fecha=15/12/2026 23:59:59] | A | A | [ver](evidencias/TC-180/evidencia.md) |
| TC-181 | HU-023 | R-10 | P3 | BVA | API | Fronteras del rango de fechas [fecha=16/12/2026 00:00:00] | A | A | [ver](evidencias/TC-181/evidencia.md) |
| TC-182 | HU-023 | R-10 | P3 | EG | API | Rango inválido y filtro sin resultados | A | A | [ver](evidencias/TC-182/evidencia.md) |
| TC-183 | HU-023 | R-10 | P3 | BVA | API | Filtro parcial por cliente y paginación | A | A | [ver](evidencias/TC-183/evidencia.md) |
| TC-184 | HU-024 | R-08 | P2 | EP | API | Crear una zona | A | A | [ver](evidencias/TC-184/evidencia.md) |
| TC-185 | HU-024 | R-08 | P2 | BVA | API | Fronteras del costo [costo=-0.01] | A | A | [ver](evidencias/TC-185/evidencia.md) |
| TC-186 | HU-024 | R-08 | P2 | BVA | API | Fronteras del costo [costo=0.00] | A | A | [ver](evidencias/TC-186/evidencia.md) |
| TC-187 | HU-024 | R-08 | P2 | BVA | API | Fronteras del costo [costo=100.00] | A | A | [ver](evidencias/TC-187/evidencia.md) |
| TC-188 | HU-024 | R-08 | P2 | BVA | API | Fronteras del costo [costo=100.01] | A | A | [ver](evidencias/TC-188/evidencia.md) |
| TC-189 | HU-024 | R-08 | P2 | EG | API | Distrito repetido, inexistente y zona desactivada | A | A | [ver](evidencias/TC-189/evidencia.md) |
| TC-190 | HU-024 | R-08 | P2 | CONC | API | Cambio de costo mientras un cliente confirma | A | A | [ver](evidencias/TC-190/evidencia.md) |
| TC-191 | TRANSVERSAL | R-04 | P1 | E2E | API | Flujo completo con pago total y recojo | A | A | [ver](evidencias/TC-191/evidencia.md) |
| TC-192 | TRANSVERSAL | R-02 | P1 | E2E | API | Flujo con adelanto, observación, corrección, saldo y delivery | A | A | [ver](evidencias/TC-192/evidencia.md) |
| TC-193 | TRANSVERSAL | R-05 | P1 | E2E | API | Flujo con pago rechazado y cancelación automática | F | A | [ver](evidencias/TC-193/evidencia.md) |
| TC-194 | TRANSVERSAL | R-06 | P2 | SEC | API | XSS almacenado en el nombre del cliente | A | A | [ver](evidencias/TC-194/evidencia.md) |
| TC-195 | TRANSVERSAL | R-03 | P1 | SEC | API | Inyección SQL en el filtro de cliente del panel | A | A | [ver](evidencias/TC-195/evidencia.md) |
| TC-196 | TRANSVERSAL | R-03 | P1 | SEC | API | Petición sin protección CSRF | A | A | [ver](evidencias/TC-196/evidencia.md) |
| TC-197 | TRANSVERSAL | R-06 | P2 | SEC | API | Contraseñas guardadas con hash (RNF-002) | A | A | [ver](evidencias/TC-197/evidencia.md) |
| TC-198 | TRANSVERSAL | R-04 | P1 | SEC | API | Historial inalterable (RNF-014) | A | A | [ver](evidencias/TC-198/evidencia.md) |
| TC-199 | TRANSVERSAL | R-12 | P3 | EP | UI | Interfaz en pantallas de 360 px (RNF-009) | A | A | [ver](evidencias/TC-199/evidencia.md) |
| TC-200 | TRANSVERSAL | R-12 | P3 | Carga | API | Rendimiento con 50 usuarios concurrentes (RNF-008) | A | A | [ver](evidencias/TC-200/evidencia.md) |
| TC-201 | TRANSVERSAL | R-12 | P3 | Inspección | NS | HTTPS en todo el tráfico (RNF-001) | B | B | [ver](evidencias/TC-201/evidencia.md) |
| TC-202 | TRANSVERSAL | R-12 | P3 | Inspección | NS | Compatibilidad con Safari, Edge y Firefox (RNF-010) | B | B | [ver](evidencias/TC-202/evidencia.md) |
| TC-203 | TRANSVERSAL | R-12 | P3 | Procedimiento | NS | Respaldo diario con retención de 7 días (RNF-013) | B | B | [ver](evidencias/TC-203/evidencia.md) |
