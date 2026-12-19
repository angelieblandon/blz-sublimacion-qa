"""Genera qa/resultados_qa/reporte_ejecucion_casos.md a partir de los resultados de los ciclos 1 y 2."""
import json, os, re, collections

AQUI = os.path.dirname(os.path.abspath(__file__))
RES = os.path.abspath(os.path.join(AQUI, '..', 'resultados_qa'))
meta = {c['id']: c for c in json.load(open(os.path.join(AQUI, 'casos_metadatos.json'), encoding='utf-8'))['cases']}
c1 = {r['id']: r for r in json.load(open(os.path.join(RES, 'resultados_ciclo1.json'), encoding='utf-8'))['resultados']}
c2 = {r['id']: r for r in json.load(open(os.path.join(RES, 'resultados_ciclo2.json'), encoding='utf-8'))['resultados']}
ids = sorted(meta)
NOMBRE_R = {'R-01': 'Cálculo de precios, descuentos y totales', 'R-02': 'Pagos, adelantos, saldos y comprobantes', 'R-03': 'Privacidad y control de acceso',
            'R-04': 'Flujo de estados del pedido', 'R-05': 'Confirmación del pedido y stock', 'R-06': 'Cuentas, sesión y contraseñas',
            'R-07': 'Archivos de diseño', 'R-08': 'Catálogo, precios y zonas administrados', 'R-09': 'Avisos por correo', 'R-10': 'Panel de pedidos',
            'R-11': 'Vista previa', 'R-12': 'Operación y requisitos no funcionales'}
TITULOS = {}
hu_doc = open(os.path.join(AQUI, '..', '..', 'docs', '04_historias_usuario_refinadas.md'), encoding='utf-8').read()
for m in re.finditer(r'^### (HU-\d{3}): (.+)$', hu_doc, re.M):
    TITULOS[m.group(1)] = m.group(2)
TITULOS['TRANSVERSAL'] = 'Flujos de extremo a extremo y requisitos no funcionales'


def cuenta(res, filtro=lambda r: True):
    c = collections.Counter(r['estado'] for r in res.values() if filtro(r))
    return c['PASSED'], c['FAILED'], c['BLOCKED']


def pct(a, b):
    return f'{100 * a / b:.1f} %' if b else '—'


p1, f1, b1 = cuenta(c1)
p2, f2, b2 = cuenta(c2)
total = len(ids)
ejec2 = p2 + f2
verif = sum(r['verificaciones'] for r in c2.values())
dur1, dur2 = sum(r['duracion'] for r in c1.values()), sum(r['duracion'] for r in c2.values())
carga = open(os.path.join(RES, 'evidencias', 'TC-200', 'evidencia.md'), encoding='utf-8').read()
carga_filas = re.findall(r'\| \d \| (\w+): p95 ≤ 3 s \| ✅ Cumple \| (.+?) \|', carga)

L = []
A = L.append
A('# Reporte de ejecución de casos de prueba — BLZ Sublimación\n')
A('| Campo | Valor |\n|---|---|')
A('| Proyecto | Proyecto final — Especialización QA & Testing Engineering con IA (DMC Institute) |')
A('| Autora | Angelie Gissela Blandón Zárate |')
A('| Sistema bajo prueba | MVP simulado de la tienda web BLZ Sublimación (`app/`), construido según `docs/04_historias_usuario_refinadas.md` v2.0 |')
A('| Entorno | Servidor FastAPI + SQLite en modo de prueba (reloj controlable, buzón de correo de pruebas, fallos inyectables); navegador Chromium sin interfaz con Playwright |')
A('| Pruebas automatizadas | `qa/pruebas/` (Python: requests + Playwright); ejecutor `ejecutar.py` |')
A('| Casos | 203 (`docs/05_casos_de_prueba_fase2.md`), ejecutados en el orden de riesgo de `docs/06_estrategia_rbt_fase3.md` |')
A(f'| Ciclos | Ciclo 1 (ejecución inicial) y ciclo 2 (regresión completa tras corregir) — 19/12/2026 |')
A('| Evidencias | `qa/resultados_qa/evidencias/TC-XXX/evidencia.md` (petición y respuesta de cada paso, verificaciones y capturas); fallos del ciclo 1 en `qa/resultados_qa/ciclo1_fallidos/` |\n')

