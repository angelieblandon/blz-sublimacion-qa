"""Casos de HU-001 a HU-011 (cuentas, acceso, catálogo, archivos, cotización y carrito)."""
import threading
from marco import caso, ejemplos, png, jpg, pdf, EJECUTABLE, GIF


def cod(r):
    try:
        return r.json().get('codigo')
    except ValueError:
        return None


def simultaneo(*funciones):
    """Ejecuta funciones a la vez (barrera) y devuelve sus resultados en orden."""
    barrera, res = threading.Barrier(len(funciones)), [None] * len(funciones)
    def correr(i, f):
        barrera.wait()
        res[i] = f()
    hilos = [threading.Thread(target=correr, args=(i, f)) for i, f in enumerate(funciones)]
    [h.start() for h in hilos]
    [h.join() for h in hilos]
    return res


DATOS_ROSA = {'nombres': 'Rosa', 'apellidos': 'Díaz Quispe', 'correo': 'rosa.diaz@correo.test', 'celular': '987654321',
              'contrasena': 'Blz2026clave', 'consentimiento': True}

# ------------------------------------------------------------ HU-001 Registro

@caso('TC-001')
def registro_exitoso(ctx):
    ctx.t('POST', '/__test__/reset', {'solo_admin': True}, 'Base reiniciada sin clientes (solo la cuenta de la administradora)')
    v = ctx.visitante()
    r = v.post('/api/registro', DATOS_ROSA)
    ctx.ev.ver('Responde 201', r.status_code == 201, r.status_code)
    ctx.ev.ver('La cuenta queda con el rol "cliente"', r.json().get('usuario', {}).get('rol') == 'cliente', r.json().get('usuario'))
    s = v.get('/api/sesion')
    ctx.ev.ver('La sesión queda iniciada (GET /api/sesion = 200 con su correo)', s.status_code == 200 and s.json()['usuario']['correo'] == 'rosa.diaz@correo.test', s.status_code)


@ejemplos({'TC-002': dict(cl='Blz2026', cel='987654321', st=422, c='CONTRASENA_INVALIDA'),
           'TC-003': dict(cl='Blz20260', cel='987654321', st=201, c=None),
           'TC-004': dict(cl='abcdefgh', cel='987654321', st=422, c='CONTRASENA_INVALIDA'),
           'TC-005': dict(cl='B1' + 'a' * 62, cel='987654321', st=201, c=None),
           'TC-006': dict(cl='B1' + 'a' * 63, cel='987654321', st=422, c='CONTRASENA_INVALIDA'),
           'TC-007': dict(cl='Blz2026clave', cel='98765432', st=422, c='CELULAR_INVALIDO'),
           'TC-008': dict(cl='Blz2026clave', cel='9876543210', st=422, c='CELULAR_INVALIDO'),
           'TC-009': dict(cl='Blz2026clave', cel='887654321', st=422, c='CELULAR_INVALIDO')})
def registro_fronteras(ctx, cl, cel, st, c):
    ctx.ev.nota(f'Contraseña de {len(cl)} caracteres; celular de {len(cel)} dígitos')
    r = ctx.visitante().post('/api/registro', {**DATOS_ROSA, 'correo': f'{ctx.tc.lower()}@correo.test', 'contrasena': cl, 'celular': cel})
    ctx.ev.ver(f'Responde {st}' + (f' {c}' if c else ''), r.status_code == st and (c is None or cod(r) == c), f'{r.status_code} {cod(r) or ""}')


@caso('TC-010')
def correo_mayusculas(ctx):
    r = ctx.visitante().post('/api/registro', {**DATOS_ROSA, 'correo': 'Rosa.Diaz@Correo.test', 'contrasena': 'OtraClave2026'})
    ctx.ev.ver('Responde 409 CORREO_REGISTRADO', r.status_code == 409 and cod(r) == 'CORREO_REGISTRADO', f'{r.status_code} {cod(r)}')
    l = ctx.visitante().login('rosa.diaz@correo.test', 'OtraClave2026')
    ctx.ev.ver('No se creó otra cuenta: la contraseña del intento no sirve (401)', l.status_code == 401, l.status_code)


@caso('TC-011')
def doble_envio_rol(ctx):
    datos = {**DATOS_ROSA, 'nombres': 'Lucía', 'apellidos': 'Ramos Vera', 'correo': 'lucia.ramos@correo.test', 'celular': '945678123', 'rol': 'administradora'}
    v1, v2 = ctx.visitante(), ctx.visitante()
    r1, r2 = simultaneo(lambda: v1.post('/api/registro', datos), lambda: v2.post('/api/registro', datos))
    estados = sorted([r1.status_code, r2.status_code])
    ctx.ev.ver('Una petición responde 201 y la otra 409 CORREO_REGISTRADO', estados == [201, 409], estados)
    ganador = v1 if r1.status_code == 201 else v2
    rol = ganador.get('/api/sesion').json()['usuario']['rol']
    ctx.ev.ver('La cuenta tiene el rol "cliente" (el campo rol enviado se ignoró)', rol == 'cliente', rol)
    p = ganador.get('/api/admin/pedidos')
    ctx.ev.ver('La cuenta no entra al panel (403)', p.status_code == 403, p.status_code)


@caso('TC-012')
def sin_consentimiento(ctx):
    r = ctx.visitante().post('/api/registro', {**DATOS_ROSA, 'correo': 'nueva@correo.test', 'consentimiento': False})
    ctx.ev.ver('Responde 422 CONSENTIMIENTO_REQUERIDO', r.status_code == 422 and cod(r) == 'CONSENTIMIENTO_REQUERIDO', f'{r.status_code} {cod(r)}')

