"""Casos de HU-012 a HU-024 y transversales (pedidos, pagos, revisión, producción, seguimiento, correo, panel, zonas)."""
import time, statistics, threading
from concurrent.futures import ThreadPoolExecutor
from marco import caso, ejemplos, png, jpg, pdf
from casos_cuentas_catalogo import cod, simultaneo, producto_prueba

BASE_ENTREGA = {'receptor': 'Rosa Díaz', 'celular': '987654321', 'modalidad': 'delivery', 'distrito': 'Miraflores', 'direccion': 'Av. Larco 123, dpto. 402'}

# ------------------------------------------------------------ HU-012 Confirmación

@caso('TC-091')
def confirmar_delivery(ctx):
    rosa = ctx.rosa(registrar=True)
    ctx.agregar(rosa, 'Taza blanca', 12)
    r = rosa.post('/api/pedidos', BASE_ENTREGA)
    j = r.json()
    ctx.ev.ver('Responde 201 con el código "BLZ-2026-000001" y estado "Pendiente de pago"',
               r.status_code == 201 and j['codigo'] == 'BLZ-2026-000001' and j['estado'] == 'Pendiente de pago', f'{r.status_code} {j.get("codigo")} {j.get("estado")}')
    ctx.ev.ver('El total es S/ 252.60 (237.60 + 15.00 de Zona 2)', (j['subtotal'], j['delivery'], j['total']) == ('237.60', '15.00', '252.60'), (j['subtotal'], j['delivery'], j['total']))
    c = rosa.get('/api/carrito').json()
    ctx.ev.ver('El carrito queda vacío', c['lineas'] == [], len(c['lineas']))


@ejemplos({'TC-092': dict(campo='direccion', valor='Av 1', st=422, c='DIRECCION_INVALIDA'),
           'TC-093': dict(campo='direccion', valor='Av 12', st=201, c=None),
           'TC-094': dict(campo='direccion', valor='Av. ' + 'x' * 196, st=201, c=None),
           'TC-095': dict(campo='direccion', valor='Av. ' + 'x' * 197, st=422, c='DIRECCION_INVALIDA'),
           'TC-096': dict(campo='receptor', valor='A', st=422, c='NOMBRE_INVALIDO'),
           'TC-097': dict(campo='celular', valor='98765432', st=422, c='CELULAR_INVALIDO'),
           'TC-098': dict(campo='distrito', valor='Ancón', st=422, c='DISTRITO_SIN_COBERTURA')})
def datos_entrega(ctx, campo, valor, st, c):
    rosa = ctx.rosa()
    ctx.agregar(rosa, 'Taza blanca', 12)
    ctx.ev.nota(f'{campo} de {len(valor)} caracteres')
    r = rosa.post('/api/pedidos', {**BASE_ENTREGA, campo: valor})
    ctx.ev.ver(f'Responde {st}' + (f' {c}' if c else ''), r.status_code == st and (c is None or cod(r) == c), f'{r.status_code} {cod(r) or ""}')


@caso('TC-099')
def falta_stock_linea(ctx):
    adm = ctx.admin()
    rosa = ctx.rosa()
    ctx.agregar(rosa, 'Taza blanca', 12); ctx.agregar(rosa, 'Polo', 5, color='celeste', talla='S')
    ctx.fijar_stock(adm, 'Polo celeste S', 4)
    r = rosa.post('/api/pedidos', BASE_ENTREGA)
    ctx.ev.ver('Responde 409 STOCK_INSUFICIENTE indicando la línea "Polo celeste S"', r.status_code == 409 and r.json().get('linea') == 'Polo celeste S', f'{r.status_code} {cod(r)} {r.json().get("linea")}')
    n = rosa.get('/api/pedidos').json()['total']
    s1, s2 = ctx.insumo(adm, 'Taza blanca 11 oz')['stock'], ctx.insumo(adm, 'Polo celeste S')['stock']
    ctx.ev.ver('No se crea el pedido ni cambia ningún stock (tazas 100, polo celeste S 4)', n == 0 and (s1, s2) == (100, 4), f'pedidos {n}; stock {s1}, {s2}')


@caso('TC-100')
def idempotencia(ctx):
    rosa = ctx.rosa()
    ctx.agregar(rosa, 'Taza blanca', 12)
    rs = [rosa.post('/api/pedidos', BASE_ENTREGA, headers={'Idempotency-Key': 'a1b2c3'}) for _ in range(3)]
    codigos = [r.json().get('codigo') for r in rs]
    ctx.ev.ver('Las tres respuestas devuelven el mismo pedido "BLZ-2026-000001"', codigos == ['BLZ-2026-000001'] * 3, codigos)
    n = rosa.get('/api/pedidos').json()['total']
    s = ctx.insumo(ctx.admin(), 'Taza blanca 11 oz')['stock']
    ctx.ev.ver('Existe un solo pedido y el stock se descontó una sola vez (100 → 88)', n == 1 and s == 88, f'pedidos {n}; stock {s}')


@caso('TC-101')
def reinicio_anual(ctx):
    ctx.t('POST', '/__test__/secuencia', {'anio': 2026, 'ultimo': 245}, 'Último correlativo de 2026 fijado en BLZ-2026-000245')
    ctx.reloj(lima='2026-12-31T23:59:59')
    rosa = ctx.rosa(); ctx.agregar(rosa, 'Taza blanca', 1)
    a = rosa.post('/api/pedidos', {**BASE_ENTREGA, 'modalidad': 'recojo'}).json()
    ctx.ev.ver('A las 23:59:59 del 31/12/2026 recibe "BLZ-2026-000246"', a['codigo'] == 'BLZ-2026-000246', a['codigo'])
    ctx.reloj(lima='2027-01-01T00:00:00')
    carlos = ctx.carlos(); ctx.agregar(carlos, 'Taza blanca', 1)
    b = carlos.post('/api/pedidos', {**BASE_ENTREGA, 'modalidad': 'recojo', 'receptor': 'Carlos Quispe'}).json()
    ctx.ev.ver('A las 00:00:00 del 01/01/2027 recibe "BLZ-2027-000001"', b['codigo'] == 'BLZ-2027-000001', b['codigo'])

# ------------------------------------------------------------ HU-013 Delivery y fecha

@caso('TC-102')
def delivery_fecha(ctx):
    rosa = ctx.rosa()
    ctx.agregar(rosa, 'Taza blanca', 11)
    c = rosa.get('/api/carrito?modalidad=delivery&distrito=San Borja').json()
    ctx.ev.ver('Delivery S/ 15.00 y total S/ 257.00', (c['subtotal'], c['delivery'], c['total']) == ('242.00', '15.00', '257.00'), (c['subtotal'], c['delivery'], c['total']))
    ctx.ev.ver('Fecha estimada: miércoles 23/12/2026', c['fecha_estimada'] == '23/12/2026', c['fecha_estimada'])


@ejemplos({'TC-103': dict(sub='249.99', u=10, d='10.00', f='23/12/2026'), 'TC-104': dict(sub='250.00', u=10, d='0.00', f='23/12/2026'),
           'TC-105': dict(sub='1543.50', u=49, d='0.00', f='23/12/2026'), 'TC-106': dict(sub='1487.50', u=50, d='0.00', f='25/12/2026')})
def delivery_fronteras(ctx, sub, u, d, f):
    rosa = ctx.rosa()
    if sub == '249.99':
        adm = ctx.admin(); a, b = producto_prueba(ctx, adm, '25.00', 'P2500'), producto_prueba(ctx, adm, '24.99', 'P2499')
        for vid, q in ((a, 9), (b, 1)):
            arch = rosa.subir('d.png', png(1600, 1200), registrar=False).json()['id']
            rosa.post('/api/carrito/lineas', {'variante_id': vid, 'cantidad': q, 'archivo_id': arch}, registrar=False)
    elif sub == '250.00':
        vid = producto_prueba(ctx, ctx.admin(), '25.00', 'P2500')
        arch = rosa.subir('d.png', png(1600, 1200), registrar=False).json()['id']
        rosa.post('/api/carrito/lineas', {'variante_id': vid, 'cantidad': 10, 'archivo_id': arch}, registrar=False)
    else:
        ctx.agregar(rosa, 'Polo', u, color='blanco', talla='M')
    ctx.ev.prep(f'Carrito preparado: subtotal esperado S/ {sub}, {u} unidades')
    c = rosa.get('/api/carrito?modalidad=delivery&distrito=Lince').json()
    ctx.ev.ver(f'Subtotal S/ {sub} con {u} unidades', (c['subtotal'], c['unidades']) == (sub, u), (c['subtotal'], c['unidades']))
    ctx.ev.ver(f'El delivery cuesta S/ {d} y la fecha estimada es {f}', (c['delivery'], c['fecha_estimada']) == (d, f), (c['delivery'], c['fecha_estimada']))


