"""Casos que se ejecutan en el navegador (Playwright): vista previa, visitante, historial con HTML y pantallas de 360 px."""
import os, tempfile
from marco import caso, ejemplos, png, pdf, BASE

TMP = tempfile.mkdtemp(prefix='blz_ui_')


def archivo(nombre, contenido):
    ruta = os.path.join(TMP, nombre)
    with open(ruta, 'wb') as f:
        f.write(contenido)
    return ruta


def entrar(ctx, pg, correo='rosa.diaz@correo.test', clave='Blz2026clave', volver='/'):
    pg.goto(f'{BASE}/login.html?volver={volver}')
    pg.fill('#correo', correo); pg.fill('#contrasena', clave); pg.click('#ingresar')
    pg.wait_for_load_state('networkidle')


def producto_id(ctx, nombre):
    return ctx.productos()[nombre]['id']


def caja(pg, sel):
    return pg.eval_on_selector(sel, 'e => { const r = e.getBoundingClientRect(); return {x: r.x, y: r.y, w: r.width, h: r.height}; }')


def interior(pg, sel):
    return pg.eval_on_selector(sel, 'e => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); '
                                    'const b = parseFloat(cs.borderLeftWidth); return {x: r.x + b, y: r.y + b, w: e.clientWidth, h: e.clientHeight}; }')


@caso('TC-066')
def preview_taza(ctx):
    pg = ctx.pagina()
    pg.goto(f'{BASE}/producto.html?id={producto_id(ctx, "Taza blanca")}'); pg.wait_for_selector('#unitario')
    ctx.ev.prep('Navegador 1280 × 900 en la página de la taza blanca')
    pg.set_input_files('#archivo', archivo('logo_cumple.png', png(2000, 1500)))
    pg.fill('#texto', 'Feliz cumple, Ana'); pg.wait_for_timeout(600)
    a, i, t = interior(pg, '#area'), caja(pg, '#prev-img'), caja(pg, '#prev-texto')
    dentro = i['x'] >= a['x'] - 0.5 and i['y'] >= a['y'] - 0.5 and i['x'] + i['w'] <= a['x'] + a['w'] + 0.5 and i['y'] + i['h'] <= a['y'] + a['h'] + 0.5
    ctx.ev.ver('El diseño se muestra dentro del área de impresión', dentro and i['w'] > 0, f'imagen {i["w"]:.0f} × {i["h"]:.0f} px dentro de un área de {a["w"]} × {a["h"]} px')
    centrado = abs((t['x'] + t['w'] / 2) - (a['x'] + a['w'] / 2)) <= 2
    ctx.ev.ver('El texto aparece debajo del diseño y centrado', t['y'] >= i['y'] + i['h'] - 0.5 and centrado and pg.inner_text('#prev-texto') == 'Feliz cumple, Ana', pg.inner_text('#prev-texto'))
    nota = pg.inner_text('#nota-preview')
    ctx.ev.ver('Muestra la nota "Vista previa referencial; los colores pueden variar ligeramente"', nota == 'Vista previa referencial; los colores pueden variar ligeramente', nota)
    ctx.captura(pg, 'vista_previa_taza')


@ejemplos({'TC-067': dict(w=1600, h=800, esp=(800, 400)), 'TC-068': dict(w=3000, h=1500, esp=(800, 400)), 'TC-069': dict(w=1500, h=1500, esp=(400, 400))})
def proporcion(ctx, w, h, esp):
    pg = ctx.pagina()
    pg.goto(f'{BASE}/producto.html?id={producto_id(ctx, "Taza blanca")}'); pg.wait_for_selector('#unitario')
    a = interior(pg, '#area')
    ctx.ev.ver('El área de impresión mide 800 × 400 px en pantalla', (a['w'], a['h']) == (800, 400), f'{a["w"]} × {a["h"]}')
    pg.set_input_files('#archivo', archivo(f'img_{w}x{h}.png', png(w, h))); pg.wait_for_timeout(500)
    i = caja(pg, '#prev-img')
    ok = abs(i['w'] - esp[0]) <= 1 and abs(i['h'] - esp[1]) <= 1
    ctx.ev.ver(f'La imagen de {w} × {h} px se muestra a {esp[0]} × {esp[1]} px sin deformarse', ok and abs(i['w'] / i['h'] - w / h) < 0.01, f'{i["w"]:.0f} × {i["h"]:.0f} px')
    ctx.captura(pg, f'proporcion_{w}x{h}')