# ------------------------------------------------------------ HU-002 Sesión

@caso('TC-013')
def login_logout(ctx):
    c = ctx.visitante(); c.actor = 'Rosa (clienta)'
    r = c.login('rosa.diaz@correo.test', 'Blz2026clave')
    sc = r.headers.get('set-cookie', '')
    ctx.ev.ver('Responde 200', r.status_code == 200, r.status_code)
    ctx.ev.ver('La cookie de sesión es HttpOnly, Secure y SameSite', all(x in sc for x in ('HttpOnly', 'Secure', 'SameSite')), sc.split(',')[0])
    c.post('/api/logout')
    g = c.get('/api/pedidos')
    ctx.ev.ver('Tras cerrar sesión, "Mis pedidos" responde 401 NO_AUTENTICADO', g.status_code == 401 and cod(g) == 'NO_AUTENTICADO', f'{g.status_code} {cod(g)}')


def fallar(c, n):
    for _ in range(n):
        c.login('rosa.diaz@correo.test', 'Incorrecta2026')


@ejemplos({'TC-014': dict(caso_='4'), 'TC-015': dict(caso_='5'), 'TC-016': dict(caso_='1459'), 'TC-017': dict(caso_='1500'),
           'TC-018': dict(caso_='2959'), 'TC-019': dict(caso_='3000')})
def bloqueo_inactividad(ctx, caso_):
    c = ctx.visitante(); c.actor = 'Rosa (clienta)'
    if caso_ == '4':
        fallar(c, 4)
        r = c.login('rosa.diaz@correo.test', 'Blz2026clave')
        ctx.ev.ver('Tras 4 fallos, la contraseña correcta responde 200', r.status_code == 200, r.status_code)
        fallar(c, 4)
        r2 = c.login('rosa.diaz@correo.test', 'Blz2026clave')
        ctx.ev.ver('El conteo volvió a 0: otros 4 fallos no bloquean (200)', r2.status_code == 200, r2.status_code)
    elif caso_ == '5':
        fallar(c, 5)
        r = c.login('rosa.diaz@correo.test', 'Blz2026clave')
        ctx.ev.ver('Tras 5 fallos, la contraseña correcta responde 423 CUENTA_BLOQUEADA', r.status_code == 423 and cod(r) == 'CUENTA_BLOQUEADA', f'{r.status_code} {cod(r)}')
    elif caso_ in ('1459', '1500'):
        fallar(c, 5)
        seg = 14 * 60 + 59 if caso_ == '1459' else 15 * 60
        ctx.reloj(avanzar=seg, desc=f'Reloj avanzado {seg // 60}:{seg % 60:02d} min desde el bloqueo')
        r = c.login('rosa.diaz@correo.test', 'Blz2026clave')
        esp = (423, 'CUENTA_BLOQUEADA') if caso_ == '1459' else (200, None)
        ctx.ev.ver(f'Responde {esp[0]}' + (f' {esp[1]}' if esp[1] else ''), r.status_code == esp[0] and (esp[1] is None or cod(r) == esp[1]), f'{r.status_code} {cod(r) or ""}')
    else:
        c.login('rosa.diaz@correo.test', 'Blz2026clave')
        seg = 29 * 60 + 59 if caso_ == '2959' else 30 * 60
        ctx.reloj(avanzar=seg, desc=f'Reloj avanzado {seg // 60}:{seg % 60:02d} min sin actividad')
        r = c.get('/api/pedidos')
        esp = 200 if caso_ == '2959' else 401
        ctx.ev.ver(f'La petición responde {esp}' + (' NO_AUTENTICADO' if esp == 401 else ''), r.status_code == esp, f'{r.status_code} {cod(r) or ""}')


@caso('TC-020')
def mismo_mensaje(ctx):
    a = ctx.visitante().login('noexiste@correo.test', 'Blz2026clave')
    b = ctx.visitante().login('rosa.diaz@correo.test', 'Incorrecta2026')
    ctx.ev.ver('Ambos responden 401 CREDENCIALES_INVALIDAS', a.status_code == b.status_code == 401 and cod(a) == cod(b) == 'CREDENCIALES_INVALIDAS', f'{a.status_code}/{b.status_code}')
    ctx.ev.ver('El mensaje es idéntico: "Correo o contraseña incorrectos"', a.json()['mensaje'] == b.json()['mensaje'] == 'Correo o contraseña incorrectos', a.json()['mensaje'])


@caso('TC-021')
def dos_dispositivos(ctx):
    cel, pc = ctx.visitante(), ctx.visitante()
    cel.actor, pc.actor = 'Rosa en el celular', 'Rosa en la computadora'
    cel.login('rosa.diaz@correo.test', 'Blz2026clave'); pc.login('rosa.diaz@correo.test', 'Blz2026clave')
    cel.post('/api/logout')
    a, b = cel.get('/api/pedidos'), pc.get('/api/pedidos')
    ctx.ev.ver('La sesión del celular responde 401 NO_AUTENTICADO', a.status_code == 401, a.status_code)
    ctx.ev.ver('La sesión de la computadora sigue respondiendo 200', b.status_code == 200, b.status_code)

# ------------------------------------------------------------ HU-003 Recuperación

def token_recuperacion(ctx, correo):
    import re
    cs = [c for c in ctx.correos(correo) if 'Recupera' in c['asunto']]
    return re.search(r'token=([A-Za-z0-9_\-]+)', cs[-1]['cuerpo']).group(1) if cs else None