@caso('TC-107')
def sin_cobertura_recojo(ctx):
    rosa = ctx.rosa(); ctx.agregar(rosa, 'Taza blanca', 2)
    r = rosa.get('/api/carrito?modalidad=delivery&distrito=Pachacámac')
    ctx.ev.ver('Pachacámac responde 422 DISTRITO_SIN_COBERTURA', r.status_code == 422 and cod(r) == 'DISTRITO_SIN_COBERTURA', f'{r.status_code} {cod(r)}')
    c = rosa.get('/api/carrito?modalidad=recojo').json()
    ctx.ev.ver('Con recojo en tienda el envío es S/ 0.00', c['delivery'] == '0.00', c['delivery'])


@caso('TC-108')
def cambio_distrito_costo(ctx):
    rosa, adm = ctx.rosa(), ctx.admin()
    ctx.agregar(rosa, 'Plato', 4)
    a = rosa.get('/api/carrito?modalidad=delivery&distrito=Lince').json()
    b = rosa.get('/api/carrito?modalidad=delivery&distrito=Santiago de Surco').json()
    ctx.ev.prep(f'Rosa eligió Lince (S/ {a["delivery"]}) y luego Santiago de Surco (S/ {b["delivery"]}); subtotal S/ {b["subtotal"]}')
    z3 = next(z for z in adm.get('/api/admin/zonas', registrar=False).json()['zonas'] if z['nombre'] == 'Zona 3')
    adm.patch(f'/api/admin/zonas/{z3["id"]}', {'costo': '22.00'})
    p = rosa.post('/api/pedidos', {**BASE_ENTREGA, 'distrito': 'Santiago de Surco'}).json()
    ctx.ev.ver('El pedido guarda delivery S/ 22.00 (distrito y costo vigentes al confirmar)', p['delivery'] == '22.00', p['delivery'])
    adm.patch(f'/api/admin/zonas/{z3["id"]}', {'costo': '25.00'})
    p2 = rosa.get(f'/api/pedidos/{p["codigo"]}').json()
    ctx.ev.ver('Un cambio posterior de la Zona 3 no altera el pedido', p2['delivery'] == '22.00', p2['delivery'])

# ------------------------------------------------------------ HU-014 Cancelación

@caso('TC-109')
def cancelar_sin_pagar(ctx):
    rosa, adm = ctx.rosa(), ctx.admin()
    p = ctx.pedido(rosa, [('Taza blanca', 12, {})])
    s1 = ctx.insumo(adm, 'Taza blanca 11 oz')['stock']
    r = rosa.post(f'/api/pedidos/{p["codigo"]}/cancelar', {'motivo': 'Ya no lo necesito'})
    j = r.json()
    ctx.ev.ver('Responde 200 y el pedido queda "Cancelado" con reembolso "No aplica"', r.status_code == 200 and j['estado'] == 'Cancelado' and j['reembolso'] == 'No aplica', f'{r.status_code} {j.get("estado")} {j.get("reembolso")}')
    s2 = ctx.insumo(adm, 'Taza blanca 11 oz')['stock']
    ctx.ev.ver('El stock de "Taza blanca 11 oz" aumenta en 12', s2 - s1 == 12, f'{s1} → {s2}')


@ejemplos({'TC-110': dict(estado='Pendiente de pago', st=200, reemb='No aplica'), 'TC-111': dict(estado='Pago por validar', st=200, reemb='Pendiente'),
           'TC-112': dict(estado='Diseño en revisión', st=200, reemb='Pendiente'), 'TC-113': dict(estado='Diseño observado', st=200, reemb='Pendiente'),
           'TC-114': dict(estado='En producción', st=409, reemb=None), 'TC-115': dict(estado='Entregado', st=409, reemb=None)})
def cancelar_estados(ctx, estado, st, reemb):
    rosa, adm = ctx.rosa(), ctx.admin()
    c = ctx.llevar_a(rosa, adm, estado)
    r = rosa.post(f'/api/pedidos/{c}/cancelar', {'motivo': 'Ya no lo necesito'})
    if st == 200:
        ctx.ev.ver(f'Responde 200 y el reembolso queda "{reemb}"', r.status_code == 200 and r.json()['reembolso'] == reemb, f'{r.status_code} {r.json().get("reembolso")}')
    else:
        ctx.ev.ver('Responde 409 ESTADO_NO_PERMITE_CANCELAR', r.status_code == 409 and cod(r) == 'ESTADO_NO_PERMITE_CANCELAR', f'{r.status_code} {cod(r)}')


@caso('TC-116')
def cancelar_ajeno_motivo(ctx):
    rosa = ctx.rosa()
    p = ctx.pedido(rosa, [('Taza blanca', 2, {})])
    r1 = ctx.carlos().post(f'/api/pedidos/{p["codigo"]}/cancelar', {'motivo': 'Ya no lo necesito'})
    ctx.ev.ver('Carlos recibe 404 NO_ENCONTRADO', r1.status_code == 404, r1.status_code)
    r2 = rosa.post(f'/api/pedidos/{p["codigo"]}/cancelar', {'motivo': 'Otro', 'texto': 'No sé'})
    ctx.ev.ver('Rosa con "Otro" y el texto "No sé" recibe 422 MOTIVO_INVALIDO', r2.status_code == 422 and cod(r2) == 'MOTIVO_INVALIDO', f'{r2.status_code} {cod(r2)}')


@caso('TC-117')
def cancelar_vs_aprobar(ctx):
    rosa, adm = ctx.rosa(), ctx.admin()
    c = ctx.llevar_a(rosa, adm, 'Diseño en revisión')
    v = ctx.ver_admin(adm, c)['version']
    ctx.ev.prep(f'Pedido {c} en "Diseño en revisión" con version {v}')
    r1, r2 = simultaneo(lambda: rosa.post(f'/api/pedidos/{c}/cancelar', {'motivo': 'Ya no lo necesito', 'version': v}),
                        lambda: adm.post(f'/api/admin/pedidos/{c}/aprobar', {'version': v}))
    est = sorted([r1.status_code, r2.status_code])
    perdedor = r1 if r1.status_code == 409 else r2
    ctx.ev.ver('Solo una acción prospera (200 y 409)', est == [200, 409], est)
    ctx.ev.ver('La otra recibe 409 ESTADO_CAMBIO con el estado actual', cod(perdedor) == 'ESTADO_CAMBIO' and 'estado_actual' in perdedor.json(), perdedor.json())

# ------------------------------------------------------------ HU-015 Pago

def pedido_252(ctx, rosa):
    return ctx.pedido(rosa, [('Taza blanca', 12, {})], modalidad='delivery', distrito='Miraflores')


@caso('TC-118')
def pagar_adelanto(ctx):
    rosa = ctx.rosa(registrar=True)
    p = pedido_252(ctx, rosa)
    comp = rosa.subir('yape.jpg', jpg(600, 800, 300_000), 'comprobante').json()
    r = rosa.post(f'/api/pedidos/{p["codigo"]}/pagos', {'tipo': 'adelanto', 'medio': 'Yape', 'operacion': 'YP84512309', 'comprobante_id': comp['id']})
    j = r.json()
    ctx.ev.ver('Responde 201 con un pago de S/ 126.30 tipo "adelanto" en "Por validar"', r.status_code == 201 and (j['monto'], j['tipo'], j['estado']) == ('126.30', 'adelanto', 'Por validar'), f'{r.status_code} {j.get("monto")} {j.get("estado")}')
    ctx.ev.ver('El pedido pasa a "Pago por validar"', j['pedido']['estado'] == 'Pago por validar', j['pedido']['estado'])


@ejemplos({'TC-119': dict(u=11, tipo='adelanto', op='YP845123', b=300000, st=422, c='ADELANTO_NO_PERMITIDO'),
           'TC-120': dict(u=12, tipo='adelanto', op='YP845123', b=300000, st=201, c=None),
           'TC-121': dict(u=12, tipo='total', op='YP845123', b=300000, st=201, c=None),
           'TC-122': dict(u=12, tipo='total', op='YP845', b=300000, st=422, c='OPERACION_INVALIDA'),
           'TC-123': dict(u=12, tipo='total', op='YP8451230000000000000', b=300000, st=422, c='OPERACION_INVALIDA'),
           'TC-124': dict(u=12, tipo='total', op='YP845123', b=5_242_880, st=201, c=None),
           'TC-125': dict(u=12, tipo='total', op='YP845123', b=5_242_881, st=422, c='ARCHIVO_MUY_GRANDE')})