@caso('TC-070')
def pdf_y_html(ctx):
    pg = ctx.pagina()
    pg.goto(f'{BASE}/producto.html?id={producto_id(ctx, "Taza blanca")}'); pg.wait_for_selector('#unitario')
    dialogos = []
    pg.on('dialog', lambda d: (dialogos.append(d.message), d.dismiss()))
    pg.set_input_files('#archivo', archivo('arte.pdf', pdf())); pg.wait_for_timeout(300)
    aviso = pg.is_visible('#prev-pdf') and 'La vista previa no está disponible para PDF' in pg.inner_text('#prev-pdf')
    ctx.ev.ver('Se muestra el aviso "La vista previa no está disponible para PDF"', aviso, pg.inner_text('#prev-pdf'))
    pg.fill('#texto', '<b>Hola</b>'); pg.wait_for_timeout(900)
    err = pg.inner_text('#error-texto')
    ctx.ev.ver('La respuesta es 422 TEXTO_INVALIDO', '422 TEXTO_INVALIDO' in err, err)
    etiquetas = pg.eval_on_selector('#prev-texto', 'e => e.children.length')
    ctx.ev.ver('No se interpreta ninguna etiqueta (el texto se muestra literal)', etiquetas == 0 and pg.inner_text('#prev-texto') == '<b>Hola</b>' and not dialogos, f'elementos hijos: {etiquetas}')
    ctx.captura(pg, 'pdf_y_texto_html')


@caso('TC-071')
def cambios_rapidos(ctx):
    pg = ctx.pagina()
    pg.goto(f'{BASE}/producto.html?id={producto_id(ctx, "Polo")}'); pg.wait_for_selector('#unitario')
    pg.set_input_files('#archivo', archivo('logo.png', png(1600, 1600)))
    import time
    t0 = time.time()
    for color in ('celeste', 'rosado', 'gris claro'):
        pg.select_option('#attr-color', color)
    ctx.ev.prep(f'Tres cambios de color en {time.time() - t0:.2f} s: celeste → rosado → gris claro')
    pg.wait_for_timeout(400)
    dc = pg.get_attribute('#lienzo', 'data-color'); fondo = pg.eval_on_selector('#lienzo', 'e => getComputedStyle(e).backgroundColor')
    ctx.ev.ver('La vista previa final muestra el polo gris claro con su diseño', dc == 'gris claro' and fondo == 'rgb(217, 217, 217)' and pg.is_visible('#prev-img'), f'{dc} — {fondo}')
    ctx.captura(pg, 'polo_gris_claro')