@caso('TC-022')
def recuperacion_exitosa(ctx):
    pc = ctx.rosa(); pc.actor = 'Rosa en la computadora'
    v = ctx.visitante()
    v.post('/api/recuperar', {'correo': 'rosa.diaz@correo.test'})
    tok = token_recuperacion(ctx, 'rosa.diaz@correo.test')
    ctx.ev.prep('Enlace de recuperación leído del buzón de pruebas (token enmascarado en la evidencia)')
    r = v.post('/api/restablecer', {'token': tok, 'contrasena': 'Nueva2026clave'})
    ctx.ev.ver('Responde 200', r.status_code == 200, r.status_code)
    l = ctx.visitante().login('rosa.diaz@correo.test', 'Nueva2026clave')
    ctx.ev.ver('Inicia sesión con "Nueva2026clave"', l.status_code == 200, l.status_code)
    g = pc.get('/api/pedidos')
    ctx.ev.ver('La sesión de la computadora responde 401 NO_AUTENTICADO', g.status_code == 401, g.status_code)


@ejemplos({'TC-023': dict(seg=29 * 60 + 59, st=200), 'TC-024': dict(seg=30 * 60, st=410)})
def vigencia_enlace(ctx, seg, st):
    ctx.reloj(lima='2026-12-19T10:00:00', desc='Reloj fijado a las 10:00:00 (emisión del enlace)')
    v = ctx.visitante()
    v.post('/api/recuperar', {'correo': 'rosa.diaz@correo.test'})
    tok = token_recuperacion(ctx, 'rosa.diaz@correo.test')
    ctx.reloj(avanzar=seg)
    r = v.post('/api/restablecer', {'token': tok, 'contrasena': 'Nueva2026clave'})
    ctx.ev.ver(f'Responde {st}' + (' ENLACE_VENCIDO' if st == 410 else ''), r.status_code == st, f'{r.status_code} {cod(r) or ""}')


@caso('TC-025')
def recuperacion_negativos(ctx):
    v = ctx.visitante()
    a = v.post('/api/recuperar', {'correo': 'noexiste@correo.test'})
    b = v.post('/api/recuperar', {'correo': 'rosa.diaz@correo.test'})
    ctx.ev.ver('1) Correo inexistente: 200 con el mismo mensaje', a.status_code == 200 and a.json() == b.json(), a.json().get('mensaje'))
    ctx.ev.ver('1) No se envía ningún correo a la dirección inexistente', len(ctx.correos('noexiste@correo.test')) == 0, len(ctx.correos('noexiste@correo.test')))
    tok = token_recuperacion(ctx, 'rosa.diaz@correo.test')
    v.post('/api/restablecer', {'token': tok, 'contrasena': 'Nueva2026clave'})
    r2 = v.post('/api/restablecer', {'token': tok, 'contrasena': 'Otra2026clave'})
    ctx.ev.ver('2) Enlace ya usado: 410 ENLACE_VENCIDO', r2.status_code == 410, r2.status_code)
    v.post('/api/recuperar', {'correo': 'rosa.diaz@correo.test'}); t1 = token_recuperacion(ctx, 'rosa.diaz@correo.test')
    ctx.reloj(avanzar=60)
    v.post('/api/recuperar', {'correo': 'rosa.diaz@correo.test'})
    r3 = v.post('/api/restablecer', {'token': t1, 'contrasena': 'Otra2026clave'})
    ctx.ev.ver('3) Primer enlace tras pedir otro: 410 ENLACE_VENCIDO', r3.status_code == 410, r3.status_code)


@caso('TC-026')
def bloqueada_recupera(ctx):
    c = ctx.visitante(); c.actor = 'Rosa (clienta)'
    fallar(c, 5)
    b = c.login('rosa.diaz@correo.test', 'Blz2026clave')
    ctx.ev.ver('Precondición: la cuenta está bloqueada (423)', b.status_code == 423, b.status_code)
    c.post('/api/recuperar', {'correo': 'rosa.diaz@correo.test'})
    c.post('/api/restablecer', {'token': token_recuperacion(ctx, 'rosa.diaz@correo.test'), 'contrasena': 'Nueva2026clave'})
    r = c.login('rosa.diaz@correo.test', 'Nueva2026clave')
    ctx.ev.ver('Tras definir la contraseña nueva, inicia sesión de inmediato (200)', r.status_code == 200, r.status_code)

# ------------------------------------------------------------ HU-004 Acceso

def pedido_rosa_pagado(ctx):
    rosa = ctx.rosa()
    p = ctx.pedido(rosa, [('Taza blanca', 2, {})])
    pg = ctx.pagar(rosa, p['codigo'])
    return rosa, p, pg


@caso('TC-027')
def cada_rol(ctx):
    rosa, p, _ = pedido_rosa_pagado(ctx)
    r = rosa.get(f'/api/pedidos/{p["codigo"]}')
    ctx.ev.ver(f'Rosa consulta su pedido {p["codigo"]}: 200', r.status_code == 200, r.status_code)
    a = ctx.admin().get('/api/admin/pedidos')
    ctx.ev.ver('La administradora consulta el panel: 200', a.status_code == 200, a.status_code)


@ejemplos({'TC-028': dict(k='visitante'), 'TC-029': dict(k='panel'), 'TC-030': dict(k='validar'),
           'TC-031': dict(k='ajeno'), 'TC-032': dict(k='inexistente'), 'TC-033': dict(k='comprobante')})