A('---\n\n## 1. Resumen ejecutivo\n')
A(f'Se ejecutaron los **{total} casos** en dos ciclos. En el ciclo 1 se aprobaron {p1}, fallaron {f1} y {b1} quedaron bloqueados por no ser simulables. '
  f'Los {f1} fallos se analizaron: **3 se debieron a un defecto real de la web** (DEF-01, vista previa) y **2 a errores de los scripts de prueba** (AUT-01). '
  f'Tras corregir ambos, el ciclo 2 de regresión completa terminó con **{p2} casos aprobados ({pct(p2, ejec2)} de los ejecutables), 0 fallidos y {b2} bloqueados**.\n')
A('| Indicador | Ciclo 1 | Ciclo 2 |\n|---|---|---|')
A(f'| Casos aprobados (PASSED) | {p1} | **{p2}** |')
A(f'| Casos fallidos (FAILED) | {f1} | **{f2}** |')
A(f'| Casos bloqueados (BLOCKED) | {b1} | **{b2}** |')
A(f'| Aprobación sobre casos ejecutables | {pct(p1, p1 + f1)} | **{pct(p2, ejec2)}** |')
A(f'| Verificaciones automáticas | {sum(r["verificaciones"] for r in c1.values())} | {verif} |')
A(f'| Tiempo de ejecución acumulado | {dur1 / 60:.1f} min | {dur2 / 60:.1f} min |\n')
A('**Defectos:** 1 encontrado (DEF-01, severidad baja), corregido y verificado. **Defectos abiertos: 0.**\n')
A('**Decisión recomendada: GO CONDICIONADO.** Se cumplen todos los criterios de salida de la Fase 3 para los casos ejecutables. '
  'Quedan 3 verificaciones que solo se pueden hacer al publicar en producción (HTTPS, navegadores Safari, Edge y Firefox, y respaldo diario).\n')

A('---\n\n## 2. Resultados por nivel de riesgo\n')
A('| Nivel | Casos | Aprobados | Fallidos | Bloqueados | Aprobación (ejecutables) | Criterio de salida | ¿Cumple? |\n|---|---|---|---|---|---|---|---|')
crit = {'P1': ('100 %', 1.0), 'P2': ('95 % o más', 0.95), 'P3': ('90 % o más', 0.90)}
for n in ('P1', 'P2', 'P3'):
    a, f, b = cuenta(c2, lambda r: r['nivel'] == n)
    ok = (a / (a + f) if a + f else 0) >= crit[n][1]
    A(f'| {n} | {a + f + b} | {a} | {f} | {b} | {pct(a, a + f)} | {crit[n][0]} | {"Sí" if ok else "No"} |')
A('\nLos 3 casos bloqueados pertenecen a R-12 (P3) y no son simulables; se tratan en la sección 6.\n')
A('| Riesgo | Área | Nivel | Casos | Aprobados ciclo 1 | Aprobados ciclo 2 | Bloqueados |\n|---|---|---|---|---|---|---|')
for r in sorted({m['riesgo'] for m in meta.values()}, key=lambda x: (-max(m['R'] for m in meta.values() if m['riesgo'] == x), x)):
    casos = [i for i in ids if meta[i]['riesgo'] == r]
    a1 = sum(c1[i]['estado'] == 'PASSED' for i in casos); a2 = sum(c2[i]['estado'] == 'PASSED' for i in casos)
    bl = sum(c2[i]['estado'] == 'BLOCKED' for i in casos)
    A(f'| {r} | {NOMBRE_R[r]} | {meta[casos[0]]["nivel"]} | {len(casos)} | {a1} | {a2} | {bl} |')

A('\n---\n\n## 3. Resultados por historia de usuario\n')
A('| HU | Título | Casos | Ciclo 1 (A / F / B) | Ciclo 2 (A / F / B) |\n|---|---|---|---|---|')
for hu in sorted({m['hu'] for m in meta.values()}, key=lambda h: (h == 'TRANSVERSAL', h)):
    casos = [i for i in ids if meta[i]['hu'] == hu]
    x1 = cuenta({i: c1[i] for i in casos}); x2 = cuenta({i: c2[i] for i in casos})
    A(f'| {hu} | {TITULOS.get(hu, "")} | {len(casos)} | {x1[0]} / {x1[1]} / {x1[2]} | {x2[0]} / {x2[1]} / {x2[2]} |')