def pago_fronteras(ctx, u, tipo, op, b, st, c):
    rosa = ctx.rosa()
    p = ctx.pedido(rosa, [('Taza blanca', u, {})])
    ctx.ev.nota(f'Operación de {len(op)} caracteres; comprobante de {b} bytes')
    comp = rosa.subir('comprobante.pdf' if b > 300000 else 'yape.jpg', pdf(b) if b > 300000 else jpg(600, 800, b), 'comprobante')
    if comp.status_code != 201:
        ctx.ev.ver(f'Responde {st} {c}', comp.status_code == st and cod(comp) == c, f'{comp.status_code} {cod(comp)}')
        return
    r = rosa.post(f'/api/pedidos/{p["codigo"]}/pagos', {'tipo': tipo, 'medio': 'Yape', 'operacion': op, 'comprobante_id': comp.json()['id']})
    ctx.ev.ver(f'Responde {st}' + (f' {c}' if c else ''), r.status_code == st and (c is None or cod(r) == c), f'{r.status_code} {cod(r) or ""}')


@caso('TC-126')
def operacion_repetida(ctx):
    rosa, carlos = ctx.rosa(), ctx.carlos()
    p1 = ctx.pedido(rosa, [('Taza blanca', 2, {})])
    ctx.pagar(rosa, p1['codigo'], operacion='YP84512309')
    p2 = ctx.pedido(carlos, [('Taza blanca', 2, {})], receptor='Carlos Quispe')
    comp = carlos.subir('yape.jpg', jpg(600, 800), 'comprobante', registrar=False).json()
    r = carlos.post(f'/api/pedidos/{p2["codigo"]}/pagos', {'tipo': 'total', 'medio': 'Yape', 'operacion': 'YP84512309', 'comprobante_id': comp['id']})
    ctx.ev.ver('Carlos con la operación "YP84512309" recibe 409 OPERACION_DUPLICADA', r.status_code == 409 and cod(r) == 'OPERACION_DUPLICADA', f'{r.status_code} {cod(r)}')
    p3 = ctx.pedido(rosa, [('Taza blanca', 1, {})])
    rosa.post(f'/api/pedidos/{p3["codigo"]}/cancelar', {'motivo': 'Ya no lo necesito'}, registrar=False)
    comp2 = rosa.subir('yape.jpg', jpg(600, 800), 'comprobante', registrar=False).json()
    r2 = rosa.post(f'/api/pedidos/{p3["codigo"]}/pagos', {'tipo': 'total', 'medio': 'Yape', 'operacion': ctx.op(), 'comprobante_id': comp2['id']})
    ctx.ev.ver('Rosa no puede pagar un pedido "Cancelado": 409 ESTADO_NO_PERMITE_PAGO', r2.status_code == 409 and cod(r2) == 'ESTADO_NO_PERMITE_PAGO', f'{r2.status_code} {cod(r2)}')


@caso('TC-127')
def pago_doble_clic(ctx):
    rosa = ctx.rosa()
    p = ctx.pedido(rosa, [('Taza blanca', 2, {})])
    comp = rosa.subir('yape.jpg', jpg(600, 800), 'comprobante', registrar=False).json()
    cuerpo = {'tipo': 'total', 'medio': 'Yape', 'operacion': 'YP77001122', 'comprobante_id': comp['id']}
    r1 = rosa.post(f'/api/pedidos/{p["codigo"]}/pagos', cuerpo, headers={'Idempotency-Key': 'p-77'})
    r2 = rosa.post(f'/api/pedidos/{p["codigo"]}/pagos', cuerpo, headers={'Idempotency-Key': 'p-77'})
    ctx.ev.ver('Ambas respuestas devuelven el mismo pago', r1.json()['id'] == r2.json()['id'], (r1.json()['id'], r2.json()['id']))
    pagos = rosa.get(f'/api/pedidos/{p["codigo"]}').json()['pagos']
    ctx.ev.ver('El pedido tiene un solo pago "Por validar"', len(pagos) == 1 and pagos[0]['estado'] == 'Por validar', len(pagos))

# ------------------------------------------------------------ HU-016 Validación

def pedido_adelanto(ctx, rosa):
    p = pedido_252(ctx, rosa)
    ctx.pagar(rosa, p['codigo'], 'adelanto')
    return p['codigo']


@caso('TC-128')
def validar_adelanto(ctx):
    rosa, adm = ctx.rosa(), ctx.admin(registrar=True)
    c = pedido_adelanto(ctx, rosa)
    p = ctx.ver_admin(adm, c)
    pg = p['pagos'][0]
    r = adm.post(f'/api/admin/pagos/{pg["id"]}/validar', {'version': p['version']}).json()
    ctx.ev.ver(f'El pago de S/ {pg["monto"]} queda "Validado"', r['pagos'][0]['estado'] == 'Validado' and pg['monto'] == '126.30', r['pagos'][0]['estado'])
    ctx.ev.ver('El pedido pasa a "Diseño en revisión"', r['estado'] == 'Diseño en revisión', r['estado'])
    cs = [x for x in ctx.correos('rosa.diaz@correo.test') if 'Diseño en revisión' in x['asunto']]
    ctx.ev.ver('Rosa recibe un correo con el nuevo estado', len(cs) == 1, cs[0]['asunto'] if cs else None)


@ejemplos({'TC-129': dict(n=9, st=422), 'TC-130': dict(n=10, st=200), 'TC-131': dict(n=300, st=200), 'TC-132': dict(n=301, st=422)})
def motivo_rechazo(ctx, n, st):
    rosa, adm = ctx.rosa(), ctx.admin()
    c = pedido_adelanto(ctx, rosa)
    p = ctx.ver_admin(adm, c)
    motivo = ('Monto no coincide ' * 20)[:n]
    ctx.ev.nota(f'Motivo de {len(motivo)} caracteres')
    r = adm.post(f'/api/admin/pagos/{p["pagos"][0]["id"]}/rechazar', {'motivo': motivo, 'version': p['version']})
    ctx.ev.ver(f'Responde {st}' + (' MOTIVO_INVALIDO' if st == 422 else ''), r.status_code == st and (st == 200 or cod(r) == 'MOTIVO_INVALIDO'), f'{r.status_code} {cod(r) or ""}')


@caso('TC-133')
def rechazo_y_cliente(ctx):
    rosa, adm = ctx.rosa(), ctx.admin()
    c = pedido_adelanto(ctx, rosa)
    p = ctx.ver_admin(adm, c); pg = p['pagos'][0]
    r = adm.post(f'/api/admin/pagos/{pg["id"]}/rechazar', {'motivo': 'Monto no coincide con el comprobante', 'version': p['version']}).json()
    ctx.ev.ver('El pago queda "Rechazado" y el pedido vuelve a "Pendiente de pago"', r['pagos'][0]['estado'] == 'Rechazado' and r['estado'] == 'Pendiente de pago', (r['pagos'][0]['estado'], r['estado']))
    x = rosa.post(f'/api/admin/pagos/{pg["id"]}/validar', {})
    ctx.ev.ver('Rosa intenta validar su propio pago: 403 SIN_PERMISO', x.status_code == 403 and cod(x) == 'SIN_PERMISO', f'{x.status_code} {cod(x)}')


@caso('TC-134')
def validar_doble(ctx):
    rosa, adm = ctx.rosa(), ctx.admin()
    c = pedido_adelanto(ctx, rosa)
    p = ctx.ver_admin(adm, c); pg = p['pagos'][0]
    r1 = adm.post(f'/api/admin/pagos/{pg["id"]}/validar', {'version': p['version']})
    r2 = adm.post(f'/api/admin/pagos/{pg["id"]}/validar', {'version': p['version']})
    ctx.ev.ver('La primera responde 200 y la segunda 409 ESTADO_CAMBIO', (r1.status_code, r2.status_code, cod(r2)) == (200, 409, 'ESTADO_CAMBIO'), (r1.status_code, r2.status_code))
    ev = [e for e in ctx.ver_admin(adm, c)['eventos'] if e['accion'].startswith('Pago validado')]
    cs = [x for x in ctx.correos('rosa.diaz@correo.test') if 'Diseño en revisión' in x['asunto']]
    ctx.ev.ver('Se registra un solo evento y se envía un solo correo', len(ev) == 1 and len(cs) == 1, f'eventos {len(ev)}; correos {len(cs)}')

# ------------------------------------------------------------ HU-017 Saldo