def respuestas_rol(ctx, k):
    rosa, p, pg = pedido_rosa_pagado(ctx)
    if k == 'visitante':
        r, esp = ctx.visitante().get('/api/pedidos'), (401, 'NO_AUTENTICADO')
    elif k == 'panel':
        r, esp = rosa.get('/api/admin/pedidos'), (403, 'SIN_PERMISO')
    elif k == 'validar':
        r, esp = rosa.post(f'/api/admin/pagos/{pg["id"]}/validar', {}), (403, 'SIN_PERMISO')
    elif k == 'ajeno':
        r, esp = ctx.carlos().get(f'/api/pedidos/{p["codigo"]}'), (404, 'NO_ENCONTRADO')
    elif k == 'inexistente':
        r, esp = ctx.carlos().get('/api/pedidos/BLZ-2026-999999'), (404, 'NO_ENCONTRADO')
    else:
        comp = ctx.ver_admin(ctx.admin(), p['codigo'])['pagos'][0]['comprobante_id']
        r, esp = ctx.carlos().get(f'/api/archivos/{comp}/enlace'), (404, 'NO_ENCONTRADO')
    ctx.ev.ver(f'Responde {esp[0]} {esp[1]}', r.status_code == esp[0] and cod(r) == esp[1], f'{r.status_code} {cod(r)}')


@caso('TC-034')
def enlace_vencido(ctx):
    ctx.reloj(lima='2026-12-19T10:00:00')
    rosa = ctx.rosa(registrar=True)
    a = rosa.subir('logo_cumple.png', png(2000, 1500)).json()
    e = rosa.get(f'/api/archivos/{a["id"]}/enlace').json()
    ok = ctx.visitante().get(e['url'])
    ctx.ev.ver('Dentro del plazo el enlace descarga el archivo (200)', ok.status_code == 200, ok.status_code)
    ctx.reloj(lima='2026-12-19T10:05:01')
    r = ctx.visitante().get(e['url'])
    ctx.ev.ver('A las 10:05:01 responde 403 ENLACE_DESCARGA_VENCIDO', r.status_code == 403 and cod(r) == 'ENLACE_DESCARGA_VENCIDO', f'{r.status_code} {cod(r)}')
    d = ctx.visitante().get('/archivos/' + 'a' * 24 + '.png')
    ctx.ev.ver('La ruta directa del archivo sin firma responde 403', d.status_code == 403, d.status_code)

# ------------------------------------------------------------ HU-005 Catálogo

@caso('TC-036')
def catalogo(ctx):
    v = ctx.visitante()
    r = v.get('/api/productos').json()
    ps = r['productos']
    ctx.ev.ver('El catálogo muestra 9 productos activos', len(ps) == 9, len(ps))
    ctx.ev.ver('Cada tarjeta tiene nombre y precio "Desde"', all(p['nombre'] and p['precio_desde'] for p in ps), [p['nombre'] for p in ps])
    tom = next(p for p in ps if p['nombre'] == 'Tomatodo')
    ctx.ev.ver('El tomatodo muestra "Desde S/ 32.00"', tom['precio_desde'] == '32.00', tom['precio_desde'])
    polo = v.get(f'/api/productos/{next(p["id"] for p in ps if p["nombre"] == "Polo")}').json()
    ctx.ev.ver('El polo tiene tallas S, M, L, XL', polo['atributos']['talla'] == ['S', 'M', 'L', 'XL'], polo['atributos']['talla'])
    ctx.ev.ver('El polo tiene colores blanco, gris claro, celeste y rosado', polo['atributos']['color'] == ['blanco', 'gris claro', 'celeste', 'rosado'], polo['atributos']['color'])
    ctx.ev.ver('El detalle muestra área de impresión y precio S/ 35.00', polo['area_impresion'] and polo['precio_desde'] == '35.00', polo['area_impresion'])


@ejemplos({'TC-037': dict(stock=0, estado='Agotado'), 'TC-038': dict(stock=1, estado='Disponible')})
def disponibilidad(ctx, stock, estado):
    ctx.fijar_stock(ctx.admin(), 'Taza mágica 11 oz', stock)
    pid = next(p['id'] for p in ctx.visitante().get('/api/productos', registrar=False).json()['productos'] if p['nombre'] == 'Taza mágica')
    r = ctx.visitante().get(f'/api/productos/{pid}').json()
    ctx.ev.ver(f'El producto se muestra como "{estado}"', r['estado'] == estado, r['estado'])


@caso('TC-039')
def desactivado_url(ctx):
    adm = ctx.admin(registrar=False)
    pid = ctx.productos()['Lámina de metal']['id']
    adm.patch(f'/api/admin/productos/{pid}', {'activo': False})
    r = ctx.visitante().get(f'/api/productos/{pid}')
    ctx.ev.ver('La URL del detalle responde 404 NO_ENCONTRADO', r.status_code == 404, r.status_code)
    nombres = [p['nombre'] for p in ctx.visitante().get('/api/productos').json()['productos']]
    ctx.ev.ver('No aparece en el catálogo', 'Lámina de metal' not in nombres, nombres)


@caso('TC-040')
def stock_se_acaba(ctx):
    adm = ctx.admin()
    ctx.fijar_stock(adm, 'Polo blanco M', 1)
    rosa = ctx.rosa()
    pid = ctx.productos()['Polo']['id']
    det = rosa.get(f'/api/productos/{pid}').json()
    v = next(x for x in det['variantes'] if x['atributos'] == {'color': 'blanco', 'talla': 'M'})
    ctx.ev.ver('Rosa ve el polo blanco M disponible con stock 1', v['disponible'] and v['stock'] == 1, v['stock'])
    carlos = ctx.carlos()
    ctx.pedido(carlos, [('Polo', 1, {'color': 'blanco', 'talla': 'M'})], receptor='Carlos Quispe')
    r = ctx.agregar(rosa, 'Polo', 1, registrar=True, color='blanco', talla='M')
    ctx.ev.ver('Al agregar, Rosa recibe 409 STOCK_INSUFICIENTE', r.status_code == 409 and cod(r) == 'STOCK_INSUFICIENTE', f'{r.status_code} {cod(r)}')