@caso('TC-035')
def visitante_carrito(ctx):
    pg = ctx.pagina()
    pid = producto_id(ctx, 'Polo')
    pg.goto(f'{BASE}/producto.html?id={pid}'); pg.wait_for_selector('#unitario')
    pg.fill('#cantidad', '12'); pg.wait_for_timeout(500)
    ctx.ev.prep(f'Visitante cotizó 12 polos: total {pg.inner_text("#total")}')
    ctx.captura(pg, 'visitante_cotiza')
    pg.click('#agregar'); pg.wait_for_url('**/login.html*')
    ctx.ev.ver('Al pulsar "Agregar al carrito" la interfaz lo lleva al inicio de sesión', '/login.html' in pg.url, pg.url.replace(BASE, ''))
    pg.fill('#correo', 'rosa.diaz@correo.test'); pg.fill('#contrasena', 'Blz2026clave'); pg.click('#ingresar')
    pg.wait_for_url(f'**/producto.html?id={pid}*'); pg.wait_for_selector('#total')
    pg.wait_for_timeout(400)
    ctx.ev.ver('Al iniciar sesión vuelve al mismo producto con la cotización', pg.input_value('#cantidad') == '12' and pg.inner_text('#total') == 'S/ 378.00', f'{pg.url.replace(BASE, "")} — cantidad {pg.input_value("#cantidad")}, total {pg.inner_text("#total")}')
    ctx.captura(pg, 'vuelve_con_cotizacion')


@caso('TC-169')
def ajeno_y_html(ctx):
    rosa, adm = ctx.rosa(), ctx.admin()
    c = ctx.llevar_a(rosa, adm, 'Diseño en revisión')
    ctx.accion_admin(adm, c, 'observar', comentario='<script>alert(1)</script> revisa el logo')
    r = ctx.carlos(registrar=True).get(f'/api/pedidos/{c}')
    ctx.ev.ver(f'Carlos abre {c}: 404 NO_ENCONTRADO', r.status_code == 404, r.status_code)
    pg = ctx.pagina()
    dialogos = []
    pg.on('dialog', lambda d: (dialogos.append(d.message), d.dismiss()))
    entrar(ctx, pg, volver=f'/pedido.html?codigo={c}')
    pg.wait_for_selector('#timeline'); pg.wait_for_timeout(500)
    textos = pg.eval_on_selector_all('.comentario', 'es => es.map(e => e.textContent)')
    scripts = pg.eval_on_selector('#timeline', 'e => e.querySelectorAll("script").length')
    ctx.ev.ver('El comentario se muestra como texto', '<script>alert(1)</script> revisa el logo' in textos, textos)
    ctx.ev.ver('No se ejecuta ningún script', scripts == 0 and not dialogos, f'etiquetas script: {scripts}; diálogos: {len(dialogos)}')
    ctx.captura(pg, 'historial_con_html')


@caso('TC-199')
def pantallas_360(ctx):
    rosa, adm = ctx.rosa(), ctx.admin()
    c = ctx.llevar_a(rosa, adm, 'Pago por validar')
    ctx.agregar(rosa, 'Taza blanca', 12)
    pg = ctx.pagina(360, 740)
    entrar(ctx, pg)
    rutas = [('catalogo', '/'), ('detalle', f'/producto.html?id={producto_id(ctx, "Taza blanca")}'), ('carrito', '/carrito.html'),
             ('mis_pedidos', '/pedidos.html'), ('pedido', f'/pedido.html?codigo={c}')]
    for nombre, ruta in rutas:
        pg.goto(BASE + ruta); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(300)
        sw = pg.evaluate('document.documentElement.scrollWidth')
        boton = {'carrito': '#confirmar', 'detalle': '#agregar'}.get(nombre)
        vis = pg.is_visible(boton) if boton else True
        ctx.ev.ver(f'{nombre}: sin desplazamiento horizontal (ancho del documento ≤ 360 px)' + (' y botón principal visible' if boton else ''), sw <= 360 and vis, f'{sw} px')
        ctx.captura(pg, f'360_{nombre}')
    pg2 = ctx.pagina(360, 740)
    entrar(ctx, pg2, 'admin@blzsublimacion.test', 'Blz2026Admin', '/admin.html')
    pg2.wait_for_selector('#resumen .tarjeta'); pg2.wait_for_timeout(500)
    sw = pg2.evaluate('document.documentElement.scrollWidth')
    ctx.ev.ver('panel: sin desplazamiento horizontal (ancho del documento ≤ 360 px)', sw <= 360, f'{sw} px')
    ctx.captura(pg2, '360_panel')