@caso('TC-135')
def pagar_saldo(ctx):
    rosa, adm = ctx.rosa(), ctx.admin()
    p = ctx.pedido(rosa, [('Plato', 51, {})])
    ctx.ev.ver('Precondición: total S/ 1 083.75', p['total'] == '1083.75', p['total'])
    ctx.pagar(rosa, p['codigo'], 'adelanto'); ctx.validar(adm, p['codigo']); ctx.accion_admin(adm, p['codigo'], 'aprobar')
    comp = rosa.subir('plin.png', png(800, 1200), 'comprobante').json()
    r = rosa.post(f'/api/pedidos/{p["codigo"]}/pagos', {'tipo': 'saldo', 'medio': 'Plin', 'operacion': 'PL99001122', 'comprobante_id': comp['id']})
    j = r.json()
    ctx.ev.ver('Responde 201 con un pago tipo "saldo" de S/ 541.87 en "Por validar"', r.status_code == 201 and (j['tipo'], j['monto'], j['estado']) == ('saldo', '541.87', 'Por validar'), f'{r.status_code} {j.get("monto")}')
    ctx.ev.ver('El pedido sigue en "En producción"', j['pedido']['estado'] == 'En producción', j['pedido']['estado'])
    ctx.validar(adm, p['codigo'], 'saldo', registrar=True)
    q = rosa.get(f'/api/pedidos/{p["codigo"]}').json()
    ctx.ev.ver('El pedido muestra "Saldo pagado"', q['saldo_pagado'] is True and q['saldo_pendiente'] == '0.00', q['saldo_pagado'])


@ejemplos({'TC-136': dict(estado='Pago por validar', st=409), 'TC-137': dict(estado='Diseño en revisión', st=201),
           'TC-138': dict(estado='Listo para entrega', st=201), 'TC-139': dict(estado='Entregado', st=409)})
def saldo_estados(ctx, estado, st):
    rosa, adm = ctx.rosa(), ctx.admin()
    c = ctx.llevar_a(rosa, adm, estado, tipo_pago='adelanto')
    if estado == 'Pago por validar':
        ctx.ev.nota('En "Pago por validar" el adelanto está registrado pero todavía no validado')
    comp = rosa.subir('plin.png', png(800, 1200), 'comprobante', registrar=False).json()
    r = rosa.post(f'/api/pedidos/{c}/pagos', {'tipo': 'saldo', 'medio': 'Plin', 'operacion': ctx.op('PL'), 'comprobante_id': comp['id']})
    ctx.ev.ver(f'Responde {st}' + (' ESTADO_NO_PERMITE_PAGO' if st == 409 else ''), r.status_code == st and (st == 201 or cod(r) == 'ESTADO_NO_PERMITE_PAGO'), f'{r.status_code} {cod(r) or ""}')


@caso('TC-140')
def entrega_sin_saldo(ctx):
    rosa, adm = ctx.rosa(), ctx.admin()
    c = ctx.llevar_a(rosa, adm, 'Listo para entrega', tipo_pago='adelanto')
    ctx.pagar(rosa, c, 'saldo')
    p = ctx.ver_admin(adm, c)
    r = adm.post(f'/api/admin/pedidos/{c}/avanzar', {'hacia': 'Entregado', 'version': p['version']})
    ctx.ev.ver('Con el saldo "Por validar", avanzar a "Entregado" responde 409 SALDO_PENDIENTE', r.status_code == 409 and cod(r) == 'SALDO_PENDIENTE', f'{r.status_code} {cod(r)}')
    c2 = ctx.llevar_a(rosa, adm, 'En producción', tipo_pago='total')
    comp = rosa.subir('plin.png', png(800, 1200), 'comprobante', registrar=False).json()
    r2 = rosa.post(f'/api/pedidos/{c2}/pagos', {'tipo': 'saldo', 'medio': 'Plin', 'operacion': ctx.op('PL'), 'comprobante_id': comp['id']})
    ctx.ev.ver('En un pedido pagado al 100 %, registrar un saldo responde 409 SIN_SALDO_PENDIENTE', r2.status_code == 409 and cod(r2) == 'SIN_SALDO_PENDIENTE', f'{r2.status_code} {cod(r2)}')


@caso('TC-141')
def entrega_y_saldo(ctx):
    rosa, adm = ctx.rosa(), ctx.admin()
    c = ctx.llevar_a(rosa, adm, 'Listo para entrega', tipo_pago='adelanto')
    ctx.pagar(rosa, c, 'saldo')
    p = ctx.ver_admin(adm, c)
    v = p['version']; pg = next(x for x in p['pagos'] if x['tipo'] == 'saldo')
    ctx.ev.prep(f'Pedido {c} en "Listo para entrega", saldo por validar, version {v}')
    a = adm.post(f'/api/admin/pagos/{pg["id"]}/validar', {'version': v})
    b = adm.post(f'/api/admin/pedidos/{c}/avanzar', {'hacia': 'Entregado', 'version': v})
    ctx.ev.ver('La validación responde 200', a.status_code == 200, a.status_code)
    ctx.ev.ver('El avance con la version anterior responde 409 ESTADO_CAMBIO', b.status_code == 409 and cod(b) == 'ESTADO_CAMBIO', f'{b.status_code} {cod(b)}')
    p2 = ctx.ver_admin(adm, c)
    d = adm.post(f'/api/admin/pedidos/{c}/avanzar', {'hacia': 'Entregado', 'version': p2['version']})
    ctx.ev.ver('Tras recargar, puede avanzar a "Entregado"', d.status_code == 200 and d.json()['estado'] == 'Entregado', d.json().get('estado'))

# ------------------------------------------------------------ HU-018 Revisión de diseño

@caso('TC-142')
def aprobar_diseno(ctx):
    ctx.reloj(lima='2026-12-21T09:00:00', desc='Reloj: lunes 21/12/2026 09:00')
    rosa, adm = ctx.rosa(), ctx.admin(registrar=True)
    c = ctx.llevar_a(rosa, adm, 'Diseño en revisión')
    p = ctx.ver_admin(adm, c)
    r = adm.post(f'/api/admin/pedidos/{c}/aprobar', {'version': p['version']}).json()
    ctx.ev.ver('El pedido pasa a "En producción"', r['estado'] == 'En producción', r['estado'])
    ctx.ev.ver('La fecha estimada se recalcula al jueves 24/12/2026', r['fecha_estimada'] == '24/12/2026', r['fecha_estimada'])


@ejemplos({'TC-143': dict(prev=0, n=9, st=422, c='COMENTARIO_INVALIDO'), 'TC-144': dict(prev=0, n=10, st=200, c=None),
           'TC-145': dict(prev=0, n=500, st=200, c=None), 'TC-146': dict(prev=0, n=501, st=422, c='COMENTARIO_INVALIDO'),
           'TC-147': dict(prev=2, n=50, st=200, c=None), 'TC-148': dict(prev=3, n=50, st=409, c='LIMITE_OBSERVACIONES')})
def observaciones(ctx, prev, n, st, c):
    rosa, adm = ctx.rosa(), ctx.admin()
    cod_p = ctx.llevar_a(rosa, adm, 'Diseño en revisión')
    for i in range(prev):
        ctx.accion_admin(adm, cod_p, 'observar', comentario=f'Observación número {i + 1} del diseño')
        ctx.corregir(rosa, cod_p)
    ctx.ev.prep(f'El pedido tiene {prev} observaciones anteriores')
    p = ctx.ver_admin(adm, cod_p)
    com = ('El logo se ve pixelado ' * 30)[:n]
    ctx.ev.nota(f'Comentario de {len(com)} caracteres')
    r = adm.post(f'/api/admin/pedidos/{cod_p}/observar', {'comentario': com, 'version': p['version']})
    ctx.ev.ver(f'Responde {st}' + (f' {c}' if c else ''), r.status_code == st and (c is None or cod(r) == c), f'{r.status_code} {cod(r) or ""}')


@caso('TC-149')
def rechazar_pagado(ctx):
    rosa, adm = ctx.rosa(), ctx.admin(registrar=True)
    s0 = ctx.insumo(adm, 'Taza blanca 11 oz')['stock']
    c = ctx.llevar_a(rosa, adm, 'Diseño en revisión', tipo_pago='adelanto')
    p = ctx.ver_admin(adm, c)
    r = adm.post(f'/api/admin/pedidos/{c}/rechazar', {'comentario': 'La imagen tiene marca de agua de un banco de fotos', 'version': p['version']}).json()
    ctx.ev.ver('El pedido queda "Cancelado" con reembolso "Pendiente"', (r['estado'], r['reembolso']) == ('Cancelado', 'Pendiente'), (r['estado'], r['reembolso']))
    s = ctx.insumo(adm, 'Taza blanca 11 oz')['stock']
    ctx.ev.ver('El stock reservado se devuelve', s == s0, f'{s} (inicial {s0})')
    c2 = ctx.pedido(rosa, [('Taza blanca', 1, {})])['codigo']
    x = adm.post(f'/api/admin/pedidos/{c2}/aprobar', {})
    ctx.ev.ver('Aprobar un pedido en "Pendiente de pago" responde 409 ESTADO_NO_PERMITE_REVISION', x.status_code == 409 and cod(x) == 'ESTADO_NO_PERMITE_REVISION', f'{x.status_code} {cod(x)}')