# ------------------------------------------------------------ HU-006 Productos y precios

@caso('TC-041')
def crear_variante_precio(ctx):
    rosa = ctx.rosa()
    p = ctx.pedido(rosa, [('Taza blanca', 1, {})])
    adm = ctx.admin()
    ins = ctx.insumo(adm, 'Polo celeste L')
    r = adm.post('/api/admin/variantes', {'producto_id': ctx.productos()['Polo']['id'], 'atributos': {'color': 'celeste', 'talla': 'L'},
                                          'precio': '35.00', 'insumo_id': ins['id']})
    ctx.ev.ver('Crear "Polo — celeste — L" responde 201', r.status_code == 201, r.status_code)
    vid = ctx.variante('Taza blanca')
    adm.patch(f'/api/admin/variantes/{vid}', {'precio': '24.00'})
    det = ctx.visitante().get(f'/api/productos/{ctx.productos()["Taza blanca"]["id"]}').json()
    ctx.ev.ver('El catálogo muestra la taza blanca a S/ 24.00', det['precio_desde'] == '24.00', det['precio_desde'])
    ped = rosa.get(f'/api/pedidos/{p["codigo"]}').json()
    ctx.ev.ver(f'El pedido {p["codigo"]} conserva S/ 22.00', ped['lineas'][0]['precio_base'] == '22.00' and ped['total'] == '22.00', ped['lineas'][0]['precio_base'])


@ejemplos({'TC-042': dict(precio='0.00', st=422), 'TC-043': dict(precio='0.01', st=200), 'TC-044': dict(precio='9999.99', st=200),
           'TC-045': dict(precio='10000.00', st=422), 'TC-046': dict(precio='12.345', st=422)})
def precio_fronteras(ctx, precio, st):
    adm = ctx.admin()
    r = adm.patch(f'/api/admin/variantes/{ctx.variante("Taza blanca")}', {'precio': precio})
    ok = r.status_code == st and (st == 200 or cod(r) == 'PRECIO_INVALIDO')
    ctx.ev.ver(f'Responde {st}' + (' PRECIO_INVALIDO' if st == 422 else ''), ok, f'{r.status_code} {cod(r) or ""}')


@caso('TC-047')
def variante_no_sublimable(ctx):
    adm = ctx.admin()
    pid, ins = ctx.productos()['Polo']['id'], ctx.insumo(adm, 'Polo blanco M')['id']
    r1 = adm.post('/api/admin/variantes', {'producto_id': pid, 'atributos': {'color': 'negro', 'talla': 'M'}, 'precio': '35.00', 'insumo_id': ins})
    ctx.ev.ver('"Polo — negro — M" responde 422 VARIANTE_NO_SUBLIMABLE', r1.status_code == 422 and cod(r1) == 'VARIANTE_NO_SUBLIMABLE', f'{r1.status_code} {cod(r1)}')
    r2 = adm.post('/api/admin/variantes', {'producto_id': pid, 'atributos': {'color': 'blanco', 'talla': 'M'}, 'precio': '35.00', 'insumo_id': ins})
    ctx.ev.ver('"Polo — blanco — M" por segunda vez responde 409 VARIANTE_DUPLICADA', r2.status_code == 409 and cod(r2) == 'VARIANTE_DUPLICADA', f'{r2.status_code} {cod(r2)}')


@caso('TC-048')
def precio_mientras_confirma(ctx):
    rosa = ctx.rosa(registrar=True)
    ctx.agregar(rosa, 'Taza blanca', 1)
    c1 = rosa.get('/api/carrito').json()
    ctx.ev.ver('El carrito muestra la taza a S/ 22.00', c1['lineas'][0]['precio_base'] == '22.00', c1['lineas'][0]['precio_base'])
    ctx.admin().patch(f'/api/admin/variantes/{ctx.variante("Taza blanca")}', {'precio': '24.00'})
    c2 = rosa.get('/api/carrito').json()
    ctx.ev.ver('Antes de confirmar, la pantalla muestra el precio actualizado S/ 24.00', c2['lineas'][0]['precio_base'] == '24.00', c2['lineas'][0]['precio_base'])
    p = rosa.post('/api/pedidos', {'receptor': 'Rosa Díaz', 'celular': '987654321', 'modalidad': 'recojo'}).json()
    ctx.ev.ver('El pedido se crea con S/ 24.00', p['lineas'][0]['precio_base'] == '24.00' and p['total'] == '24.00', p['total'])

# ------------------------------------------------------------ HU-007 Stock

def stock(ctx, adm, nombre):
    return ctx.insumo(adm, nombre)['stock']


@caso('TC-049')
def descuento_devolucion(ctx):
    adm = ctx.admin()
    ctx.fijar_stock(adm, 'Taza blanca 11 oz', 30, 10)
    rosa = ctx.rosa(registrar=True)
    p = ctx.pedido(rosa, [('Taza blanca', 12, {})], registrar=True)
    s1 = stock(ctx, adm, 'Taza blanca 11 oz')
    ctx.ev.ver('Al confirmar 12 tazas el stock queda en 18', s1 == 18, s1)
    rosa.post(f'/api/pedidos/{p["codigo"]}/cancelar', {'motivo': 'Ya no lo necesito'})
    s2 = stock(ctx, adm, 'Taza blanca 11 oz')
    ctx.ev.ver('Al cancelar el stock vuelve a 30', s2 == 30, s2)