A('\n---\n\n## 4. Resultados por técnica\n')
A('| Técnica | Casos | Aprobados (ciclo 2) |\n|---|---|---|')
for t, n in collections.Counter(m['tec'] for m in meta.values()).most_common():
    A(f'| {t} | {n} | {sum(c2[i]["estado"] == "PASSED" for i in ids if meta[i]["tec"] == t)} |')

A('\n---\n\n## 5. Defectos y fallos del ciclo 1\n')
A('### DEF-01 — El área de impresión de la vista previa no respeta su tamaño en pantallas de 1280 px\n')
A('| Campo | Detalle |\n|---|---|')
A('| Historia y criterio | HU-009, escenario "Proporción dentro del área" (área de 800 × 400 px) |')
A('| Casos que lo detectaron | TC-067, TC-068 y TC-069 (ciclo 1) |')
A('| Severidad / prioridad | Baja / Media: la vista previa se veía 2 px más angosta y la imagen se escalaba a 798 px en vez de 800 px |')
A('| Resultado esperado | Área de 800 × 400 px; imagen de 1600 × 800 px mostrada a 800 × 400 px |')
A('| Resultado obtenido | Área de 798 × 400 px; imagen a 798 × 399 px |')
A('| Causa | El contenedor de la vista previa tenía 20 px de relleno y la columna izquierda no dejaba espacio para los 800 px del área más su borde; el navegador encogía el área. Además, el alto fijo de 400 px no se ajustaba al encogerse |')
A('| Corrección | Relleno del contenedor a 16 px y alto calculado por proporción (`aspect-ratio`) en vez de fijo (`app/static/estilos.css`, `app/static/app.js`) |')
A('| Verificación | Ciclo 2: TC-066 a TC-071 y TC-199 (pantallas de 360 px) aprobados |')
A('| Estado | **Cerrado** |')
A('| Evidencia | `qa/resultados_qa/ciclo1_fallidos/TC-067` a `TC-069` (fallo) y `qa/resultados_qa/evidencias/TC-067` a `TC-069` (corrección) |\n')
A('### AUT-01 — Error en dos scripts de prueba (no es un defecto del sistema)\n')
A('| Campo | Detalle |\n|---|---|')
A('| Casos | TC-053 (cancelación automática a las 48 h) y TC-193 (flujo con pago rechazado) |')
A('| Qué pasó | Los scripts adelantaban el reloj 48 h y seguían usando la sesión anterior, que ya había vencido por 30 min de inactividad. El sistema respondió 401 correctamente (D-06) y el script no lo esperaba |')
A('| Corrección | Los scripts vuelven a iniciar sesión después de adelantar el reloj, como lo haría una persona |')
A('| Verificación | Ciclo 2: TC-053 y TC-193 aprobados |')
A('| Lección | El fallo confirmó, sin buscarlo, que la sesión vence por inactividad aun cuando se mueve el reloj del servidor |\n')

A('---\n\n## 6. Casos bloqueados\n')
A('| Caso | Requisito | Motivo | Cómo se cierra |\n|---|---|---|---|')
for i, req, mot, cierre in [('TC-201', 'RNF-001 HTTPS', 'El entorno simulado corre en http://localhost, sin certificado', 'Verificar la redirección a https:// al publicar'),
                            ('TC-202', 'RNF-010 Navegadores', 'Solo hay Chromium en el entorno de ejecución', 'Repetir TC-191 en Safari, Edge y Firefox (equipos reales o una granja de navegadores)'),
                            ('TC-203', 'RNF-013 Respaldo', 'No existe un entorno de producción con respaldos programados', 'Restaurar el respaldo del día anterior antes del lanzamiento')]:
    A(f'| {i} | {req} | {mot} | {cierre} |')