@caso('TC-150')
def aprobar_doble(ctx):
    rosa, adm = ctx.rosa(), ctx.admin()
    c = ctx.llevar_a(rosa, adm, 'Diseño en revisión')
    v = ctx.ver_admin(adm, c)['version']
    a = adm.post(f'/api/admin/pedidos/{c}/aprobar', {'version': v}); b = adm.post(f'/api/admin/pedidos/{c}/aprobar', {'version': v})
    ctx.ev.ver('La primera responde 200 y la segunda 409 ESTADO_CAMBIO', (a.status_code, b.status_code, cod(b)) == (200, 409, 'ESTADO_CAMBIO'), (a.status_code, b.status_code))
    n = len([e for e in ctx.ver_admin(adm, c)['eventos'] if e['hacia'] == 'En producción'])
    ctx.ev.ver('El historial tiene un solo evento "En producción"', n == 1, n)

# ------------------------------------------------------------ HU-019 Corrección

@caso('TC-151')
def corregir_reenviar(ctx):
    rosa, adm = ctx.rosa(registrar=True), ctx.admin()
    c = ctx.llevar_a(rosa, adm, 'Diseño en revisión')
    ctx.accion_admin(adm, c, 'observar', comentario='El logo está pixelado; sube una imagen de mayor resolución')
    p = rosa.get(f'/api/pedidos/{c}').json()
    a = rosa.subir('logo_hd.png', png(3000, 2000)).json()
    r = rosa.post(f'/api/pedidos/{c}/correccion', {'linea_id': p['lineas'][0]['id'], 'archivo_id': a['id'], 'version': p['version']})
    j = r.json()
    ctx.ev.ver('Responde 200 y el pedido vuelve a "Diseño en revisión"', r.status_code == 200 and j['estado'] == 'Diseño en revisión', f'{r.status_code} {j.get("estado")}')
    ctx.ev.ver('El diseño queda en la versión 2 y la versión 1 se conserva en el historial',
               j['lineas'][0]['version_diseno'] == 2 and any('versión 2' in e['accion'] for e in j['eventos']), j['lineas'][0]['version_diseno'])


@ejemplos({'TC-152': dict(k='nada', st=422, c='SIN_CAMBIOS'), 'TC-153': dict(k='texto', st=200, c=None),
           'TC-154': dict(k='archivo1499', st=422, c='RESOLUCION_INSUFICIENTE'), 'TC-155': dict(k='cantidad', st=422, c='CAMPO_NO_EDITABLE')})
def que_cambiar(ctx, k, st, c):
    rosa, adm = ctx.rosa(), ctx.admin()
    cp = ctx.llevar_a(rosa, adm, 'Diseño observado')
    p = rosa.get(f'/api/pedidos/{cp}', registrar=False).json()
    base = {'linea_id': p['lineas'][0]['id'], 'version': p['version']}
    if k == 'archivo1499':
        r = rosa.subir('diseño_1499.png', png(1499, 1000))
    elif k == 'nada':
        r = rosa.post(f'/api/pedidos/{cp}/correccion', base)
    elif k == 'texto':
        r = rosa.post(f'/api/pedidos/{cp}/correccion', {**base, 'texto': 'Feliz cumpleaños querida Ana 2'})
    else:
        r = rosa.post(f'/api/pedidos/{cp}/correccion', {**base, 'cantidad': 20})
    ctx.ev.ver(f'Responde {st}' + (f' {c}' if c else ''), r.status_code == st and (c is None or cod(r) == c), f'{r.status_code} {cod(r) or ""}')


@caso('TC-156')
def ya_no_observado(ctx):
    rosa, adm = ctx.rosa(), ctx.admin()
    c = ctx.llevar_a(rosa, adm, 'Diseño observado')
    p = rosa.get(f'/api/pedidos/{c}', registrar=False).json()
    ctx.accion_admin(adm, c, 'cancelar', motivo='El cliente no respondió a la observación')
    a = rosa.subir('logo_hd.png', png(3000, 2000), registrar=False).json()
    r = rosa.post(f'/api/pedidos/{c}/correccion', {'linea_id': p['lineas'][0]['id'], 'archivo_id': a['id']})
    ctx.ev.ver('Responde 409 ESTADO_CAMBIO', r.status_code == 409 and cod(r) == 'ESTADO_CAMBIO', f'{r.status_code} {cod(r)}')


@caso('TC-157')
def reenvio_doble(ctx):
    rosa, adm = ctx.rosa(), ctx.admin()
    c = ctx.llevar_a(rosa, adm, 'Diseño observado')
    p = rosa.get(f'/api/pedidos/{c}', registrar=False).json()
    a = rosa.subir('logo_hd.png', png(3000, 2000), registrar=False).json()
    cuerpo = {'linea_id': p['lineas'][0]['id'], 'archivo_id': a['id'], 'version': p['version']}
    r1 = rosa.post(f'/api/pedidos/{c}/correccion', cuerpo); r2 = rosa.post(f'/api/pedidos/{c}/correccion', cuerpo)
    ctx.ev.ver('La primera responde 200 y la segunda 409 ESTADO_CAMBIO', (r1.status_code, r2.status_code, cod(r2)) == (200, 409, 'ESTADO_CAMBIO'), (r1.status_code, r2.status_code))
    v = rosa.get(f'/api/pedidos/{c}').json()['lineas'][0]['version_diseno']
    ctx.ev.ver('Existe una sola versión nueva del diseño (versión 2)', v == 2, v)

# ------------------------------------------------------------ HU-020 Producción y entrega

@caso('TC-158')
def hasta_entregado(ctx):
    rosa, adm = ctx.rosa(), ctx.admin(registrar=True)
    c = ctx.llevar_a(rosa, adm, 'En producción')
    p = ctx.ver_admin(adm, c)
    a = adm.post(f'/api/admin/pedidos/{c}/avanzar', {'hacia': 'Listo para entrega', 'version': p['version']})
    b = adm.post(f'/api/admin/pedidos/{c}/avanzar', {'hacia': 'Entregado', 'version': a.json()['version']})
    ctx.ev.ver('Cada paso responde 200', (a.status_code, b.status_code) == (200, 200), (a.status_code, b.status_code))
    ev = [e for e in b.json()['eventos'] if e['hacia'] in ('Listo para entrega', 'Entregado')]
    ctx.ev.ver('El historial muestra ambos eventos con fecha, hora y usuaria', len(ev) == 2 and all(e['fecha'] and e['usuario'] == 'Administradora' for e in ev), [(e['hacia'], e['fecha']) for e in ev])
    ctx.ev.ver('Se guarda la fecha y hora real de entrega', b.json()['entregado_en'] is not None, b.json()['entregado_en'])


@ejemplos({'TC-159': dict(desde='En producción', hacia='Listo para entrega', st=200), 'TC-160': dict(desde='En producción', hacia='Entregado', st=409),
           'TC-161': dict(desde='Listo para entrega', hacia='En producción', st=409), 'TC-162': dict(desde='Entregado', hacia='Listo para entrega', st=409)})
def avances(ctx, desde, hacia, st):
    rosa, adm = ctx.rosa(), ctx.admin()
    c = ctx.llevar_a(rosa, adm, desde)
    p = ctx.ver_admin(adm, c)
    r = adm.post(f'/api/admin/pedidos/{c}/avanzar', {'hacia': hacia, 'version': p['version']})
    ctx.ev.ver(f'Responde {st}' + (' ESTADO_NO_PERMITE_AVANCE' if st == 409 else ''), r.status_code == st and (st == 200 or cod(r) == 'ESTADO_NO_PERMITE_AVANCE'), f'{r.status_code} {cod(r) or ""}')


@caso('TC-163')
def cliente_avanza(ctx):
    rosa, adm = ctx.rosa(), ctx.admin()
    c = ctx.llevar_a(rosa, adm, 'Listo para entrega')
    r = rosa.post(f'/api/admin/pedidos/{c}/avanzar', {'hacia': 'Entregado'})
    ctx.ev.ver('Responde 403 SIN_PERMISO', r.status_code == 403 and cod(r) == 'SIN_PERMISO', f'{r.status_code} {cod(r)}')


@caso('TC-164')
def avanzar_doble(ctx):
    rosa, adm = ctx.rosa(), ctx.admin()
    c = ctx.llevar_a(rosa, adm, 'En producción')
    v = ctx.ver_admin(adm, c)['version']
    ctx.ev.prep(f'Pedido {c} en "En producción" con version {v}')
    a = adm.post(f'/api/admin/pedidos/{c}/avanzar', {'hacia': 'Listo para entrega', 'version': v})
    b = adm.post(f'/api/admin/pedidos/{c}/avanzar', {'hacia': 'Listo para entrega', 'version': v})
    est = ctx.ver_admin(adm, c)['estado']
    ctx.ev.ver('El pedido queda en "Listo para entrega"', est == 'Listo para entrega', est)
    ctx.ev.ver('La segunda petición responde 409 ESTADO_CAMBIO, sin saltar a "Entregado"', b.status_code == 409 and cod(b) == 'ESTADO_CAMBIO', f'{b.status_code} {cod(b)}')