@ejemplos({'TC-050': dict(ini=21, q=11, fin=10, alertas=0), 'TC-051': dict(ini=21, q=12, fin=9, alertas=1),
           'TC-052': dict(ini=9, q=1, fin=8, alertas=1)})
def alerta_minimo(ctx, ini, q, fin, alertas):
    adm = ctx.admin()
    ctx.fijar_stock(adm, 'Taza blanca 11 oz', ini, 10)
    antes = len(adm.get('/api/admin/alertas', registrar=False).json()['alertas'])
    ctx.ev.prep(f'Alertas registradas antes del pedido: {antes}')
    rosa = ctx.rosa()
    ctx.pedido(rosa, [('Taza blanca', q, {})], registrar=True)
    s = stock(ctx, adm, 'Taza blanca 11 oz')
    al = adm.get('/api/admin/alertas').json()['alertas']
    ctx.ev.ver(f'El stock queda en {fin}', s == fin, s)
    nuevas = len(al) - antes
    esperado = 1 if (ini >= 10 and fin < 10) else 0
    ctx.ev.ver('Se emite una alerta' if esperado else 'No se emite una alerta nueva', nuevas == esperado, f'alertas nuevas: {nuevas}; total: {len(al)}')


@caso('TC-053')
def cancelacion_automatica(ctx):
    adm = ctx.admin()
    s0 = stock(ctx, adm, 'Polo blanco M')
    rosa = ctx.rosa()
    p = ctx.pedido(rosa, [('Polo', 5, {'color': 'blanco', 'talla': 'M'})], registrar=True)
    ctx.reloj(lima='2026-12-21T08:59:59')
    rosa, adm = ctx.rosa(), ctx.admin()   # las sesiones anteriores vencieron por inactividad (D-06): vuelven a ingresar
    a = rosa.get(f'/api/pedidos/{p["codigo"]}').json()
    ctx.ev.ver('A las 08:59:59 del 21/12 sigue en "Pendiente de pago"', a['estado'] == 'Pendiente de pago', a['estado'])
    ctx.reloj(lima='2026-12-21T09:00:00')
    b = rosa.get(f'/api/pedidos/{p["codigo"]}').json()
    ctx.ev.ver('A las 09:00 del 21/12 pasa a "Cancelado" por el sistema', b['estado'] == 'Cancelado' and b['eventos'][-1]['usuario'] == 'Sistema', f'{b["estado"]} — {b["eventos"][-1]["usuario"]}')
    s = stock(ctx, adm, 'Polo blanco M')
    ctx.ev.ver('El stock del polo blanco M aumenta en 5 (vuelve al inicial)', s == s0, f'{s} (inicial {s0})')


@caso('TC-054')
def ultimas_unidades(ctx):
    adm = ctx.admin()
    ctx.fijar_stock(adm, 'Gorra visera negra', 3)
    rosa, carlos = ctx.rosa(), ctx.carlos()
    ctx.agregar(rosa, 'Gorra', 3, visera='negra'); ctx.agregar(carlos, 'Gorra', 3, visera='negra')
    cuerpo = {'receptor': 'Cliente', 'celular': '987654321', 'modalidad': 'recojo'}
    r1, r2 = simultaneo(lambda: rosa.post('/api/pedidos', cuerpo), lambda: carlos.post('/api/pedidos', cuerpo))
    ctx.ev.ver('Un pedido se crea con 201 y el otro responde 409 STOCK_INSUFICIENTE',
               sorted([r1.status_code, r2.status_code]) == [201, 409] and 'STOCK_INSUFICIENTE' in (cod(r1), cod(r2)), [r1.status_code, r2.status_code])
    s = stock(ctx, adm, 'Gorra visera negra')
    ctx.ev.ver('El stock queda en 0, nunca negativo', s == 0, s)

# ------------------------------------------------------------ HU-008 Diseño y texto

@caso('TC-055')
def subir_valido(ctx):
    rosa = ctx.rosa(registrar=True)
    a = rosa.subir('logo_cumple.png', png(2000, 1500, total_bytes=2_000_000))
    ctx.ev.ver('La carga responde 201 (PNG de 2000 × 1500 px, 2 000 000 bytes)', a.status_code == 201 and a.json()['ancho'] == 2000, a.status_code)
    r = rosa.post('/api/carrito/lineas', {'variante_id': ctx.variante('Taza blanca'), 'cantidad': 1, 'archivo_id': a.json()['id'], 'texto': 'Feliz cumple, Ana'})
    ctx.ev.ver('La personalización con el texto "Feliz cumple, Ana" responde 201', r.status_code == 201, r.status_code)
    ctx.ev.ver('El diseño y el texto quedan asociados a la línea', r.json()['lineas'][0]['archivo_id'] == a.json()['id'] and r.json()['lineas'][0]['texto'] == 'Feliz cumple, Ana', r.json()['lineas'][0]['texto'])


T30 = 'Feliz cumpleaños querida Ana 2'
@ejemplos({'TC-056': dict(arch=('diseño.png', 'png', 1499, 1000), texto='', st=422, c='RESOLUCION_INSUFICIENTE'),
           'TC-057': dict(arch=('diseño.png', 'png', 1500, 1000), texto='', st=201, c=None),
           'TC-058': dict(arch=('diseño.pdf', 'pdf', 10_485_760, 0), texto='', st=201, c=None),
           'TC-059': dict(arch=('diseño.pdf', 'pdf', 10_485_761, 0), texto='', st=422, c='ARCHIVO_MUY_GRANDE'),
           'TC-060': dict(arch=('diseño.png', 'png', 1500, 1000), texto=T30, st=201, c=None),
           'TC-061': dict(arch=('diseño.png', 'png', 1500, 1000), texto=T30 + 'x', st=422, c='TEXTO_INVALIDO'),
           'TC-062': dict(arch=('diseño.png', 'png', 1500, 1000), texto='   Ana   ', st=201, c=None),
           'TC-063': dict(arch=('diseño.png', 'png', 1500, 1000), texto='Ana 🎉', st=422, c='TEXTO_INVALIDO')})