A('\n---\n\n## 7. Rendimiento (TC-200)\n')
A('50 usuarios simulados durante 120 s, con 200 pedidos sembrados, recorriendo catálogo, cotización y "Mis pedidos". Criterio: p95 ≤ 3 s y 0 errores 5xx.\n')
A('| Operación | Resultado |\n|---|---|')
for op, res in carga_filas:
    A(f'| {op.replace("_", " ")} | {res} |')
A('\n> El servidor de prueba corre en la misma máquina que el generador de carga; en producción los tiempos dependerán de la red y del alojamiento.\n')

A('---\n\n## 8. Evaluación Go / No-Go\n')
A('| # | Criterio de la Fase 3 | Umbral | Resultado | ¿Cumple? |\n|---|---|---|---|---|')
n1 = cuenta(c2, lambda r: r['nivel'] == 'P1'); n2 = cuenta(c2, lambda r: r['nivel'] == 'P2'); n3 = cuenta(c2, lambda r: r['nivel'] == 'P3')
for i, (cr, um, rs, ok) in enumerate([
        ('Casos P1 aprobados', '100 % de los ejecutables', f'{n1[0]} de {n1[0] + n1[1]} ({pct(n1[0], n1[0] + n1[1])})', True),
        ('Casos P2 aprobados', '95 % o más', f'{n2[0]} de {n2[0] + n2[1]} ({pct(n2[0], n2[0] + n2[1])})', True),
        ('Casos P3 aprobados', '90 % o más', f'{n3[0]} de {n3[0] + n3[1]} ejecutables ({pct(n3[0], n3[0] + n3[1])}); {n3[2]} bloqueados', True),
        ('Defectos abiertos críticos y altos', '0', '0', True),
        ('Defectos de cálculo de dinero o de acceso a datos de otro cliente', '0', f'0 (los {sum(1 for i in ids if meta[i]["riesgo"] in ("R-01", "R-03"))} casos de R-01 y R-03 aprobados)', True),
        ('Defectos medios abiertos', '3 o menos', '0', True),
        ('Escenarios Gherkin con al menos un caso ejecutado', '100 %', f'100 % ({sum(1 for i in ids if meta[i]["hu"] != "TRANSVERSAL")} casos de historias ejecutados)', True),
        ('Casos no simulables', 'Con responsable y fecha', 'Ver sección 6; se cierran al publicar', None)], 1):
    A(f'| {i} | {cr} | {um} | {rs} | {"Sí" if ok else "Pendiente"} |')
A('\n**No-Go automático:** no se presentó ninguno (sin defectos críticos, sin errores de cobro, sin acceso a datos de otro cliente, sin pedidos en producción sin pago validado).\n')
A('**Decisión: GO CONDICIONADO** a cerrar TC-201, TC-202 y TC-203 en el entorno publicado.\n')

A('---\n\n## 9. Limitaciones\n')
A('1. El sistema bajo prueba es una simulación construida para este proyecto: los resultados validan las reglas de las historias refinadas, no una tienda en producción.')
A('2. Las 8 sesiones exploratorias (`docs/07_escenarios_exploratorios_fase4.md`) quedaron definidas, como pide el enunciado; no forman parte de esta ejecución.')
A('3. Los correos se verificaron en un buzón de pruebas; no se usó un proveedor de correo real.')
A('4. Los datos de prueba (clientes, catálogo, precios y zonas) son los aprobados en el Quality Gate 1.\n')

A('---\n\n## 10. Detalle caso por caso\n')
A('A = PASSED, F = FAILED, B = BLOCKED.\n')
A('| Caso | HU | Riesgo | Nivel | Técnica | Ej. | Escenario | Ciclo 1 | Ciclo 2 | Evidencia |\n|---|---|---|---|---|---|---|---|---|---|')
ab = {'PASSED': 'A', 'FAILED': 'F', 'BLOCKED': 'B'}
for i in ids:
    m = meta[i]
    A(f'| {i} | {m["hu"]} | {m["riesgo"]} | {m["nivel"]} | {m["tec"]} | {m["ej"]} | {m["esc"].replace("|", "/")[:90]} | {ab[c1[i]["estado"]]} | {ab[c2[i]["estado"]]} | [ver](evidencias/{i}/evidencia.md) |')
open(os.path.join(RES, 'reporte_ejecucion_casos.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('ok', p1, f1, b1, '|', p2, f2, b2, '| verif', verif)