# ------------------------------------------------------------ HU-021 Seguimiento

@caso('TC-165')
def linea_tiempo(ctx):
    rosa, adm = ctx.rosa(), ctx.admin()
    c = pedido_adelanto(ctx, rosa)
    ctx.validar(adm, c); ctx.accion_admin(adm, c, 'observar', comentario='Ajusta el tamaño del logo, por favor')
    ctx.corregir(rosa, c); ctx.accion_admin(adm, c, 'aprobar')
    p = rosa.get(f'/api/pedidos/{c}').json()
    acciones = [e['accion'] for e in p['eventos']]
    ctx.ev.ver('Ve los eventos en orden con fecha y hora', acciones[:2] == ['Pedido confirmado', 'Pago registrado (adelanto)'] and acciones[-1] == 'Diseño aprobado' and all(e['fecha'] for e in p['eventos']), acciones)
    ctx.ev.ver('Cada observación muestra su comentario', any(e['comentario'] == 'Ajusta el tamaño del logo, por favor' for e in p['eventos']), None)
    ctx.ev.ver('Ve el pago de S/ 126.30 "Validado" y el estado "En producción"', p['pagos'][0]['monto'] == '126.30' and p['pagos'][0]['estado'] == 'Validado' and p['estado'] == 'En producción', (p['pagos'][0]['estado'], p['estado']))


@ejemplos({'TC-166': dict(n=0, pag=1, filas=0), 'TC-167': dict(n=10, pag=1, filas=10), 'TC-168': dict(n=11, pag=2, filas=1)})
def paginacion(ctx, n, pag, filas):
    if n:
        ctx.t('POST', '/__test__/sembrar-pedidos', {'correo': 'rosa.diaz@correo.test', 'n': n}, f'{n} pedidos sembrados para Rosa')
    r = ctx.rosa().get(f'/api/pedidos?pagina={pag}').json()
    ctx.ev.ver(f'La página {pag} muestra {filas} pedidos', len(r['pedidos']) == filas, len(r['pedidos']))
    if n == 0:
        ctx.ev.ver('Muestra "Aún no tienes pedidos"', r.get('mensaje') == 'Aún no tienes pedidos', r.get('mensaje'))


@caso('TC-170')
def cambia_mientras_mira(ctx):
    rosa, adm = ctx.rosa(), ctx.admin()
    c = ctx.llevar_a(rosa, adm, 'Diseño en revisión')
    a = rosa.get(f'/api/pedidos/{c}').json()['estado']
    ctx.accion_admin(adm, c, 'aprobar')
    b = rosa.get(f'/api/pedidos/{c}').json()['estado']
    ctx.ev.ver('Primero ve "Diseño en revisión" y al recargar ve "En producción"', (a, b) == ('Diseño en revisión', 'En producción'), (a, b))

# ------------------------------------------------------------ HU-022 Correos

@caso('TC-171')
def correo_validar(ctx):
    rosa, adm = ctx.rosa(), ctx.admin()
    c = pedido_adelanto(ctx, rosa)
    op = ctx.ver_admin(adm, c)['pagos'][0]['operacion']
    ctx.validar(adm, c, registrar=True)
    cs = [x for x in ctx.correos('rosa.diaz@correo.test') if x['asunto'] == f'Tu pedido {c} ahora está: Diseño en revisión']
    ctx.ev.ver(f'Rosa recibe el correo "Tu pedido {c} ahora está: Diseño en revisión"', len(cs) == 1, cs[0]['asunto'] if cs else None)
    cuerpo = cs[0]['cuerpo'] if cs else ''
    ctx.ev.ver('El cuerpo tiene código, estado, fecha estimada y enlace', all(x in cuerpo for x in (c, 'Diseño en revisión', 'Fecha estimada', '/pedido.html?codigo=')), cuerpo)
    ctx.ev.ver('El correo no incluye el comprobante ni datos del pago', op not in cuerpo and 'S/' not in cuerpo and 'comprobante' not in cuerpo.lower(), None)


@ejemplos({'TC-172': dict(f=0, estado='ENVIADO', intentos=1), 'TC-173': dict(f=3, estado='ENVIADO', intentos=4), 'TC-174': dict(f=4, estado='FALLIDO', intentos=4)})
def reintentos(ctx, f, estado, intentos):
    rosa, adm = ctx.rosa(), ctx.admin()
    c = ctx.llevar_a(rosa, adm, 'Diseño en revisión')
    ctx.t('POST', '/__test__/correo/fallar', {'veces': f}, f'Proveedor de correo configurado para fallar {f} veces seguidas')
    ctx.accion_admin(adm, c, 'aprobar', registrar=True)
    cs = [x for x in ctx.correos('rosa.diaz@correo.test') if x['asunto'].endswith('En producción')]
    x = cs[0] if cs else {}
    ctx.ev.ver(f'El envío queda {estado} tras {intentos} intento(s)', (x.get('estado'), x.get('intentos')) == (estado, intentos), f'{x.get("estado")} — {x.get("bitacora")}')


@caso('TC-175')
def correo_caido(ctx):
    rosa, adm = ctx.rosa(), ctx.admin()
    c = ctx.llevar_a(rosa, adm, 'Diseño en revisión')
    ctx.t('POST', '/__test__/correo/fallar', {'veces': 4}, 'Proveedor de correo caído (falla todos los intentos)')
    p = ctx.ver_admin(adm, c)
    r = adm.post(f'/api/admin/pedidos/{c}/aprobar', {'version': p['version']})
    ctx.ev.ver('Responde 200 y el pedido queda "En producción"', r.status_code == 200 and r.json()['estado'] == 'En producción', f'{r.status_code} {r.json().get("estado")}')
    cs = [x for x in ctx.correos('rosa.diaz@correo.test') if x['asunto'].endswith('En producción')]
    ctx.ev.ver('El fallo del correo queda registrado sin revertir la operación', cs and cs[0]['estado'] == 'FALLIDO', cs[0]['bitacora'] if cs else None)


@caso('TC-176')
def evento_dos_veces(ctx):
    rosa, adm = ctx.rosa(), ctx.admin()
    c = pedido_adelanto(ctx, rosa)
    ctx.validar(adm, c)
    eid = next(e['id'] for e in ctx.ver_admin(adm, c)['eventos'] if e['accion'].startswith('Pago validado'))
    for _ in range(2):
        ctx.t('POST', '/__test__/reprocesar-evento', {'evento_id': eid}, f'Aviso del evento {eid} ("pago validado") reprocesado')
    cs = [x for x in ctx.correos('rosa.diaz@correo.test') if x['asunto'].endswith('Diseño en revisión')]
    ctx.ev.ver('Rosa recibe un solo correo', len(cs) == 1, len(cs))

# ------------------------------------------------------------ HU-023 Panel

def sembrar(ctx, estado, n, fecha=None, correo='rosa.diaz@correo.test'):
    cuerpo = {'correo': correo, 'n': n, 'estado': estado}
    if fecha:
        cuerpo['fecha_lima'] = fecha
    return ctx.t('POST', '/__test__/sembrar-pedidos', cuerpo, f'{n} pedido(s) sembrado(s) en {estado}' + (f' el {fecha}' if fecha else ''))['codigos']


@caso('TC-177')
def filtrar_por_validar(ctx):
    for i in range(3):
        sembrar(ctx, 'PAGO_POR_VALIDAR', 1, f'2026-12-1{i}T10:00:00')
    for e in ('PENDIENTE_PAGO', 'EN_PRODUCCION', 'ENTREGADO', 'CANCELADO', 'DISENO_EN_REVISION'):
        sembrar(ctx, e, 1)
    adm = ctx.admin()
    r = adm.get('/api/admin/pedidos?estado=Pago por validar').json()
    fechas = [p['fecha'] for p in r['pedidos']]
    ctx.ev.ver('Ve 3 pedidos, el más reciente primero', len(r['pedidos']) == 3 and fechas == sorted(fechas, key=lambda f: f.split()[0][::-1], reverse=True), fechas)
    s = adm.get('/api/admin/resumen').json()
    ctx.ev.ver('El resumen muestra 8 pedidos en total, repartidos por estado', s['total'] == 8 and s['por_estado']['Pago por validar'] == 3, s['por_estado'])


@ejemplos({'TC-178': dict(f='2026-11-30T23:59:59', sale=False), 'TC-179': dict(f='2026-12-01T00:00:00', sale=True),
           'TC-180': dict(f='2026-12-15T23:59:59', sale=True), 'TC-181': dict(f='2026-12-16T00:00:00', sale=False)})