def archivo_texto(ctx, arch, texto, st, c):
    rosa = ctx.rosa()
    nombre, tipo, a, b = arch
    contenido = png(a, b) if tipo == 'png' else pdf(a)
    ctx.ev.nota(f'Archivo: {nombre}, {len(contenido)} bytes' + (f', {a} × {b} px' if tipo == 'png' else '') + f'; texto de {len(texto)} caracteres ({len(texto.strip())} tras recortar)')
    s = rosa.subir(nombre, contenido)
    if s.status_code != 201:
        ctx.ev.ver(f'Responde {st} {c}', s.status_code == st and cod(s) == c, f'{s.status_code} {cod(s)}')
        return
    r = rosa.post('/api/carrito/lineas', {'variante_id': ctx.variante('Taza blanca'), 'cantidad': 1, 'archivo_id': s.json()['id'], 'texto': texto})
    ctx.ev.ver(f'Responde {st}' + (f' {c}' if c else ''), r.status_code == st and (c is None or cod(r) == c), f'{r.status_code} {cod(r) or ""}')
    if st == 201 and texto.strip() == 'Ana':
        ctx.ev.ver('Se guarda "Ana"', r.json()['lineas'][0]['texto'] == 'Ana', r.json()['lineas'][0]['texto'])


@caso('TC-064')
def archivos_maliciosos(ctx):
    rosa = ctx.rosa()
    for nombre, cont, esp in [('foto.png', EJECUTABLE, 'FORMATO_NO_PERMITIDO'), ('vacio.jpg', b'', 'ARCHIVO_INVALIDO'), ('arte.gif', GIF, 'FORMATO_NO_PERMITIDO')]:
        r = rosa.subir(nombre, cont)
        ctx.ev.ver(f'{nombre}: 422 {esp}', r.status_code == 422 and cod(r) == esp, f'{r.status_code} {cod(r)}')


@caso('TC-065')
def reemplazo_seguido(ctx):
    rosa = ctx.rosa()
    v1 = rosa.subir('version1.png', png(1600, 1200)).json()
    l = rosa.post('/api/carrito/lineas', {'variante_id': ctx.variante('Taza blanca'), 'cantidad': 1, 'archivo_id': v1['id']}).json()['lineas'][0]
    v2 = rosa.subir('version2.png', png(1600, 1200, (10, 10, 200))).json()
    v3 = rosa.subir('version3.png', png(1600, 1200, (10, 200, 10))).json()
    rosa.patch(f'/api/carrito/lineas/{l["id"]}', {'archivo_id': v2['id']}); rosa.patch(f'/api/carrito/lineas/{l["id"]}', {'archivo_id': v3['id']})
    c = rosa.get('/api/carrito').json()
    asoc = [x['archivo_id'] for x in c['lineas']]
    ctx.ev.ver('La personalización queda con "version3.png"', asoc == [v3['id']], asoc)
    ctx.ev.ver('Los archivos anteriores no quedan asociados a ninguna línea', v1['id'] not in asoc and v2['id'] not in asoc, asoc)

# ------------------------------------------------------------ HU-010 Cotización

@caso('TC-072')
def cotizar_20(ctx):
    r = ctx.visitante().post('/api/cotizar', {'variante_id': ctx.variante('Polo', color='blanco', talla='M'), 'cantidad': 20}).json()
    ctx.ev.ver('Unitario S/ 31.50, descuento 10 % y total S/ 630.00', (r['unitario'], r['descuento_pct'], r['total']) == ('31.50', 10, '630.00'), r)


@ejemplos({'TC-073': dict(q=0, st=422, u=None, t=None), 'TC-074': dict(q=1, st=200, u='35.00', t='35.00'),
           'TC-075': dict(q=11, st=200, u='35.00', t='385.00'), 'TC-076': dict(q=12, st=200, u='31.50', t='378.00'),
           'TC-077': dict(q=49, st=200, u='31.50', t='1543.50'), 'TC-078': dict(q=50, st=200, u='29.75', t='1487.50'),
           'TC-079': dict(q=200, st=200, u='29.75', t='5950.00'), 'TC-080': dict(q=201, st=422, u=None, t=None),
           'TC-081': dict(q=2.5, st=422, u=None, t=None)})
def cotizar_fronteras(ctx, q, st, u, t):
    r = ctx.visitante().post('/api/cotizar', {'variante_id': ctx.variante('Polo', color='blanco', talla='M'), 'cantidad': q})
    if st == 422:
        ctx.ev.ver('Responde 422 CANTIDAD_FUERA_DE_RANGO', r.status_code == 422 and cod(r) == 'CANTIDAD_FUERA_DE_RANGO', f'{r.status_code} {cod(r)}')
    else:
        j = r.json()
        ctx.ev.ver(f'Responde 200 con unitario {u} y total {t}', r.status_code == 200 and j['unitario'] == u and j['total'] == t, f'{r.status_code} {j.get("unitario")} {j.get("total")}')


@caso('TC-082')
def precio_manipulado(ctx):
    r = ctx.visitante().post('/api/cotizar', {'variante_id': ctx.variante('Polo', color='blanco', talla='M'), 'cantidad': 12, 'precio_unitario': 1.00}).json()
    ctx.ev.ver('El servidor ignora "precio_unitario": 1.00 y responde unitario 31.50 y total 378.00', (r['unitario'], r['total']) == ('31.50', '378.00'), r)


def producto_prueba(ctx, adm, precio, modelo):
    p = adm.post('/api/admin/productos', {'nombre': f'Producto de prueba {modelo}', 'categoria': 'Prueba', 'descripcion': 'Creado por QA'}, registrar=False).json()
    ins = ctx.insumo(adm, 'Taza blanca 11 oz')['id']
    v = adm.post('/api/admin/variantes', {'producto_id': p['id'], 'atributos': {'modelo': modelo}, 'precio': precio, 'insumo_id': ins}, registrar=False).json()
    ctx.ev.prep(f'Producto de prueba creado por la administradora: precio base S/ {precio}')
    return v['id']


@caso('TC-083')
def redondeo(ctx):
    vid = producto_prueba(ctx, ctx.admin(), '10.05', 'R1005')
    r = ctx.visitante().post('/api/cotizar', {'variante_id': vid, 'cantidad': 12}).json()
    ctx.ev.ver('Unitario S/ 9.05 (10.05 × 0.90 = 9.045 → 9.05) y total S/ 108.60', (r['unitario'], r['total']) == ('9.05', '108.60'), r)

# ------------------------------------------------------------ HU-011 Carrito

@caso('TC-084')
def carrito_dos(ctx):
    rosa = ctx.rosa(registrar=True)
    ctx.agregar(rosa, 'Taza blanca', 12, registrar=True, archivo=png(2000, 1500))
    ctx.agregar(rosa, 'Llavero', 3, registrar=True, forma='rectangular', archivo=png(1600, 1600))
    c = rosa.get('/api/carrito').json()
    tot = [l['total'] for l in c['lineas']]
    ctx.ev.ver('Dos líneas: tazas S/ 237.60 y llaveros S/ 24.00', tot == ['237.60', '24.00'], tot)
    ctx.ev.ver('Subtotal S/ 261.60 y descuento S/ 26.40', (c['subtotal'], c['descuento']) == ('261.60', '26.40'), (c['subtotal'], c['descuento']))


@ejemplos({'TC-085': dict(n=9, acc='agregar', st=201), 'TC-086': dict(n=10, acc='agregar', st=422),
           'TC-087': dict(n=1, acc='cero', st=422), 'TC-088': dict(n=1, acc='12', st=200)})
def carrito_fronteras(ctx, n, acc, st):
    rosa = ctx.rosa()
    for i in range(n):
        ctx.agregar(rosa, 'Taza blanca', 11 if acc == '12' else 1)
    ctx.ev.prep(f'Carrito con {n} línea(s)')
    if acc == 'agregar':
        r = ctx.agregar(rosa, 'Llavero', 1, registrar=True, forma='circular')
        ctx.ev.ver(f'Agregar una línea nueva responde {st}' + (' CARRITO_LLENO' if st == 422 else ''), r.status_code == st and (st == 201 or cod(r) == 'CARRITO_LLENO'), f'{r.status_code} {cod(r) or ""}')
    else:
        lid = rosa.get('/api/carrito', registrar=False).json()['lineas'][0]['id']
        r = rosa.patch(f'/api/carrito/lineas/{lid}', {'cantidad': 0 if acc == 'cero' else 12})
        if acc == 'cero':
            ctx.ev.ver('Cambiar la cantidad a 0 responde 422 CANTIDAD_FUERA_DE_RANGO', r.status_code == 422 and cod(r) == 'CANTIDAD_FUERA_DE_RANGO', f'{r.status_code} {cod(r)}')
        else:
            ctx.ev.ver('De 11 a 12 responde 200 y aplica 10 % de descuento', r.status_code == 200 and r.json()['lineas'][0]['descuento_pct'] == 10, f'{r.status_code} {r.json()["lineas"][0]["descuento_pct"]} %')


@caso('TC-089')
def linea_no_disponible(ctx):
    rosa = ctx.rosa()
    ctx.agregar(rosa, 'Lámina de metal', 2, registrar=True, tamaño='A4')
    ctx.admin().patch(f'/api/admin/variantes/{ctx.variante("Lámina de metal", tamaño="A4")}', {'activo': False})
    c = rosa.get('/api/carrito').json()
    l = c['lineas'][0]
    ctx.ev.ver('La línea se ve "No disponible"', l['estado'] == 'No disponible', l['estado'])
    ctx.ev.ver('No suma al total (subtotal S/ 0.00)', c['subtotal'] == '0.00', c['subtotal'])
    d = rosa.delete(f'/api/carrito/lineas/{l["id"]}')
    ctx.ev.ver('Rosa puede quitarla (200 y carrito vacío)', d.status_code == 200 and d.json()['lineas'] == [], d.status_code)


@caso('TC-090')
def dos_pestanas(ctx):
    rosa = ctx.rosa()
    ctx.agregar(rosa, 'Taza blanca', 12)
    lid = rosa.get('/api/carrito', registrar=False).json()['lineas'][0]['id']
    rosa.actor = 'Rosa — pestaña 1'; rosa.patch(f'/api/carrito/lineas/{lid}', {'cantidad': 15})
    rosa.actor = 'Rosa — pestaña 2'; rosa.patch(f'/api/carrito/lineas/{lid}', {'cantidad': 20})
    rosa.actor = 'Rosa — recarga'
    q = rosa.get('/api/carrito').json()['lineas'][0]['cantidad']
    ctx.ev.ver('El carrito queda con 20 tazas, la última edición', q == 20, q)