def rango_fechas(ctx, f, sale):
    c = sembrar(ctx, 'EN_PRODUCCION', 1, f)[0]
    r = ctx.admin().get('/api/admin/pedidos?desde=01/12/2026&hasta=15/12/2026').json()
    aparece = c in [p['codigo'] for p in r['pedidos']]
    ctx.ev.ver('El pedido ' + ('aparece' if sale else 'no aparece'), aparece == sale, f'aparece={aparece}')


@caso('TC-182')
def rango_invalido(ctx):
    sembrar(ctx, 'EN_PRODUCCION', 2)
    adm = ctx.admin()
    r = adm.get('/api/admin/pedidos?desde=15/12/2026&hasta=01/12/2026')
    ctx.ev.ver('Responde 422 RANGO_INVALIDO', r.status_code == 422 and cod(r) == 'RANGO_INVALIDO', f'{r.status_code} {cod(r)}')
    v = adm.get('/api/admin/pedidos?cliente=zzzz').json()
    ctx.ev.ver('Muestra "No hay pedidos con estos filtros"', v.get('mensaje') == 'No hay pedidos con estos filtros' and v['pedidos'] == [], v.get('mensaje'))


@caso('TC-183')
def filtro_parcial(ctx):
    sembrar(ctx, 'EN_PRODUCCION', 25)
    sembrar(ctx, 'EN_PRODUCCION', 3, correo='carlos.quispe@correo.test')
    adm = ctx.admin()
    a = adm.get('/api/admin/pedidos?cliente=ROSA&pagina=1').json(); b = adm.get('/api/admin/pedidos?cliente=ROSA&pagina=2').json()
    ctx.ev.ver('La página 1 muestra 20 pedidos y la página 2 muestra 5', (len(a['pedidos']), len(b['pedidos'])) == (20, 5), (len(a['pedidos']), len(b['pedidos'])))
    ctx.ev.ver('Todos son de "Rosa Díaz Quispe"', all(p['cliente'] == 'Rosa Díaz Quispe' for p in a['pedidos'] + b['pedidos']), None)

# ------------------------------------------------------------ HU-024 Zonas

@caso('TC-184')
def crear_zona(ctx):
    adm = ctx.admin()
    r = adm.post('/api/admin/zonas', {'nombre': 'Zona 4', 'costo': '25.00', 'distritos': ['Carabayllo']})
    ctx.ev.ver('Responde 201', r.status_code == 201, r.status_code)
    rosa = ctx.rosa(); ctx.agregar(rosa, 'Taza blanca', 2)
    c = rosa.get('/api/carrito?modalidad=delivery&distrito=Carabayllo').json()
    ctx.ev.ver('Un cliente puede elegir delivery a Carabayllo por S/ 25.00', c.get('delivery') == '25.00', c.get('delivery'))


@ejemplos({'TC-185': dict(costo='-0.01', st=422), 'TC-186': dict(costo='0.00', st=200), 'TC-187': dict(costo='100.00', st=200), 'TC-188': dict(costo='100.01', st=422)})
def costo_fronteras(ctx, costo, st):
    adm = ctx.admin()
    z1 = next(z for z in adm.get('/api/admin/zonas', registrar=False).json()['zonas'] if z['nombre'] == 'Zona 1')
    r = adm.patch(f'/api/admin/zonas/{z1["id"]}', {'costo': costo})
    ctx.ev.ver(f'Responde {st}' + (' COSTO_INVALIDO' if st == 422 else ''), r.status_code == st and (st == 200 or cod(r) == 'COSTO_INVALIDO'), f'{r.status_code} {cod(r) or ""}')


@caso('TC-189')
def distritos_zonas(ctx):
    adm = ctx.admin(); rosa = ctx.rosa()
    p = ctx.pedido(rosa, [('Taza blanca', 2, {})], modalidad='delivery', distrito='La Molina')
    zs = {z['nombre']: z for z in adm.get('/api/admin/zonas', registrar=False).json()['zonas']}
    a = adm.patch(f'/api/admin/zonas/{zs["Zona 1"]["id"]}', {'agregar_distritos': ['Miraflores']})
    ctx.ev.ver('Agregar "Miraflores" a Zona 1 responde 409 DISTRITO_EN_OTRA_ZONA', a.status_code == 409 and cod(a) == 'DISTRITO_EN_OTRA_ZONA', f'{a.status_code} {cod(a)}')
    b = adm.patch(f'/api/admin/zonas/{zs["Zona 1"]["id"]}', {'agregar_distritos': ['Gotham']})
    ctx.ev.ver('Agregar "Gotham" responde 422 DISTRITO_INVALIDO', b.status_code == 422 and cod(b) == 'DISTRITO_INVALIDO', f'{b.status_code} {cod(b)}')
    adm.patch(f'/api/admin/zonas/{zs["Zona 3"]["id"]}', {'activo': False})
    ctx.agregar(rosa, 'Taza blanca', 1)
    c = rosa.get('/api/carrito?modalidad=delivery&distrito=La Molina')
    ctx.ev.ver('Con la Zona 3 desactivada, "La Molina" responde 422 DISTRITO_SIN_COBERTURA', c.status_code == 422 and cod(c) == 'DISTRITO_SIN_COBERTURA', f'{c.status_code} {cod(c)}')
    q = rosa.get(f'/api/pedidos/{p["codigo"]}').json()
    ctx.ev.ver(f'El pedido {p["codigo"]}, confirmado con Zona 3, conserva su costo S/ 20.00', q['delivery'] == '20.00', q['delivery'])


@caso('TC-190')
def costo_mientras_confirma(ctx):
    adm, rosa, carlos = ctx.admin(), ctx.rosa(), ctx.carlos()
    pc = ctx.pedido(carlos, [('Llavero', 10, {'forma': 'circular'})], modalidad='delivery', distrito='Lince', receptor='Carlos Quispe')
    ctx.ev.prep(f'Carlos confirmó antes del cambio: {pc["codigo"]} con delivery S/ {pc["delivery"]}')
    ctx.agregar(rosa, 'Llavero', 10, forma='rectangular')
    z1 = next(z for z in adm.get('/api/admin/zonas', registrar=False).json()['zonas'] if z['nombre'] == 'Zona 1')
    adm.patch(f'/api/admin/zonas/{z1["id"]}', {'costo': '12.00'})
    p = rosa.post('/api/pedidos', {**BASE_ENTREGA, 'distrito': 'Lince'}).json()
    ctx.ev.ver('El pedido de Rosa guarda S/ 12.00 (subtotal S/ 80.00)', (p['subtotal'], p['delivery']) == ('80.00', '12.00'), (p['subtotal'], p['delivery']))
    q = carlos.get(f'/api/pedidos/{pc["codigo"]}').json()
    ctx.ev.ver('El pedido confirmado antes del cambio conserva S/ 10.00', q['delivery'] == '10.00', q['delivery'])

# ------------------------------------------------------------ transversales

@caso('TC-191')
def e2e_total(ctx):
    v = ctx.visitante(); v.actor = 'Lucía (nueva clienta)'
    v.post('/api/registro', {'nombres': 'Lucía', 'apellidos': 'Ramos Vera', 'correo': 'lucia.ramos@correo.test', 'celular': '945678123',
                             'contrasena': 'Blz2026clave', 'consentimiento': True})
    adm = ctx.admin()
    a = v.subir('iniciales.png', png(1600, 1600)).json()
    v.post('/api/carrito/lineas', {'variante_id': ctx.variante('Llavero', forma='rectangular'), 'cantidad': 3, 'archivo_id': a['id']})
    p = v.post('/api/pedidos', {'receptor': 'Lucía Ramos', 'celular': '945678123', 'modalidad': 'recojo'}).json()
    c = p['codigo']
    comp = v.subir('yape.jpg', jpg(600, 800), 'comprobante').json()
    v.post(f'/api/pedidos/{c}/pagos', {'tipo': 'total', 'medio': 'Yape', 'operacion': ctx.op(), 'comprobante_id': comp['id']})
    adm.actor = 'Administradora'
    pa = ctx.ver_admin(adm, c)
    adm.post(f'/api/admin/pagos/{pa["pagos"][0]["id"]}/validar', {'version': pa['version']})
    adm.post(f'/api/admin/pedidos/{c}/aprobar', {'version': ctx.ver_admin(adm, c)['version']})
    adm.post(f'/api/admin/pedidos/{c}/avanzar', {'hacia': 'Listo para entrega', 'version': ctx.ver_admin(adm, c)['version']})
    adm.post(f'/api/admin/pedidos/{c}/avanzar', {'hacia': 'Entregado', 'version': ctx.ver_admin(adm, c)['version']})
    f = v.get(f'/api/pedidos/{c}').json()
    ctx.ev.ver('Pedido "Entregado" con total S/ 24.00', (f['estado'], f['total']) == ('Entregado', '24.00'), (f['estado'], f['total']))
    ctx.ev.ver('6 eventos en el historial', len(f['eventos']) == 6, [e['accion'] for e in f['eventos']])
    cs = [x for x in ctx.correos('lucia.ramos@correo.test') if x['asunto'].startswith(f'Tu pedido {c}')]
    ctx.ev.ver('Un correo a Lucía por cada cambio de estado (6)', len(cs) == 6, [x['asunto'].split(': ')[-1] for x in cs])


@caso('TC-192')
def e2e_adelanto(ctx):
    rosa, adm = ctx.rosa(registrar=True), ctx.admin(registrar=True)
    p = ctx.pedido(rosa, [('Taza blanca', 12, {})], modalidad='delivery', distrito='Miraflores', registrar=True)
    c = p['codigo']
    ctx.pagar(rosa, c, 'adelanto', registrar=True); ctx.validar(adm, c, registrar=True)
    ctx.accion_admin(adm, c, 'observar', registrar=True, comentario='El logo se ve pixelado; sube otra versión')
    ctx.corregir(rosa, c, registrar=True); ctx.accion_admin(adm, c, 'aprobar', registrar=True)
    ctx.accion_admin(adm, c, 'avanzar', registrar=True, hacia='Listo para entrega')
    ctx.pagar(rosa, c, 'saldo', registrar=True); ctx.validar(adm, c, 'saldo', registrar=True)
    ctx.accion_admin(adm, c, 'avanzar', registrar=True, hacia='Entregado')
    f = rosa.get(f'/api/pedidos/{c}').json()
    val = [x for x in f['pagos'] if x['estado'] == 'Validado']
    ctx.ev.ver('Pedido "Entregado"', f['estado'] == 'Entregado', f['estado'])
    ctx.ev.ver('Dos pagos validados que suman S/ 252.60', len(val) == 2 and sum(float(x['monto']) for x in val) == 252.60, [x['monto'] for x in val])
    ctx.ev.ver('Diseño en versión 2 e historial completo', f['lineas'][0]['version_diseno'] == 2 and len(f['eventos']) >= 10, f'{f["lineas"][0]["version_diseno"]}; {len(f["eventos"])} eventos')


@caso('TC-193')
def e2e_rechazo_48h(ctx):
    rosa, adm = ctx.rosa(), ctx.admin()
    s0 = ctx.insumo(adm, 'Polo blanco M')['stock']
    p = ctx.pedido(rosa, [('Polo', 5, {'color': 'blanco', 'talla': 'M'})], registrar=True)
    c = p['codigo']
    ctx.pagar(rosa, c, registrar=True)
    pa = ctx.ver_admin(adm, c)
    adm.post(f'/api/admin/pagos/{pa["pagos"][0]["id"]}/rechazar', {'motivo': 'Comprobante ilegible', 'version': pa['version']})
    ctx.reloj(avanzar=48 * 3600, desc='Reloj avanzado 48 h sin un nuevo pago')
    rosa, adm = ctx.rosa(), ctx.admin()   # las sesiones anteriores vencieron por inactividad (D-06)
    f = rosa.get(f'/api/pedidos/{c}').json()
    ctx.ev.ver('Pedido "Cancelado" por el sistema', f['estado'] == 'Cancelado' and f['eventos'][-1]['usuario'] == 'Sistema', (f['estado'], f['eventos'][-1]['usuario']))
    ctx.ev.ver('Reembolso "No aplica" (el único pago fue rechazado)', f['reembolso'] == 'No aplica', f['reembolso'])
    s = ctx.insumo(adm, 'Polo blanco M')['stock']
    ctx.ev.ver('El stock del polo blanco M se devuelve', s == s0, f'{s} (inicial {s0})')


@caso('TC-194')
def xss_nombre(ctx):
    r = ctx.visitante().post('/api/registro', {'nombres': '<img src=x onerror=alert(1)>', 'apellidos': 'Prueba', 'correo': 'xss@correo.test',
                                               'celular': '987654321', 'contrasena': 'Blz2026clave', 'consentimiento': True})
    ctx.ev.ver('Responde 422 NOMBRE_INVALIDO; el texto no se guarda', r.status_code == 422 and cod(r) == 'NOMBRE_INVALIDO', f'{r.status_code} {cod(r)}')


@caso('TC-195')
def inyeccion_sql(ctx):
    sembrar(ctx, 'EN_PRODUCCION', 8)
    r = ctx.admin().get("/api/admin/pedidos?cliente=' OR '1'='1")
    j = r.json()
    ctx.ev.ver('Responde 200 con 0 resultados y "No hay pedidos con estos filtros"', r.status_code == 200 and j['pedidos'] == [] and j.get('mensaje') == 'No hay pedidos con estos filtros', f'{r.status_code} total={j.get("total")}')


@caso('TC-196')
def csrf(ctx):
    rosa = ctx.rosa(); ctx.agregar(rosa, 'Taza blanca', 2)
    r = rosa.post('/api/pedidos', {'receptor': 'Rosa Díaz', 'celular': '987654321', 'modalidad': 'recojo'}, sin_csrf=True,
                  headers={'Origin': 'https://sitio-malicioso.test'})
    ctx.ev.ver('Responde 403 CSRF_INVALIDO', r.status_code == 403 and cod(r) == 'CSRF_INVALIDO', f'{r.status_code} {cod(r)}')
    n = rosa.get('/api/pedidos').json()['total']
    ctx.ev.ver('No se crea el pedido', n == 0, n)


@caso('TC-197')
def hash_clave(ctx):
    u = ctx.t('GET', '/__test__/usuario?correo=rosa.diaz@correo.test', desc='Consulta del registro de Rosa en la base de datos (entorno de prueba)')
    clave = u['clave']
    ctx.ev.nota(f'Valor guardado: {clave[:22]}… ({len(clave)} caracteres)')
    ctx.ev.ver('El campo no contiene "Blz2026clave"', 'Blz2026clave' not in clave, None)
    ctx.ev.ver('Contiene un hash con sal (PBKDF2-SHA256)', clave.startswith('pbkdf2_sha256$') and len(clave.split('$')[1]) == 32, clave.split('$')[0])


@caso('TC-198')
def historial_inalterable(ctx):
    rosa, adm = ctx.rosa(), ctx.admin()
    c = ctx.llevar_a(rosa, adm, 'Diseño en revisión')
    e = ctx.ver_admin(adm, c)['eventos'][0]
    a = adm.pedir('PUT', f'/api/admin/eventos/{e["id"]}', json_={'accion': 'Editado'})
    b = adm.pedir('DELETE', f'/api/admin/eventos/{e["id"]}')
    ctx.ev.ver('Editar y borrar un evento responden 405', (a.status_code, b.status_code) == (405, 405), (a.status_code, b.status_code))
    g = adm.get(f'/api/admin/eventos/{e["id"]}').json()
    ctx.ev.ver('El historial no cambia', g['accion'] == 'Pedido confirmado', g['accion'])


@caso('TC-200')
def carga(ctx):
    sembrar(ctx, 'EN_PRODUCCION', 200)
    clientes = []
    for i in range(50):
        cl = ctx.visitante(); cl.login('rosa.diaz@correo.test', 'Blz2026clave', registrar=False); clientes.append(cl)
    vid = ctx.variante('Polo', color='blanco', talla='M')
    tiempos = {'catalogo': [], 'cotizar': [], 'mis_pedidos': []}
    errores = [0]; fin = time.time() + 120; lock = threading.Lock()
    def usuario(cl):
        while time.time() < fin:
            for op, f in (('catalogo', lambda: cl.get('/api/productos', registrar=False)),
                          ('cotizar', lambda: cl.post('/api/cotizar', {'variante_id': vid, 'cantidad': 12}, registrar=False)),
                          ('mis_pedidos', lambda: cl.get('/api/pedidos', registrar=False))):
                t0 = time.time(); r = f(); dtm = time.time() - t0
                with lock:
                    tiempos[op].append(dtm)
                    if r.status_code >= 500:
                        errores[0] += 1
    ctx.ev.prep('50 usuarios simulados durante 120 s recorriendo catálogo, cotización y "Mis pedidos" (200 pedidos sembrados)')
    with ThreadPoolExecutor(50) as ex:
        list(ex.map(usuario, clientes))
    for op, ts in tiempos.items():
        p95 = sorted(ts)[int(len(ts) * 0.95) - 1]
        ctx.ev.ver(f'{op}: p95 ≤ 3 s', p95 <= 3, f'{len(ts)} peticiones; p50 {statistics.median(ts):.3f} s; p95 {p95:.3f} s')
    ctx.ev.ver('0 errores 5xx', errores[0] == 0, errores[0])
