"""BLZ Sublimación — MVP simulado de la tienda web.

Sistema bajo prueba del proyecto final de QA. Implementa las reglas de
docs/04_historias_usuario_refinadas.md (v2.0).

Ejecutar:
    pip install -r requirements.txt
    BLZ_MODO_PRUEBA=1 uvicorn servidor:app --port 8765

Con BLZ_MODO_PRUEBA=1 se habilitan las rutas /__test__/* (reloj controlable,
buzón de correo, fallos inyectables y datos semilla), que no existirían en producción.
"""
import os, re, json, sqlite3, threading, secrets, hashlib, hmac, struct, shutil
import datetime as dt
from decimal import Decimal, InvalidOperation
from fastapi import FastAPI, Request, UploadFile, File, Form, Body
from fastapi.responses import JSONResponse, FileResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.exceptions import RequestValidationError

BASE = os.path.dirname(os.path.abspath(__file__))
DATOS = os.environ.get('BLZ_DATOS', os.path.join(BASE, 'datos'))
MODO_PRUEBA = os.environ.get('BLZ_MODO_PRUEBA', '0') == '1'
LIMA = dt.timezone(dt.timedelta(hours=-5))
UTC = dt.timezone.utc
LOCK = threading.RLock()
FIRMA = secrets.token_bytes(32)
ADMIN_CORREO = 'admin@blzsublimacion.test'
RELOJ = {'fijo': None}
CORREO = {'fallos_pendientes': 0}

# ---------------------------------------------------------------- utilidades

def ahora():
    return RELOJ['fijo'] or dt.datetime.now(UTC)

def iso(t):
    return t.astimezone(UTC).isoformat()

def de_iso(s):
    return dt.datetime.fromisoformat(s)

def lima(t):
    return t.astimezone(LIMA)

def fmt_fh(t):
    return lima(t).strftime('%d/%m/%Y %H:%M')

def fmt_f(d):
    return d.strftime('%d/%m/%Y')

def soles(c):
    return f'{c // 100}.{c % 100:02d}'

def pct_desc(q):
    return 15 if q >= 50 else 10 if q >= 12 else 0

def unit_final(base, q):
    p = pct_desc(q)
    return (base * (100 - p) + 50) // 100          # redondeo mitad hacia arriba

def mitad(total):
    return (total * 50 + 50) // 100

def habiles(desde, n):
    d, k = desde, 0
    while k < n:
        d += dt.timedelta(days=1)
        if d.weekday() != 6:                          # domingo no cuenta
            k += 1
    return d

def hsh(s):
    return hashlib.sha256(s.encode()).hexdigest()

def hash_clave(clave, sal=None):
    sal = sal or secrets.token_hex(16)
    h = hashlib.pbkdf2_hmac('sha256', clave.encode(), sal.encode(), 120_000).hex()
    return f'pbkdf2_sha256${sal}${h}'

def clave_ok(clave, guardado):
    try:
        _, sal, h = guardado.split('$')
    except ValueError:
        return False
    return hmac.compare_digest(hash_clave(clave, sal).split('$')[2], h)


class E(Exception):
    def __init__(self, status, codigo, mensaje, campo=None, **extra):
        self.status, self.codigo, self.mensaje, self.campo, self.extra = status, codigo, mensaje, campo, extra


EST = {'PENDIENTE_PAGO': 'Pendiente de pago', 'PAGO_POR_VALIDAR': 'Pago por validar',
       'DISENO_EN_REVISION': 'Diseño en revisión', 'DISENO_OBSERVADO': 'Diseño observado',
       'EN_PRODUCCION': 'En producción', 'LISTO_ENTREGA': 'Listo para entrega',
       'ENTREGADO': 'Entregado', 'CANCELADO': 'Cancelado'}
EST_INV = {v.lower(): k for k, v in EST.items()}
PAGO_EST = {'POR_VALIDAR': 'Por validar', 'VALIDADO': 'Validado', 'RECHAZADO': 'Rechazado'}
REEMB = {'NO_APLICA': 'No aplica', 'PENDIENTE': 'Pendiente', 'REALIZADO': 'Realizado', 'NO_CORRESPONDE': 'No corresponde'}
CANCELABLES = ('PENDIENTE_PAGO', 'PAGO_POR_VALIDAR', 'DISENO_EN_REVISION', 'DISENO_OBSERVADO')
SALDO_ESTADOS = ('DISENO_EN_REVISION', 'DISENO_OBSERVADO', 'EN_PRODUCCION', 'LISTO_ENTREGA')
MOTIVOS_CLIENTE = ('Ya no lo necesito', 'Me equivoqué en el pedido', 'Demora en la atención', 'Otro')

RE_NOMBRE = re.compile(r"^[A-Za-zÁÉÍÓÚÜÑáéíóúüñ' -]{2,50}$")
RE_RECEPTOR = re.compile(r"^[A-Za-zÁÉÍÓÚÜÑáéíóúüñ' .-]{2,100}$")
RE_CORREO = re.compile(r'^[^@\s]+@[^@\s]+\.[^@\s]+$')
RE_CELULAR = re.compile(r'^9\d{8}$')
RE_TEXTO = re.compile(r"^[A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9 .,!?&'-]*$")
RE_OPERACION = re.compile(r'^[A-Za-z0-9]{6,20}$')

DISTRITOS_LIMA = ['Ancón', 'Ate', 'Barranco', 'Breña', 'Carabayllo', 'Chaclacayo', 'Chorrillos', 'Cieneguilla',
    'Comas', 'El Agustino', 'Independencia', 'Jesús María', 'La Molina', 'La Victoria', 'Lima', 'Lince',
    'Los Olivos', 'Lurigancho', 'Lurín', 'Magdalena del Mar', 'Miraflores', 'Pachacámac', 'Pucusana',
    'Pueblo Libre', 'Puente Piedra', 'Punta Hermosa', 'Punta Negra', 'Rímac', 'San Bartolo', 'San Borja',
    'San Isidro', 'San Juan de Lurigancho', 'San Juan de Miraflores', 'San Luis', 'San Martín de Porres',
    'San Miguel', 'Santa Anita', 'Santa María del Mar', 'Santa Rosa', 'Santiago de Surco', 'Surquillo',
    'Villa El Salvador', 'Villa María del Triunfo']

# Catálogo: atributos permitidos por categoría (variantes aptas para sublimación, D-12)
CATEGORIAS = {
    'Polo':            {'orden': ['color', 'talla'], 'permitidos': {'color': ['blanco', 'gris claro', 'celeste', 'rosado'], 'talla': ['S', 'M', 'L', 'XL']}},
    'Gorra':           {'orden': ['visera'], 'permitidos': {'visera': ['negra', 'azul', 'roja']}},
    'Taza blanca':     {'orden': ['capacidad'], 'permitidos': {'capacidad': ['11 oz']}},
    'Taza mágica':     {'orden': ['capacidad'], 'permitidos': {'capacidad': ['11 oz']}},
    'Plato':           {'orden': ['tamaño'], 'permitidos': {'tamaño': ['20 cm']}},
    'Tomatodo':        {'orden': ['capacidad'], 'permitidos': {'capacidad': ['500 ml', '750 ml']}},
    'Llavero':         {'orden': ['forma'], 'permitidos': {'forma': ['rectangular', 'circular']}},
    'Bolsa de tela':   {'orden': ['tamaño'], 'permitidos': {'tamaño': ['35 × 40 cm']}},
    'Lámina de metal': {'orden': ['tamaño'], 'permitidos': {'tamaño': ['A5', 'A4']}},
    'Prueba':          {'orden': ['modelo'], 'permitidos': None},     # productos de prueba creados por QA
}

# ---------------------------------------------------------------- base de datos
_con = {'c': None}

def db():
    return _con['c']

ESQUEMA = """
create table usuarios(id integer primary key, nombres text, apellidos text, correo text unique, celular text,
  clave text, rol text, estado text default 'ACTIVO', fallos integer default 0, bloqueado_hasta text,
  consentimiento text, creado text);
create table sesiones(id integer primary key, token text unique, usuario_id integer, csrf text, ultima text,
  revocada integer default 0, creada text);
create table recuperaciones(id integer primary key, usuario_id integer, token text, emitido text, usado integer default 0,
  invalidado integer default 0);
create table insumos(id integer primary key, nombre text unique, stock integer, minimo integer, alerta_activa integer default 0);
create table ajustes_stock(id integer primary key, insumo_id integer, antes integer, despues integer, motivo text, fecha text);
create table productos(id integer primary key, nombre text, categoria text, descripcion text, area_w integer,
  area_h integer, activo integer default 1);
create table variantes(id integer primary key, producto_id integer, atributos text, clave text, precio integer,
  insumo_id integer, activo integer default 1, unique(producto_id, clave));
create table archivos(id integer primary key, usuario_id integer, proposito text, nombre text, ruta text, tipo text,
  bytes integer, ancho integer, alto integer, creado text);
create table carrito(id integer primary key, usuario_id integer, variante_id integer, cantidad integer,
  archivo_id integer, texto text, creado text);
create table zonas(id integer primary key, nombre text unique, costo integer, activo integer default 1);
create table zona_distritos(distrito text unique, zona_id integer);
create table secuencias(anio integer primary key, ultimo integer);
create table pedidos(id integer primary key, codigo text unique, usuario_id integer, estado text, version integer,
  modalidad text, distrito text, direccion text, referencia text, receptor text, celular text, subtotal integer,
  descuento integer, delivery integer, total integer, unidades integer, fecha_estimada text, creado text,
  entro_pendiente text, observaciones integer default 0, reembolso text default 'NO_APLICA', saldo_pagado integer default 0,
  entregado_en text, idem_key text, idem_hash text);
create table pedido_lineas(id integer primary key, pedido_id integer, variante_id integer, descripcion text, insumo_id integer,
  cantidad integer, unit_base integer, unit_final integer, pct integer, total integer, archivo_id integer, texto text,
  version_diseno integer default 1);
create table disenos(id integer primary key, linea_id integer, version integer, archivo_id integer, texto text, fecha text);
create table pagos(id integer primary key, pedido_id integer, tipo text, medio text, operacion text, comprobante_id integer,
  monto integer, estado text, motivo text, idem_key text, idem_hash text, creado text, revisado text);
create table eventos(id integer primary key, pedido_id integer, fecha text, usuario text, desde text, hacia text,
  accion text, comentario text);
create table correos(id integer primary key, para text, asunto text, cuerpo text, clave text, estado text, intentos integer,
  bitacora text, creado text, unique(clave, para));
create table alertas(id integer primary key, tipo text, texto text, fecha text);
"""

PRODUCTOS = [
    ('Polo', 'Polo', 'Polo de poliéster para sublimación. Área de impresión frontal de 25 × 30 cm.', 400, 480,
     [({'color': c, 'talla': t}, 3500) for c in ['blanco', 'gris claro', 'celeste', 'rosado'] for t in ['S', 'M', 'L', 'XL']
      if not (c == 'celeste' and t == 'L')]),
    ('Gorra', 'Gorra', 'Gorra con frente blanco de poliéster. Área de impresión de 10 × 6 cm.', 500, 300,
     [({'visera': v}, 2800) for v in ['negra', 'azul', 'roja']]),
    ('Taza blanca', 'Taza blanca', 'Taza de cerámica con recubrimiento para sublimar, 11 oz. Área de 20 × 9 cm.', 800, 400,
     [({'capacidad': '11 oz'}, 2200)]),
    ('Taza mágica', 'Taza mágica', 'Taza que revela el diseño con el calor, 11 oz. Área de 20 × 9 cm.', 800, 400,
     [({'capacidad': '11 oz'}, 3000)]),
    ('Plato', 'Plato', 'Plato de cerámica con recubrimiento, 20 cm. Área circular de 16 cm.', 440, 440,
     [({'tamaño': '20 cm'}, 2500)]),
    ('Tomatodo', 'Tomatodo', 'Tomatodo de aluminio para sublimar. Área envolvente de 20 × 12 cm.', 600, 360,
     [({'capacidad': '500 ml'}, 3200), ({'capacidad': '750 ml'}, 3800)]),
    ('Llavero', 'Llavero', 'Llavero de MDF para sublimar, a dos caras. Área de 5 × 3 cm.', 500, 300,
     [({'forma': 'rectangular'}, 800), ({'forma': 'circular'}, 800)]),
    ('Bolsa de tela', 'Bolsa de tela', 'Bolsa de tela de poliéster, 35 × 40 cm. Área de 28 × 28 cm.', 440, 440,
     [({'tamaño': '35 × 40 cm'}, 1800)]),
    ('Lámina de metal', 'Lámina de metal', 'Lámina de aluminio para sublimar, ideal para cuadros y placas.', 560, 400,
     [({'tamaño': 'A5'}, 2500), ({'tamaño': 'A4'}, 4000)]),
]

ZONAS = [('Zona 1', 1000, ['Lima', 'Breña', 'Jesús María', 'Lince', 'Pueblo Libre', 'Magdalena del Mar', 'San Miguel']),
         ('Zona 2', 1500, ['Miraflores', 'San Isidro', 'Surquillo', 'San Borja', 'Barranco', 'La Victoria', 'San Luis']),
         ('Zona 3', 2000, ['Santiago de Surco', 'La Molina', 'Chorrillos', 'Ate', 'San Juan de Lurigancho', 'Los Olivos',
                           'San Martín de Porres', 'Independencia', 'Comas', 'Rímac'])]


def clave_attr(cat, attrs):
    orden = CATEGORIAS[cat]['orden']
    return '|'.join(str(attrs.get(k, '')) for k in orden) if orden != ['modelo'] else str(attrs.get('modelo', ''))


def nombre_variante(prod_nombre, cat, attrs):
    vals = [attrs[k] for k in CATEGORIAS[cat]['orden'] if k in attrs]
    if cat == 'Gorra':
        vals = ['visera ' + attrs['visera']]
    return (prod_nombre + ' ' + ' '.join(vals)).strip()


def inicializar(solo_admin=False):
    with LOCK:
        if _con['c'] is not None:
            _con['c'].close()
        os.makedirs(DATOS, exist_ok=True)
        ruta = os.path.join(DATOS, 'blz.db')
        if os.path.exists(ruta):
            os.remove(ruta)
        shutil.rmtree(os.path.join(DATOS, 'archivos'), ignore_errors=True)
        os.makedirs(os.path.join(DATOS, 'archivos'), exist_ok=True)
        c = sqlite3.connect(ruta, check_same_thread=False, isolation_level=None)
        c.row_factory = sqlite3.Row
        c.executescript(ESQUEMA)
        _con['c'] = c
        sembrar(c, solo_admin)


def sembrar(c, solo_admin=False):
    t = iso(ahora())
    usuarios = [('Rosa', 'Díaz Quispe', 'rosa.diaz@correo.test', '987654321', 'Blz2026clave', 'cliente'),
                                 ('Carlos', 'Quispe Ramos', 'carlos.quispe@correo.test', '912345678', 'Blz2026clave', 'cliente'),
                                 ('Administradora', 'BLZ', ADMIN_CORREO, '999888777', 'Blz2026Admin', 'administradora')]
    for n, a, co, ce, cl, rol in (usuarios[2:] if solo_admin else usuarios):
        c.execute('insert into usuarios(nombres,apellidos,correo,celular,clave,rol,consentimiento,creado) values(?,?,?,?,?,?,?,?)',
                  (n, a, co, ce, hash_clave(cl), rol, t, t))
    for nombre, cat, desc, aw, ah, vars_ in PRODUCTOS:
        pid = c.execute('insert into productos(nombre,categoria,descripcion,area_w,area_h) values(?,?,?,?,?)',
                        (nombre, cat, desc, aw, ah)).lastrowid
        for attrs, precio in vars_:
            ins = nombre_variante(nombre, cat, attrs)
            c.execute('insert or ignore into insumos(nombre,stock,minimo) values(?,100,10)', (ins,))
            iid = c.execute('select id from insumos where nombre=?', (ins,)).fetchone()[0]
            c.execute('insert into variantes(producto_id,atributos,clave,precio,insumo_id) values(?,?,?,?,?)',
                      (pid, json.dumps(attrs, ensure_ascii=False), clave_attr(cat, attrs), precio, iid))
    c.execute("insert or ignore into insumos(nombre,stock,minimo) values('Polo celeste L',100,10)")
    for nombre, costo, ds in ZONAS:
        zid = c.execute('insert into zonas(nombre,costo) values(?,?)', (nombre, costo)).lastrowid
        for d in ds:
            c.execute('insert into zona_distritos values(?,?)', (d, zid))

# ---------------------------------------------------------------- app
app = FastAPI(title='BLZ Sublimación — MVP simulado', docs_url='/api/docs', openapi_url='/api/openapi.json')


@app.exception_handler(E)
async def manejar_e(request, exc: E):
    cuerpo = {'codigo': exc.codigo, 'mensaje': exc.mensaje}
    if exc.campo:
        cuerpo['campo'] = exc.campo
    cuerpo.update(exc.extra)
    return JSONResponse(cuerpo, status_code=exc.status)


@app.exception_handler(RequestValidationError)
async def manejar_val(request, exc):
    return JSONResponse({'codigo': 'DATOS_INVALIDOS', 'mensaje': 'Revisa los datos enviados.'}, status_code=422)


@app.middleware('http')
async def barrido(request: Request, call_next):
    if request.url.path.startswith('/api'):
        with LOCK:
            if db().in_transaction:
                db().execute('rollback')
            cancelar_vencidos()
    return await call_next(request)


def cancelar_vencidos():
    c = db()
    limite = ahora() - dt.timedelta(hours=48)
    for p in c.execute("select * from pedidos where estado='PENDIENTE_PAGO'").fetchall():
        if de_iso(p['entro_pendiente']) <= limite:
            c.execute('begin')
            devolver_stock(p['id'])
            c.execute("update pedidos set estado='CANCELADO', version=version+1 where id=?", (p['id'],))
            evento(p['id'], 'Sistema', 'PENDIENTE_PAGO', 'CANCELADO', 'Cancelación automática', '48 h sin pago registrado')
            c.execute('commit')
            notificar_estado(p['id'], incluir_admin=True)

# ---------------------------------------------------------------- sesión

def cuerpo_json(b):
    return b if isinstance(b, dict) else {}


def sesion_de(request: Request, requerida=True, rol=None, csrf=True):
    c = db()
    tok = request.cookies.get('sesion')
    s = c.execute('select * from sesiones where token=? and revocada=0', (hsh(tok),)).fetchone() if tok else None
    u = None
    if s:
        u = c.execute('select * from usuarios where id=?', (s['usuario_id'],)).fetchone()
        if ahora() - de_iso(s['ultima']) >= dt.timedelta(minutes=30) or u['estado'] != 'ACTIVO':
            c.execute('update sesiones set revocada=1 where id=?', (s['id'],))
            s = None
    if not s:
        if requerida:
            raise E(401, 'NO_AUTENTICADO', 'Inicia sesión para continuar.')
        return None
    if csrf and request.method in ('POST', 'PATCH', 'PUT', 'DELETE') and request.headers.get('X-CSRF-Token') != s['csrf']:
        raise E(403, 'CSRF_INVALIDO', 'Solicitud no válida. Recarga la página e inténtalo de nuevo.')
    if rol and u['rol'] != rol:
        raise E(403, 'SIN_PERMISO', 'No tienes permiso para esta operación.')
    c.execute('update sesiones set ultima=? where id=?', (iso(ahora()), s['id']))
    return dict(u)


def abrir_sesion(uid):
    tok, csrf = secrets.token_urlsafe(32), secrets.token_urlsafe(16)
    db().execute('insert into sesiones(token,usuario_id,csrf,ultima,creada) values(?,?,?,?,?)',
                 (hsh(tok), uid, csrf, iso(ahora()), iso(ahora())))
    return tok, csrf


def respuesta_con_sesion(contenido, tok, csrf, status=200):
    resp = JSONResponse(contenido, status_code=status)
    resp.set_cookie('sesion', tok, httponly=True, secure=True, samesite='lax', path='/')
    resp.set_cookie('csrf', csrf, httponly=False, secure=True, samesite='lax', path='/')
    return resp


def usuario_json(u):
    return {'id': u['id'], 'nombres': u['nombres'], 'apellidos': u['apellidos'], 'correo': u['correo'], 'rol': u['rol']}


def validar_clave(cl):
    if not isinstance(cl, str) or not (8 <= len(cl) <= 64) or not re.search(r'[A-Za-zÁÉÍÓÚÑáéíóúñ]', cl) or not re.search(r'\d', cl):
        raise E(422, 'CONTRASENA_INVALIDA', 'La contraseña debe tener de 8 a 64 caracteres, con al menos una letra y un número.', 'contrasena')


@app.post('/api/registro')
def registro(request: Request, body: dict = Body(default={})):
    with LOCK:
        b = cuerpo_json(body)
        if b.get('consentimiento') is not True:
            raise E(422, 'CONSENTIMIENTO_REQUERIDO', 'Debes aceptar el tratamiento de tus datos personales.', 'consentimiento')
        nom, ape = str(b.get('nombres', '')).strip(), str(b.get('apellidos', '')).strip()
        if not RE_NOMBRE.match(nom):
            raise E(422, 'NOMBRE_INVALIDO', 'Los nombres deben tener de 2 a 50 letras.', 'nombres')
        if not RE_NOMBRE.match(ape):
            raise E(422, 'NOMBRE_INVALIDO', 'Los apellidos deben tener de 2 a 50 letras.', 'apellidos')
        correo = str(b.get('correo', '')).strip().lower()
        if len(correo) > 100 or not RE_CORREO.match(correo):
            raise E(422, 'CORREO_INVALIDO', 'Ingresa un correo válido.', 'correo')
        cel = str(b.get('celular', '')).strip()
        if not RE_CELULAR.match(cel):
            raise E(422, 'CELULAR_INVALIDO', 'El celular debe tener 9 dígitos y empezar con 9.', 'celular')
        validar_clave(b.get('contrasena'))
        c = db()
        try:
            c.execute('begin')
            uid = c.execute("insert into usuarios(nombres,apellidos,correo,celular,clave,rol,consentimiento,creado) values(?,?,?,?,?,'cliente',?,?)",
                            (nom, ape, correo, cel, hash_clave(b['contrasena']), iso(ahora()), iso(ahora()))).lastrowid
            u = c.execute('select * from usuarios where id=?', (uid,)).fetchone()
            tok, csrf = abrir_sesion(uid)
            c.execute('commit')
        except sqlite3.IntegrityError:
            c.execute('rollback')
            raise E(409, 'CORREO_REGISTRADO', 'Ese correo ya tiene una cuenta. Inicia sesión o recupera tu contraseña.', 'correo')
        return respuesta_con_sesion({'usuario': usuario_json(u), 'csrf': csrf}, tok, csrf, 201)


@app.post('/api/login')
def login(request: Request, body: dict = Body(default={})):
    with LOCK:
        b = cuerpo_json(body)
        c = db()
        correo = str(b.get('correo', '')).strip().lower()
        u = c.execute('select * from usuarios where correo=?', (correo,)).fetchone()
        malo = E(401, 'CREDENCIALES_INVALIDAS', 'Correo o contraseña incorrectos')
        if not u:
            raise malo
        if u['bloqueado_hasta']:
            if ahora() < de_iso(u['bloqueado_hasta']):
                raise E(423, 'CUENTA_BLOQUEADA', 'Tu cuenta está bloqueada por 15 minutos. Puedes recuperar tu contraseña para entrar ahora.')
            c.execute('update usuarios set bloqueado_hasta=null, fallos=0 where id=?', (u['id'],))
            u = c.execute('select * from usuarios where id=?', (u['id'],)).fetchone()
        if not clave_ok(str(b.get('contrasena', '')), u['clave']):
            fallos = u['fallos'] + 1
            if fallos >= 5:
                c.execute('update usuarios set fallos=0, bloqueado_hasta=? where id=?', (iso(ahora() + dt.timedelta(minutes=15)), u['id']))
                enviar_correo(u['correo'], 'Tu cuenta de BLZ Sublimación fue bloqueada',
                              'Detectamos 5 intentos fallidos. Tu cuenta queda bloqueada por 15 minutos. '
                              'Si no fuiste tú, recupera tu contraseña.', f'bloqueo:{u["id"]}:{iso(ahora())}')
            else:
                c.execute('update usuarios set fallos=? where id=?', (fallos, u['id']))
            raise malo
        c.execute('update usuarios set fallos=0 where id=?', (u['id'],))
        tok, csrf = abrir_sesion(u['id'])
        return respuesta_con_sesion({'usuario': usuario_json(u), 'csrf': csrf}, tok, csrf)


@app.post('/api/logout')
def logout(request: Request):
    with LOCK:
        tok = request.cookies.get('sesion')
        if tok:
            db().execute('update sesiones set revocada=1 where token=?', (hsh(tok),))
        resp = JSONResponse({'mensaje': 'Sesión cerrada'})
        resp.delete_cookie('sesion', path='/')
        return resp


@app.get('/api/sesion')
def sesion(request: Request):
    with LOCK:
        u = sesion_de(request)
        s = db().execute('select csrf from sesiones where token=?', (hsh(request.cookies.get('sesion')),)).fetchone()
        return {'usuario': usuario_json(u), 'csrf': s['csrf']}


@app.post('/api/recuperar')
def recuperar(body: dict = Body(default={})):
    with LOCK:
        c = db()
        correo = str(cuerpo_json(body).get('correo', '')).strip().lower()
        u = c.execute('select * from usuarios where correo=?', (correo,)).fetchone()
        if u:
            c.execute('update recuperaciones set invalidado=1 where usuario_id=? and usado=0', (u['id'],))
            tok = secrets.token_urlsafe(24)
            rid = c.execute('insert into recuperaciones(usuario_id,token,emitido) values(?,?,?)', (u['id'], hsh(tok), iso(ahora()))).lastrowid
            enviar_correo(u['correo'], 'Recupera tu contraseña de BLZ Sublimación',
                          f'Usa este enlace en los próximos 30 minutos: /restablecer.html?token={tok}', f'recuperacion:{rid}')
        return {'mensaje': 'Si el correo está registrado, te enviamos un enlace. Revisa tu bandeja'}


@app.post('/api/restablecer')
def restablecer(body: dict = Body(default={})):
    with LOCK:
        c = db()
        b = cuerpo_json(body)
        r = c.execute('select * from recuperaciones where token=?', (hsh(str(b.get('token', ''))),)).fetchone()
        if not r or r['usado'] or r['invalidado'] or ahora() >= de_iso(r['emitido']) + dt.timedelta(minutes=30):
            raise E(410, 'ENLACE_VENCIDO', 'El enlace venció o ya fue usado. Pide uno nuevo.')
        validar_clave(b.get('contrasena'))
        c.execute('update usuarios set clave=?, fallos=0, bloqueado_hasta=null where id=?', (hash_clave(b['contrasena']), r['usuario_id']))
        c.execute('update sesiones set revocada=1 where usuario_id=?', (r['usuario_id'],))
        c.execute('update recuperaciones set usado=1 where id=?', (r['id'],))
        u = c.execute('select correo from usuarios where id=?', (r['usuario_id'],)).fetchone()
        enviar_correo(u['correo'], 'Tu contraseña de BLZ Sublimación cambió', 'Tu contraseña se cambió y cerramos tus sesiones abiertas.',
                      f'cambio_clave:{r["id"]}')
        return {'mensaje': 'Tu contraseña se actualizó. Ya puedes iniciar sesión.'}

# ---------------------------------------------------------------- catálogo

def variante_json(v):
    ins = db().execute('select stock from insumos where id=?', (v['insumo_id'],)).fetchone()
    return {'id': v['id'], 'atributos': json.loads(v['atributos']), 'precio': soles(v['precio']),
            'disponible': bool(v['activo']) and ins['stock'] >= 1, 'stock': ins['stock']}


def producto_json(p, detalle=False):
    vs = db().execute('select * from variantes where producto_id=? and activo=1', (p['id'],)).fetchall()
    if not vs:
        return None
    vj = [variante_json(v) for v in vs]
    out = {'id': p['id'], 'nombre': p['nombre'], 'categoria': p['categoria'],
           'precio_desde': soles(min(v['precio'] for v in vs)),
           'estado': 'Disponible' if any(v['disponible'] for v in vj) else 'Agotado'}
    if detalle:
        out.update({'descripcion': p['descripcion'], 'area_impresion': {'ancho': p['area_w'], 'alto': p['area_h']},
                    'variantes': vj, 'atributos': CATEGORIAS[p['categoria']]['permitidos'] or {}})
    return out


@app.get('/api/productos')
def productos(pagina: int = 1):
    with LOCK:
        ps = db().execute('select * from productos where activo=1 order by id').fetchall()
        lista = [x for x in (producto_json(p) for p in ps) if x]
        ini = (max(pagina, 1) - 1) * 12
        return {'productos': lista[ini:ini + 12], 'total': len(lista), 'pagina': pagina}


@app.get('/api/productos/{pid}')
def producto(pid: int):
    with LOCK:
        p = db().execute('select * from productos where id=? and activo=1', (pid,)).fetchone()
        j = producto_json(p, True) if p else None
        if not j:
            raise E(404, 'NO_ENCONTRADO', 'Producto no encontrado.')
        return j


def leer_cantidad(q):
    if isinstance(q, bool) or not isinstance(q, int) or not (1 <= q <= 200):
        raise E(422, 'CANTIDAD_FUERA_DE_RANGO', 'La cantidad debe ser un número entero de 1 a 200. Para más de 200 unidades, escríbenos.', 'cantidad')
    return q


def variante_activa(vid):
    v = db().execute('select v.*, p.nombre pn, p.categoria cat, p.activo pa from variantes v join productos p on p.id=v.producto_id where v.id=?', (vid,)).fetchone()
    if not v or not v['activo'] or not v['pa']:
        raise E(404, 'NO_ENCONTRADO', 'Producto no encontrado.')
    return v


@app.post('/api/cotizar')
def cotizar(body: dict = Body(default={})):
    with LOCK:
        b = cuerpo_json(body)
        v = variante_activa(b.get('variante_id'))
        q = leer_cantidad(b.get('cantidad'))
        u = unit_final(v['precio'], q)
        return {'variante_id': v['id'], 'cantidad': q, 'precio_base': soles(v['precio']), 'descuento_pct': pct_desc(q),
                'unitario': soles(u), 'descuento': soles(v['precio'] * q - u * q), 'total': soles(u * q)}


def validar_texto(t):
    t = '' if t is None else str(t)
    t = t.strip()
    if len(t) > 30 or not RE_TEXTO.match(t):
        raise E(422, 'TEXTO_INVALIDO', 'El texto admite hasta 30 caracteres: letras, números, espacios y . , ! ? - & \'', 'texto')
    return t


@app.post('/api/textos/validar')
def textos_validar(body: dict = Body(default={})):
    return {'texto': validar_texto(cuerpo_json(body).get('texto'))}

# ---------------------------------------------------------------- archivos

def dimensiones(datos, tipo):
    if tipo == 'png':
        if len(datos) < 24 or datos[12:16] != b'IHDR':
            return None
        return struct.unpack('>II', datos[16:24])
    if tipo == 'jpg':
        i = 2
        while i + 9 < len(datos):
            if datos[i] != 0xFF:
                return None
            m = datos[i + 1]
            ln = struct.unpack('>H', datos[i + 2:i + 4])[0]
            if m in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                h, w = struct.unpack('>HH', datos[i + 5:i + 9])
                return w, h
            i += 2 + ln
        return None
    return (0, 0)


@app.post('/api/archivos', status_code=201)
async def subir(request: Request, archivo: UploadFile = File(...), proposito: str = Form('diseno')):
    datos = await archivo.read()
    with LOCK:
        u = sesion_de(request)
        limite = 10_485_760 if proposito == 'diseno' else 5_242_880
        if proposito not in ('diseno', 'comprobante'):
            raise E(422, 'PROPOSITO_INVALIDO', 'Tipo de archivo no válido.')
        if len(datos) == 0:
            raise E(422, 'ARCHIVO_INVALIDO', 'El archivo está vacío o dañado.', 'archivo')
        if len(datos) > limite:
            raise E(422, 'ARCHIVO_MUY_GRANDE', f'El archivo supera el máximo de {limite // 1_048_576} MB.', 'archivo')
        if datos[:8] == b'\x89PNG\r\n\x1a\n':
            tipo = 'png'
        elif datos[:3] == b'\xff\xd8\xff':
            tipo = 'jpg'
        elif datos[:5] == b'%PDF-':
            tipo = 'pdf'
        else:
            raise E(422, 'FORMATO_NO_PERMITIDO', 'Solo se aceptan archivos PNG, JPG o PDF.', 'archivo')
        dim = dimensiones(datos, tipo)
        if dim is None:
            raise E(422, 'ARCHIVO_INVALIDO', 'El archivo está vacío o dañado.', 'archivo')
        if proposito == 'diseno' and tipo != 'pdf' and max(dim) < 1500:
            raise E(422, 'RESOLUCION_INSUFICIENTE', 'La imagen debe medir al menos 1500 px en su lado mayor.', 'archivo')
        nombre_seguro = secrets.token_hex(12) + '.' + tipo
        ruta = os.path.join(DATOS, 'archivos', nombre_seguro)
        with open(ruta, 'wb') as f:
            f.write(datos)
        aid = db().execute('insert into archivos(usuario_id,proposito,nombre,ruta,tipo,bytes,ancho,alto,creado) values(?,?,?,?,?,?,?,?,?)',
                           (u['id'], proposito, os.path.basename(archivo.filename or 'archivo'), ruta, tipo, len(datos),
                            dim[0], dim[1], iso(ahora()))).lastrowid
        return {'id': aid, 'nombre': archivo.filename, 'tipo': tipo, 'bytes': len(datos), 'ancho': dim[0], 'alto': dim[1]}


def firma(aid, exp):
    return hmac.new(FIRMA, f'{aid}:{exp}'.encode(), 'sha256').hexdigest()


def puede_ver_archivo(u, a):
    return a and (u['rol'] == 'administradora' or a['usuario_id'] == u['id'])


@app.get('/api/archivos/{aid}/enlace')
def enlace(request: Request, aid: int):
    with LOCK:
        u = sesion_de(request)
        a = db().execute('select * from archivos where id=?', (aid,)).fetchone()
        if not puede_ver_archivo(u, a):
            raise E(404, 'NO_ENCONTRADO', 'Archivo no encontrado.')
        exp = int((ahora() + dt.timedelta(minutes=5)).timestamp())
        return {'url': f'/descargas/{aid}?exp={exp}&firma={firma(aid, exp)}', 'vence': fmt_fh(dt.datetime.fromtimestamp(exp, UTC))}


@app.get('/descargas/{aid}')
def descargar(request: Request, aid: int, exp: int = 0):
    f = request.query_params.get('firma', '')
    with LOCK:
        if not f or not hmac.compare_digest(f, firma(aid, exp)) or ahora().timestamp() >= exp:
            raise E(403, 'ENLACE_DESCARGA_VENCIDO', 'El enlace de descarga venció o no es válido.')
        a = db().execute('select * from archivos where id=?', (aid,)).fetchone()
        if not a:
            raise E(404, 'NO_ENCONTRADO', 'Archivo no encontrado.')
        return FileResponse(a['ruta'], media_type={'png': 'image/png', 'jpg': 'image/jpeg', 'pdf': 'application/pdf'}[a['tipo']])


@app.get('/archivos/{cualquiera:path}')
def ruta_directa(cualquiera: str):
    raise E(403, 'ENLACE_DESCARGA_VENCIDO', 'El enlace de descarga venció o no es válido.')

# ---------------------------------------------------------------- carrito

def zona_de(distrito):
    z = db().execute('select z.* from zona_distritos d join zonas z on z.id=d.zona_id where d.distrito=? and z.activo=1', (distrito,)).fetchone()
    return z


def calcular_carrito(uid, modalidad=None, distrito=None):
    c = db()
    lineas, sub, base_total, unidades = [], 0, 0, 0
    for l in c.execute('select * from carrito where usuario_id=? order by id', (uid,)).fetchall():
        v = c.execute('select v.*, p.nombre pn, p.categoria cat, p.activo pa from variantes v join productos p on p.id=v.producto_id where v.id=?',
                      (l['variante_id'],)).fetchone()
        ins = c.execute('select * from insumos where id=?', (v['insumo_id'],)).fetchone()
        disp = bool(v['activo'] and v['pa'])
        u = unit_final(v['precio'], l['cantidad'])
        desc = nombre_variante(v['pn'], v['cat'], json.loads(v['atributos']))
        lineas.append({'id': l['id'], 'variante_id': v['id'], 'descripcion': desc, 'cantidad': l['cantidad'],
                       'precio_base': soles(v['precio']), 'descuento_pct': pct_desc(l['cantidad']), 'unitario': soles(u),
                       'total': soles(u * l['cantidad']), 'archivo_id': l['archivo_id'], 'texto': l['texto'],
                       'disponible': disp, 'estado': 'Disponible' if disp else 'No disponible',
                       '_u': u, '_base': v['precio'], '_ins': ins['id'], '_insn': desc})
        if disp:
            sub += u * l['cantidad']
            base_total += v['precio'] * l['cantidad']
            unidades += l['cantidad']
    out = {'lineas': lineas, 'subtotal': sub, 'descuento': base_total - sub, 'unidades': unidades}
    if modalidad:
        if modalidad == 'recojo':
            out['delivery'] = 0
        elif modalidad == 'delivery':
            z = zona_de(distrito)
            if not z:
                raise E(422, 'DISTRITO_SIN_COBERTURA', 'No tenemos delivery a ese distrito. Puedes recoger en tienda.', 'distrito')
            out['delivery'] = 0 if sub >= 25000 else z['costo']
        else:
            raise E(422, 'MODALIDAD_INVALIDA', 'Elige recojo en tienda o delivery.', 'modalidad')
    return out


def carrito_publico(cal):
    out = {'lineas': [{k: v for k, v in l.items() if not k.startswith('_')} for l in cal['lineas']],
           'subtotal': soles(cal['subtotal']), 'descuento': soles(cal['descuento']), 'unidades': cal['unidades']}
    if not cal['lineas']:
        out['mensaje'] = 'Tu carrito está vacío'
    if 'delivery' in cal:
        total = cal['subtotal'] + cal['delivery']
        n = 5 if cal['unidades'] >= 50 else 3
        out.update({'delivery': soles(cal['delivery']), 'total': soles(total),
                    'fecha_estimada': fmt_f(habiles(lima(ahora()).date(), n)),
                    'adelanto_permitido': cal['unidades'] >= 12, 'adelanto': soles(mitad(total))})
    return out


@app.get('/api/carrito')
def ver_carrito(request: Request, modalidad: str = None, distrito: str = None):
    with LOCK:
        u = sesion_de(request)
        return carrito_publico(calcular_carrito(u['id'], modalidad, distrito))


def archivo_diseno(u, aid):
    a = db().execute("select * from archivos where id=? and usuario_id=? and proposito='diseno'", (aid, u['id'])).fetchone()
    if not a:
        raise E(422, 'DISENO_REQUERIDO', 'Sube el archivo de tu diseño.', 'archivo_id')
    return a


@app.post('/api/carrito/lineas', status_code=201)
def agregar_linea(request: Request, body: dict = Body(default={})):
    with LOCK:
        u = sesion_de(request)
        b = cuerpo_json(body)
        c = db()
        v = variante_activa(b.get('variante_id'))
        q = leer_cantidad(b.get('cantidad'))
        archivo_diseno(u, b.get('archivo_id'))
        t = validar_texto(b.get('texto'))
        if c.execute('select count(*) from carrito where usuario_id=?', (u['id'],)).fetchone()[0] >= 10:
            raise E(422, 'CARRITO_LLENO', 'El carrito admite como máximo 10 líneas.')
        ins = c.execute('select * from insumos where id=?', (v['insumo_id'],)).fetchone()
        if ins['stock'] < q:
            raise E(409, 'STOCK_INSUFICIENTE', f'No hay stock suficiente de {nombre_variante(v["pn"], v["cat"], json.loads(v["atributos"]))}.',
                    linea=nombre_variante(v['pn'], v['cat'], json.loads(v['atributos'])), disponible=ins['stock'])
        c.execute('insert into carrito(usuario_id,variante_id,cantidad,archivo_id,texto,creado) values(?,?,?,?,?,?)',
                  (u['id'], v['id'], q, b['archivo_id'], t, iso(ahora())))
        return carrito_publico(calcular_carrito(u['id']))


@app.patch('/api/carrito/lineas/{lid}')
def editar_linea(request: Request, lid: int, body: dict = Body(default={})):
    with LOCK:
        u = sesion_de(request)
        b = cuerpo_json(body)
        c = db()
        l = c.execute('select * from carrito where id=? and usuario_id=?', (lid, u['id'])).fetchone()
        if not l:
            raise E(404, 'NO_ENCONTRADO', 'Línea no encontrada.')
        if 'cantidad' in b:
            q = leer_cantidad(b['cantidad'])
            v = c.execute('select * from variantes where id=?', (l['variante_id'],)).fetchone()
            if c.execute('select stock from insumos where id=?', (v['insumo_id'],)).fetchone()[0] < q:
                raise E(409, 'STOCK_INSUFICIENTE', 'No hay stock suficiente.')
            c.execute('update carrito set cantidad=? where id=?', (q, lid))
        if 'archivo_id' in b:
            archivo_diseno(u, b['archivo_id'])
            c.execute('update carrito set archivo_id=? where id=?', (b['archivo_id'], lid))
        if 'texto' in b:
            c.execute('update carrito set texto=? where id=?', (validar_texto(b['texto']), lid))
        return carrito_publico(calcular_carrito(u['id']))


@app.delete('/api/carrito/lineas/{lid}')
def quitar_linea(request: Request, lid: int):
    with LOCK:
        u = sesion_de(request)
        if not db().execute('delete from carrito where id=? and usuario_id=?', (lid, u['id'])).rowcount:
            raise E(404, 'NO_ENCONTRADO', 'Línea no encontrada.')
        return carrito_publico(calcular_carrito(u['id']))

# ---------------------------------------------------------------- pedidos

def evento(pid, usuario, desde, hacia, accion, comentario=None):
    db().execute('insert into eventos(pedido_id,fecha,usuario,desde,hacia,accion,comentario) values(?,?,?,?,?,?,?)',
                 (pid, iso(ahora()), usuario, desde, hacia, accion, comentario))


def devolver_stock(pid):
    c = db()
    for l in c.execute('select * from pedido_lineas where pedido_id=?', (pid,)).fetchall():
        c.execute('update insumos set stock=stock+? where id=?', (l['cantidad'], l['insumo_id']))
        ins = c.execute('select * from insumos where id=?', (l['insumo_id'],)).fetchone()
        if ins['stock'] >= ins['minimo']:
            c.execute('update insumos set alerta_activa=0 where id=?', (ins['id'],))


def revisar_alerta(iid):
    c = db()
    ins = c.execute('select * from insumos where id=?', (iid,)).fetchone()
    if ins['stock'] < ins['minimo'] and not ins['alerta_activa']:
        c.execute('update insumos set alerta_activa=1 where id=?', (iid,))
        texto = f'Stock bajo: {ins["nombre"]} tiene {ins["stock"]} unidades (mínimo {ins["minimo"]}).'
        c.execute('insert into alertas(tipo,texto,fecha) values(?,?,?)', ('stock', texto, iso(ahora())))
        enviar_correo(ADMIN_CORREO, f'Alerta de stock: {ins["nombre"]}', texto, f'stock:{iid}:{iso(ahora())}')
    elif ins['stock'] >= ins['minimo']:
        c.execute('update insumos set alerta_activa=0 where id=?', (iid,))


def nombre_usuario(u):
    return 'Administradora' if u['rol'] == 'administradora' else f'{u["nombres"]} {u["apellidos"]}'


def pedido_json(p, admin=False):
    c = db()
    pagos = c.execute('select * from pagos where pedido_id=? order by id', (p['id'],)).fetchall()
    adel = next((x for x in pagos if x['tipo'] == 'adelanto' and x['estado'] == 'VALIDADO'), None)
    saldo = p['total'] - adel['monto'] if adel and not p['saldo_pagado'] else 0
    out = {'codigo': p['codigo'], 'estado': EST[p['estado']], 'estado_codigo': p['estado'], 'version': p['version'],
           'fecha': fmt_fh(de_iso(p['creado'])), 'modalidad': p['modalidad'], 'distrito': p['distrito'],
           'direccion': p['direccion'], 'referencia': p['referencia'], 'receptor': p['receptor'], 'celular': p['celular'],
           'subtotal': soles(p['subtotal']), 'descuento': soles(p['descuento']), 'delivery': soles(p['delivery']),
           'total': soles(p['total']), 'unidades': p['unidades'], 'fecha_estimada': p['fecha_estimada'],
           'observaciones': p['observaciones'], 'reembolso': REEMB[p['reembolso']],
           'saldo_pendiente': soles(saldo), 'saldo_pagado': bool(p['saldo_pagado']),
           'entregado_en': fmt_fh(de_iso(p['entregado_en'])) if p['entregado_en'] else None,
           'lineas': [{'id': l['id'], 'descripcion': l['descripcion'], 'cantidad': l['cantidad'], 'precio_base': soles(l['unit_base']),
                       'descuento_pct': l['pct'], 'unitario': soles(l['unit_final']), 'total': soles(l['total']),
                       'archivo_id': l['archivo_id'], 'texto': l['texto'], 'version_diseno': l['version_diseno']}
                      for l in c.execute('select * from pedido_lineas where pedido_id=? order by id', (p['id'],))],
           'pagos': [{'id': x['id'], 'tipo': x['tipo'], 'medio': x['medio'], 'operacion': x['operacion'], 'monto': soles(x['monto']),
                      'estado': PAGO_EST[x['estado']], 'motivo_rechazo': x['motivo'], 'comprobante_id': x['comprobante_id'],
                      'fecha': fmt_fh(de_iso(x['creado']))} for x in pagos],
           'eventos': [{'id': e['id'], 'fecha': fmt_fh(de_iso(e['fecha'])), 'usuario': e['usuario'],
                        'desde': EST.get(e['desde']), 'hacia': EST.get(e['hacia']), 'accion': e['accion'], 'comentario': e['comentario']}
                       for e in c.execute('select * from eventos where pedido_id=? order by id', (p['id'],))]}
    if admin:
        cl = c.execute('select * from usuarios where id=?', (p['usuario_id'],)).fetchone()
        out['cliente'] = {'nombre': f'{cl["nombres"]} {cl["apellidos"]}', 'correo': cl['correo']}
    return out


def notificar_estado(pid, incluir_admin=False):
    c = db()
    p = c.execute('select * from pedidos where id=?', (pid,)).fetchone()
    e = c.execute('select id from eventos where pedido_id=? order by id desc limit 1', (pid,)).fetchone()
    u = c.execute('select * from usuarios where id=?', (p['usuario_id'],)).fetchone()
    extra = ''
    if p['estado'] == 'LISTO_ENTREGA':
        extra = ' Listo para recoger en tienda.' if p['modalidad'] == 'recojo' else ' Sale en reparto.'
    asunto = f'Tu pedido {p["codigo"]} ahora está: {EST[p["estado"]]}'
    cuerpo = (f'Pedido: {p["codigo"]}\nEstado: {EST[p["estado"]]}.{extra}\nFecha estimada de entrega: {p["fecha_estimada"]}\n'
              f'Ver pedido: /pedido.html?codigo={p["codigo"]}')
    destinos = [u['correo']] + ([ADMIN_CORREO] if incluir_admin else [])
    for d in destinos:
        if u['estado'] == 'ACTIVO' or d == ADMIN_CORREO:
            enviar_correo(d, asunto, cuerpo, f'evento:{e["id"]}')


def enviar_correo(para, asunto, cuerpo, clave):
    """Envío con 3 reintentos de espera creciente; nunca lanza error (D-30)."""
    c = db()
    if c.execute('select 1 from correos where clave=? and para=?', (clave, para)).fetchone():
        return
    bit, estado, intentos = [], 'FALLIDO', 0
    for i, espera in enumerate([0, 1, 2, 4]):
        intentos = i + 1
        if CORREO['fallos_pendientes'] > 0:
            CORREO['fallos_pendientes'] -= 1
            bit.append(f'intento {intentos}: proveedor no disponible' + (f'; siguiente reintento en {[1, 2, 4][i]} s' if i < 3 else ''))
            continue
        bit.append(f'intento {intentos}: enviado')
        estado = 'ENVIADO'
        break
    try:
        c.execute('insert into correos(para,asunto,cuerpo,clave,estado,intentos,bitacora,creado) values(?,?,?,?,?,?,?,?)',
                  (para, asunto, cuerpo, clave, estado, intentos, ' | '.join(bit), iso(ahora())))
    except sqlite3.IntegrityError:
        pass


def pedido_de(u, codigo, admin=False):
    p = db().execute('select * from pedidos where codigo=?', (codigo,)).fetchone()
    if not p or (not admin and p['usuario_id'] != u['id']):
        raise E(404, 'NO_ENCONTRADO', 'Pedido no encontrado.')
    return p


def verificar_version(p, b):
    if 'version' in b and b['version'] is not None and b['version'] != p['version']:
        raise E(409, 'ESTADO_CAMBIO', 'El pedido cambió. Recarga para ver su estado actual.',
                estado_actual=EST[p['estado']], version_actual=p['version'])


def siguiente_codigo():
    c = db()
    anio = lima(ahora()).year
    r = c.execute('select ultimo from secuencias where anio=?', (anio,)).fetchone()
    n = (r[0] if r else 0) + 1
    c.execute('insert or replace into secuencias values(?,?)', (anio, n))
    return f'BLZ-{anio}-{n:06d}'


@app.post('/api/pedidos', status_code=201)
def confirmar(request: Request, body: dict = Body(default={})):
    with LOCK:
        u = sesion_de(request)
        b = cuerpo_json(body)
        c = db()
        clave = request.headers.get('Idempotency-Key')
        huella = hsh(json.dumps(b, sort_keys=True, ensure_ascii=False))
        if clave:
            previo = c.execute('select * from pedidos where usuario_id=? and idem_key=?', (u['id'], clave)).fetchone()
            if previo:
                if previo['idem_hash'] != huella:
                    raise E(422, 'CLAVE_REUTILIZADA', 'La clave de idempotencia ya se usó con otros datos.')
                return JSONResponse(pedido_json(previo), status_code=201)
        receptor = str(b.get('receptor', '')).strip()
        if not RE_RECEPTOR.match(receptor):
            raise E(422, 'NOMBRE_INVALIDO', 'El nombre de quien recibe debe tener de 2 a 100 letras.', 'receptor')
        cel = str(b.get('celular', '')).strip()
        if not RE_CELULAR.match(cel):
            raise E(422, 'CELULAR_INVALIDO', 'El celular debe tener 9 dígitos y empezar con 9.', 'celular')
        modalidad = b.get('modalidad')
        distrito = direccion = referencia = None
        if modalidad == 'delivery':
            distrito = b.get('distrito')
            if distrito not in DISTRITOS_LIMA or not zona_de(distrito):
                raise E(422, 'DISTRITO_SIN_COBERTURA', 'No tenemos delivery a ese distrito. Puedes recoger en tienda.', 'distrito')
            direccion = str(b.get('direccion', '')).strip()
            if not (5 <= len(direccion) <= 200):
                raise E(422, 'DIRECCION_INVALIDA', 'La dirección debe tener de 5 a 200 caracteres.', 'direccion')
            referencia = str(b.get('referencia', '') or '').strip()
            if len(referencia) > 200:
                raise E(422, 'REFERENCIA_INVALIDA', 'La referencia admite hasta 200 caracteres.', 'referencia')
        elif modalidad != 'recojo':
            raise E(422, 'MODALIDAD_INVALIDA', 'Elige recojo en tienda o delivery.', 'modalidad')
        cal = calcular_carrito(u['id'], modalidad, distrito)
        if not cal['lineas']:
            raise E(422, 'CARRITO_VACIO', 'Tu carrito está vacío.')
        for l in cal['lineas']:
            if not l['disponible']:
                raise E(409, 'LINEA_NO_DISPONIBLE', f'{l["descripcion"]} ya no está disponible. Quítalo del carrito.', linea=l['descripcion'])
        necesidad = {}
        for l in cal['lineas']:
            necesidad[l['_ins']] = necesidad.get(l['_ins'], 0) + l['cantidad']
        c.execute('begin immediate')
        try:
            for iid, q in necesidad.items():
                if c.execute('select stock from insumos where id=?', (iid,)).fetchone()[0] < q:
                    nombre = next(l['descripcion'] for l in cal['lineas'] if l['_ins'] == iid)
                    raise E(409, 'STOCK_INSUFICIENTE', f'No hay stock suficiente de {nombre}.', linea=nombre)
            for iid, q in necesidad.items():
                c.execute('update insumos set stock=stock-? where id=? and stock>=?', (q, iid, q))
            total = cal['subtotal'] + cal['delivery']
            n = 5 if cal['unidades'] >= 50 else 3
            codigo = siguiente_codigo()
            pid = c.execute('''insert into pedidos(codigo,usuario_id,estado,version,modalidad,distrito,direccion,referencia,receptor,
                 celular,subtotal,descuento,delivery,total,unidades,fecha_estimada,creado,entro_pendiente,idem_key,idem_hash)
                 values(?,?,'PENDIENTE_PAGO',1,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)''',
                            (codigo, u['id'], modalidad, distrito, direccion, referencia, receptor, cel, cal['subtotal'],
                             cal['descuento'], cal['delivery'], total, cal['unidades'], fmt_f(habiles(lima(ahora()).date(), n)),
                             iso(ahora()), iso(ahora()), clave, huella)).lastrowid
            for l in cal['lineas']:
                lid = c.execute('''insert into pedido_lineas(pedido_id,variante_id,descripcion,insumo_id,cantidad,unit_base,unit_final,pct,total,
                       archivo_id,texto) values(?,?,?,?,?,?,?,?,?,?,?)''',
                                (pid, l['variante_id'], l['descripcion'], l['_ins'], l['cantidad'], l['_base'], l['_u'],
                                 l['descuento_pct'], l['_u'] * l['cantidad'], l['archivo_id'], l['texto'])).lastrowid
                c.execute('insert into disenos(linea_id,version,archivo_id,texto,fecha) values(?,1,?,?,?)', (lid, l['archivo_id'], l['texto'], iso(ahora())))
            c.execute('delete from carrito where usuario_id=?', (u['id'],))
            evento(pid, nombre_usuario(u), None, 'PENDIENTE_PAGO', 'Pedido confirmado')
            c.execute('commit')
        except Exception:
            c.execute('rollback')
            raise
        for iid in necesidad:
            revisar_alerta(iid)
        notificar_estado(pid)
        return JSONResponse(pedido_json(c.execute('select * from pedidos where id=?', (pid,)).fetchone()), status_code=201)


@app.get('/api/pedidos')
def mis_pedidos(request: Request, pagina: int = 1, codigo: str = None):
    with LOCK:
        u = sesion_de(request)
        q, args = 'select * from pedidos where usuario_id=?', [u['id']]
        if codigo:
            q += ' and codigo=?'
            args.append(codigo.strip().upper())
        filas = db().execute(q + ' order by creado desc, id desc', args).fetchall()
        ini = (max(pagina, 1) - 1) * 10
        lista = [{'codigo': p['codigo'], 'fecha': fmt_fh(de_iso(p['creado'])), 'total': soles(p['total']), 'estado': EST[p['estado']]}
                 for p in filas[ini:ini + 10]]
        out = {'pedidos': lista, 'pagina': pagina, 'total': len(filas)}
        if not filas:
            out['mensaje'] = 'Aún no tienes pedidos'
        return out


@app.get('/api/pedidos/{codigo}')
def ver_pedido(request: Request, codigo: str):
    with LOCK:
        u = sesion_de(request)
        return pedido_json(pedido_de(u, codigo))


def cancelar_pedido(p, quien, motivo):
    c = db()
    tiene_pago = c.execute("select 1 from pagos where pedido_id=? and estado in ('VALIDADO','POR_VALIDAR')", (p['id'],)).fetchone()
    devolver_stock(p['id'])
    c.execute('update pedidos set estado=?, version=version+1, reembolso=? where id=?',
              ('CANCELADO', 'PENDIENTE' if tiene_pago else 'NO_APLICA', p['id']))
    evento(p['id'], quien, p['estado'], 'CANCELADO', 'Pedido cancelado', motivo)


@app.post('/api/pedidos/{codigo}/cancelar')
def cancelar_cliente(request: Request, codigo: str, body: dict = Body(default={})):
    with LOCK:
        u = sesion_de(request)
        b = cuerpo_json(body)
        p = pedido_de(u, codigo)
        verificar_version(p, b)
        if p['estado'] not in CANCELABLES:
            raise E(409, 'ESTADO_NO_PERMITE_CANCELAR', 'Este pedido ya no se puede cancelar.', estado_actual=EST[p['estado']])
        motivo = b.get('motivo')
        if motivo not in MOTIVOS_CLIENTE:
            raise E(422, 'MOTIVO_INVALIDO', 'Elige un motivo de cancelación.', 'motivo')
        texto = motivo
        if motivo == 'Otro':
            texto = str(b.get('texto', '')).strip()
            if not (10 <= len(texto) <= 200):
                raise E(422, 'MOTIVO_INVALIDO', 'Cuéntanos el motivo en 10 a 200 caracteres.', 'texto')
        cancelar_pedido(p, nombre_usuario(u), texto)
        notificar_estado(p['id'], incluir_admin=True)
        return pedido_json(db().execute('select * from pedidos where id=?', (p['id'],)).fetchone())


@app.post('/api/pedidos/{codigo}/pagos', status_code=201)
def registrar_pago(request: Request, codigo: str, body: dict = Body(default={})):
    with LOCK:
        u = sesion_de(request)
        b = cuerpo_json(body)
        c = db()
        p = pedido_de(u, codigo)
        clave = request.headers.get('Idempotency-Key')
        huella = hsh(json.dumps(b, sort_keys=True))
        if clave:
            previo = c.execute('select * from pagos where pedido_id=? and idem_key=?', (p['id'], clave)).fetchone()
            if previo:
                if previo['idem_hash'] != huella:
                    raise E(422, 'CLAVE_REUTILIZADA', 'La clave de idempotencia ya se usó con otros datos.')
                return JSONResponse(pago_json(previo, p), status_code=201)
        tipo = b.get('tipo')
        if tipo not in ('total', 'adelanto', 'saldo'):
            raise E(422, 'TIPO_INVALIDO', 'Indica si pagas el total, el adelanto o el saldo.', 'tipo')
        pagos = c.execute('select * from pagos where pedido_id=?', (p['id'],)).fetchall()
        if tipo in ('total', 'adelanto'):
            if p['estado'] != 'PENDIENTE_PAGO':
                raise E(409, 'ESTADO_NO_PERMITE_PAGO', 'Este pedido no admite un pago en su estado actual.', estado_actual=EST[p['estado']])
            if tipo == 'adelanto' and p['unidades'] < 12:
                raise E(422, 'ADELANTO_NO_PERMITIDO', 'El adelanto solo aplica a pedidos de 12 unidades o más.', 'tipo')
            monto = p['total'] if tipo == 'total' else mitad(p['total'])
        else:
            if p['estado'] not in SALDO_ESTADOS:
                raise E(409, 'ESTADO_NO_PERMITE_PAGO', 'Este pedido no admite un pago en su estado actual.', estado_actual=EST[p['estado']])
            adel = next((x for x in pagos if x['tipo'] == 'adelanto' and x['estado'] == 'VALIDADO'), None)
            if not adel or p['saldo_pagado']:
                raise E(409, 'SIN_SALDO_PENDIENTE', 'Este pedido no tiene saldo pendiente.')
            if any(x['tipo'] == 'saldo' and x['estado'] == 'POR_VALIDAR' for x in pagos):
                raise E(409, 'PAGO_EN_REVISION', 'Ya registraste el saldo; está por validar.')
            monto = p['total'] - adel['monto']
        medio = b.get('medio')
        if medio not in ('Yape', 'Plin', 'Transferencia'):
            raise E(422, 'MEDIO_INVALIDO', 'Elige Yape, Plin o transferencia.', 'medio')
        op = str(b.get('operacion', '')).strip()
        if not RE_OPERACION.match(op):
            raise E(422, 'OPERACION_INVALIDA', 'El número de operación debe tener de 6 a 20 letras o números.', 'operacion')
        if c.execute("select 1 from pagos where medio=? and upper(operacion)=upper(?) and estado!='RECHAZADO'", (medio, op)).fetchone():
            raise E(409, 'OPERACION_DUPLICADA', 'Ese número de operación ya fue registrado.', 'operacion')
        comp = c.execute("select * from archivos where id=? and usuario_id=? and proposito='comprobante'", (b.get('comprobante_id'), u['id'])).fetchone()
        if not comp:
            raise E(422, 'COMPROBANTE_REQUERIDO', 'Sube la imagen o el PDF de tu comprobante.', 'comprobante_id')
        c.execute('begin')
        pgid = c.execute('insert into pagos(pedido_id,tipo,medio,operacion,comprobante_id,monto,estado,idem_key,idem_hash,creado) values(?,?,?,?,?,?,?,?,?,?)',
                         (p['id'], tipo, medio, op, comp['id'], monto, 'POR_VALIDAR', clave, huella, iso(ahora()))).lastrowid
        if tipo == 'saldo':
            c.execute('update pedidos set version=version+1 where id=?', (p['id'],))
            evento(p['id'], nombre_usuario(u), p['estado'], p['estado'], 'Saldo registrado', f'{medio} {soles(monto)}')
        else:
            c.execute("update pedidos set estado='PAGO_POR_VALIDAR', version=version+1 where id=?", (p['id'],))
            evento(p['id'], nombre_usuario(u), 'PENDIENTE_PAGO', 'PAGO_POR_VALIDAR', f'Pago registrado ({tipo})', f'{medio} {soles(monto)}')
        c.execute('commit')
        if tipo != 'saldo':
            notificar_estado(p['id'])
        enviar_correo(ADMIN_CORREO, f'Pago por validar: {p["codigo"]}', f'Pedido {p["codigo"]}: pago {tipo} de S/ {soles(monto)} por validar.',
                      f'pago:{pgid}')
        p2 = c.execute('select * from pedidos where id=?', (p['id'],)).fetchone()
        return JSONResponse(pago_json(c.execute('select * from pagos where id=?', (pgid,)).fetchone(), p2), status_code=201)


def pago_json(x, p):
    return {'id': x['id'], 'tipo': x['tipo'], 'medio': x['medio'], 'operacion': x['operacion'], 'monto': soles(x['monto']),
            'estado': PAGO_EST[x['estado']], 'pedido': {'codigo': p['codigo'], 'estado': EST[p['estado']], 'version': p['version']}}


@app.post('/api/pedidos/{codigo}/correccion')
def corregir(request: Request, codigo: str, body: dict = Body(default={})):
    with LOCK:
        u = sesion_de(request)
        b = cuerpo_json(body)
        c = db()
        p = pedido_de(u, codigo)
        verificar_version(p, b)
        if p['estado'] != 'DISENO_OBSERVADO':
            raise E(409, 'ESTADO_CAMBIO', 'El pedido ya no está observado. Recarga para ver su estado actual.', estado_actual=EST[p['estado']])
        for campo in ('cantidad', 'variante_id', 'precio'):
            if campo in b:
                raise E(422, 'CAMPO_NO_EDITABLE', 'Al corregir solo puedes cambiar el archivo y el texto.', campo)
        lineas = c.execute('select * from pedido_lineas where pedido_id=?', (p['id'],)).fetchall()
        lid = b.get('linea_id') or (lineas[0]['id'] if len(lineas) == 1 else None)
        l = next((x for x in lineas if x['id'] == lid), None)
        if not l:
            raise E(404, 'NO_ENCONTRADO', 'Línea no encontrada.')
        nuevo_arch = l['archivo_id']
        if b.get('archivo_id') is not None:
            nuevo_arch = archivo_diseno(u, b['archivo_id'])['id']
        nuevo_txt = validar_texto(b['texto']) if 'texto' in b else l['texto']
        if nuevo_arch == l['archivo_id'] and nuevo_txt == l['texto']:
            raise E(422, 'SIN_CAMBIOS', 'Cambia el archivo o el texto antes de reenviar.')
        c.execute('begin')
        ver = l['version_diseno'] + 1
        c.execute('insert into disenos(linea_id,version,archivo_id,texto,fecha) values(?,?,?,?,?)', (l['id'], ver, nuevo_arch, nuevo_txt, iso(ahora())))
        c.execute('update pedido_lineas set archivo_id=?, texto=?, version_diseno=? where id=?', (nuevo_arch, nuevo_txt, ver, l['id']))
        c.execute("update pedidos set estado='DISENO_EN_REVISION', version=version+1 where id=?", (p['id'],))
        evento(p['id'], nombre_usuario(u), 'DISENO_OBSERVADO', 'DISENO_EN_REVISION', f'Diseño corregido (versión {ver})')
        c.execute('commit')
        notificar_estado(p['id'])
        enviar_correo(ADMIN_CORREO, f'Diseño por revisar: {p["codigo"]}', f'El cliente corrigió el diseño del pedido {p["codigo"]}.',
                      f'correccion:{p["id"]}:{ver}')
        return pedido_json(c.execute('select * from pedidos where id=?', (p['id'],)).fetchone())

# ---------------------------------------------------------------- administración

@app.get('/api/admin/resumen')
def resumen(request: Request):
    with LOCK:
        sesion_de(request, rol='administradora')
        c = db()
        por = {v: 0 for v in EST.values()}
        for r in c.execute('select estado, count(*) n from pedidos group by estado'):
            por[EST[r['estado']]] = r['n']
        return {'total': sum(por.values()), 'por_estado': por,
                'pagos_por_validar': c.execute("select count(*) from pagos where estado='POR_VALIDAR'").fetchone()[0],
                'disenos_por_revisar': por['Diseño en revisión'],
                'alertas_stock': c.execute('select count(*) from insumos where alerta_activa=1').fetchone()[0]}


def leer_fecha(s, campo):
    for f in ('%d/%m/%Y', '%Y-%m-%d'):
        try:
            return dt.datetime.strptime(s, f).date()
        except (ValueError, TypeError):
            pass
    raise E(422, 'FECHA_INVALIDA', 'Usa el formato dd/mm/aaaa.', campo)


@app.get('/api/admin/pedidos')
def admin_pedidos(request: Request, estado: str = None, desde: str = None, hasta: str = None, cliente: str = None, pagina: int = 1):
    with LOCK:
        sesion_de(request, rol='administradora')
        q = 'select p.* from pedidos p join usuarios u on u.id=p.usuario_id where 1=1'
        args = []
        if estado:
            cod = EST_INV.get(estado.lower(), estado.upper())
            q += ' and p.estado=?'
            args.append(cod)
        d1 = leer_fecha(desde, 'desde') if desde else None
        d2 = leer_fecha(hasta, 'hasta') if hasta else None
        if d1 and d2 and d1 > d2:
            raise E(422, 'RANGO_INVALIDO', 'La fecha de inicio no puede ser posterior a la de fin.', 'desde')
        if d1:
            q += ' and p.creado >= ?'
            args.append(iso(dt.datetime.combine(d1, dt.time(0, 0), LIMA)))
        if d2:
            q += ' and p.creado < ?'
            args.append(iso(dt.datetime.combine(d2 + dt.timedelta(days=1), dt.time(0, 0), LIMA)))
        if cliente:
            q += " and (lower(u.nombres || ' ' || u.apellidos) like ? or lower(u.correo) like ?)"
            patron = '%' + cliente.strip().lower() + '%'
            args += [patron, patron]
        filas = db().execute(q + ' order by p.creado desc, p.id desc', args).fetchall()
        ini = (max(pagina, 1) - 1) * 20
        lista = []
        for p in filas[ini:ini + 20]:
            cl = db().execute('select nombres, apellidos from usuarios where id=?', (p['usuario_id'],)).fetchone()
            lista.append({'codigo': p['codigo'], 'fecha': fmt_fh(de_iso(p['creado'])), 'cliente': f'{cl[0]} {cl[1]}',
                          'total': soles(p['total']), 'estado': EST[p['estado']]})
        out = {'pedidos': lista, 'pagina': pagina, 'total': len(filas)}
        if not filas:
            out['mensaje'] = 'No hay pedidos con estos filtros'
        return out


@app.get('/api/admin/pedidos/{codigo}')
def admin_ver(request: Request, codigo: str):
    with LOCK:
        u = sesion_de(request, rol='administradora')
        return pedido_json(pedido_de(u, codigo, admin=True), admin=True)


def pago_admin(pgid):
    x = db().execute('select * from pagos where id=?', (pgid,)).fetchone()
    if not x:
        raise E(404, 'NO_ENCONTRADO', 'Pago no encontrado.')
    return x, db().execute('select * from pedidos where id=?', (x['pedido_id'],)).fetchone()


@app.post('/api/admin/pagos/{pgid}/validar')
def validar_pago(request: Request, pgid: int, body: dict = Body(default={})):
    with LOCK:
        u = sesion_de(request, rol='administradora')
        b = cuerpo_json(body)
        c = db()
        x, p = pago_admin(pgid)
        verificar_version(p, b)
        if x['estado'] != 'POR_VALIDAR' or p['estado'] == 'CANCELADO':
            raise E(409, 'ESTADO_CAMBIO', 'Este pago ya fue revisado.', estado_actual=EST[p['estado']])
        c.execute('begin')
        c.execute("update pagos set estado='VALIDADO', revisado=? where id=?", (iso(ahora()), pgid))
        if x['tipo'] == 'saldo':
            c.execute('update pedidos set saldo_pagado=1, version=version+1 where id=?', (p['id'],))
            evento(p['id'], 'Administradora', p['estado'], p['estado'], 'Saldo validado', f'S/ {soles(x["monto"])}')
            c.execute('commit')
            enviar_correo(c.execute('select correo from usuarios where id=?', (p['usuario_id'],)).fetchone()[0],
                          f'Tu pedido {p["codigo"]}: saldo validado', f'Recibimos el saldo de tu pedido {p["codigo"]}.', f'saldo:{pgid}')
        else:
            c.execute("update pedidos set estado='DISENO_EN_REVISION', version=version+1 where id=?", (p['id'],))
            evento(p['id'], 'Administradora', 'PAGO_POR_VALIDAR', 'DISENO_EN_REVISION', f'Pago validado ({x["tipo"]})', f'S/ {soles(x["monto"])}')
            c.execute('commit')
            notificar_estado(p['id'])
        return pedido_json(c.execute('select * from pedidos where id=?', (p['id'],)).fetchone(), admin=True)


@app.post('/api/admin/pagos/{pgid}/rechazar')
def rechazar_pago(request: Request, pgid: int, body: dict = Body(default={})):
    with LOCK:
        sesion_de(request, rol='administradora')
        b = cuerpo_json(body)
        c = db()
        x, p = pago_admin(pgid)
        verificar_version(p, b)
        if x['estado'] != 'POR_VALIDAR' or p['estado'] == 'CANCELADO':
            raise E(409, 'ESTADO_CAMBIO', 'Este pago ya fue revisado.', estado_actual=EST[p['estado']])
        motivo = str(b.get('motivo', '')).strip()
        if not (10 <= len(motivo) <= 300):
            raise E(422, 'MOTIVO_INVALIDO', 'El motivo debe tener de 10 a 300 caracteres.', 'motivo')
        c.execute('begin')
        c.execute("update pagos set estado='RECHAZADO', motivo=?, revisado=? where id=?", (motivo, iso(ahora()), pgid))
        if x['tipo'] == 'saldo':
            c.execute('update pedidos set version=version+1 where id=?', (p['id'],))
            evento(p['id'], 'Administradora', p['estado'], p['estado'], 'Saldo rechazado', motivo)
            c.execute('commit')
        else:
            c.execute("update pedidos set estado='PENDIENTE_PAGO', version=version+1, entro_pendiente=? where id=?", (iso(ahora()), p['id']))
            evento(p['id'], 'Administradora', 'PAGO_POR_VALIDAR', 'PENDIENTE_PAGO', 'Pago rechazado', motivo)
            c.execute('commit')
            notificar_estado(p['id'])
        return pedido_json(c.execute('select * from pedidos where id=?', (p['id'],)).fetchone(), admin=True)


def revision_previa(request, codigo, b):
    sesion_de(request, rol='administradora')
    p = pedido_de(None, codigo, admin=True)
    verificar_version(p, b)
    if p['estado'] != 'DISENO_EN_REVISION':
        raise E(409, 'ESTADO_NO_PERMITE_REVISION', 'El diseño solo se revisa en el estado Diseño en revisión.', estado_actual=EST[p['estado']])
    return p


def leer_comentario(b):
    t = str(b.get('comentario', '')).strip()
    if not (10 <= len(t) <= 500):
        raise E(422, 'COMENTARIO_INVALIDO', 'El comentario debe tener de 10 a 500 caracteres.', 'comentario')
    return t


@app.post('/api/admin/pedidos/{codigo}/aprobar')
def aprobar(request: Request, codigo: str, body: dict = Body(default={})):
    with LOCK:
        b = cuerpo_json(body)
        p = revision_previa(request, codigo, b)
        c = db()
        n = 5 if p['unidades'] >= 50 else 3
        c.execute('begin')
        c.execute("update pedidos set estado='EN_PRODUCCION', version=version+1, fecha_estimada=? where id=?",
                  (fmt_f(habiles(lima(ahora()).date(), n)), p['id']))
        evento(p['id'], 'Administradora', 'DISENO_EN_REVISION', 'EN_PRODUCCION', 'Diseño aprobado', b.get('comentario'))
        c.execute('commit')
        notificar_estado(p['id'])
        return pedido_json(c.execute('select * from pedidos where id=?', (p['id'],)).fetchone(), admin=True)


@app.post('/api/admin/pedidos/{codigo}/observar')
def observar(request: Request, codigo: str, body: dict = Body(default={})):
    with LOCK:
        b = cuerpo_json(body)
        p = revision_previa(request, codigo, b)
        t = leer_comentario(b)
        if p['observaciones'] >= 3:
            raise E(409, 'LIMITE_OBSERVACIONES', 'Ya se observó 3 veces; ahora solo puedes aprobar o rechazar.')
        c = db()
        c.execute('begin')
        c.execute("update pedidos set estado='DISENO_OBSERVADO', version=version+1, observaciones=observaciones+1 where id=?", (p['id'],))
        linea = b.get('linea_id')
        evento(p['id'], 'Administradora', 'DISENO_EN_REVISION', 'DISENO_OBSERVADO', 'Diseño observado' + (f' (línea {linea})' if linea else ''), t)
        c.execute('commit')
        notificar_estado(p['id'])
        return pedido_json(c.execute('select * from pedidos where id=?', (p['id'],)).fetchone(), admin=True)


@app.post('/api/admin/pedidos/{codigo}/rechazar')
def rechazar_diseno(request: Request, codigo: str, body: dict = Body(default={})):
    with LOCK:
        b = cuerpo_json(body)
        p = revision_previa(request, codigo, b)
        t = leer_comentario(b)
        c = db()
        c.execute('begin')
        cancelar_pedido(p, 'Administradora', 'Diseño rechazado: ' + t)
        c.execute('commit')
        notificar_estado(p['id'], incluir_admin=True)
        return pedido_json(c.execute('select * from pedidos where id=?', (p['id'],)).fetchone(), admin=True)


@app.post('/api/admin/pedidos/{codigo}/avanzar')
def avanzar(request: Request, codigo: str, body: dict = Body(default={})):
    with LOCK:
        sesion_de(request, rol='administradora')
        b = cuerpo_json(body)
        c = db()
        p = pedido_de(None, codigo, admin=True)
        verificar_version(p, b)
        hacia = str(b.get('hacia', '')).strip()
        hacia = EST_INV.get(hacia.lower(), hacia.upper())
        if (p['estado'], hacia) not in (('EN_PRODUCCION', 'LISTO_ENTREGA'), ('LISTO_ENTREGA', 'ENTREGADO')):
            raise E(409, 'ESTADO_NO_PERMITE_AVANCE', 'Ese cambio de estado no está permitido.', estado_actual=EST[p['estado']])
        if hacia == 'ENTREGADO':
            adel = c.execute("select 1 from pagos where pedido_id=? and tipo='adelanto' and estado='VALIDADO'", (p['id'],)).fetchone()
            if adel and not p['saldo_pagado']:
                raise E(409, 'SALDO_PENDIENTE', 'No se puede entregar: falta validar el saldo.')
        c.execute('begin')
        c.execute('update pedidos set estado=?, version=version+1, entregado_en=? where id=?',
                  (hacia, iso(ahora()) if hacia == 'ENTREGADO' else None, p['id']))
        evento(p['id'], 'Administradora', p['estado'], hacia, 'Estado avanzado')
        c.execute('commit')
        notificar_estado(p['id'])
        return pedido_json(c.execute('select * from pedidos where id=?', (p['id'],)).fetchone(), admin=True)


@app.post('/api/admin/pedidos/{codigo}/cancelar')
def cancelar_admin(request: Request, codigo: str, body: dict = Body(default={})):
    with LOCK:
        sesion_de(request, rol='administradora')
        b = cuerpo_json(body)
        p = pedido_de(None, codigo, admin=True)
        verificar_version(p, b)
        if p['estado'] not in CANCELABLES:
            raise E(409, 'ESTADO_NO_PERMITE_CANCELAR', 'Este pedido ya no se puede cancelar.', estado_actual=EST[p['estado']])
        motivo = str(b.get('motivo', '')).strip()
        if not (10 <= len(motivo) <= 300):
            raise E(422, 'MOTIVO_INVALIDO', 'El motivo debe tener de 10 a 300 caracteres.', 'motivo')
        c = db()
        c.execute('begin')
        cancelar_pedido(p, 'Administradora', motivo)
        c.execute('commit')
        notificar_estado(p['id'], incluir_admin=True)
        return pedido_json(c.execute('select * from pedidos where id=?', (p['id'],)).fetchone(), admin=True)


@app.post('/api/admin/pedidos/{codigo}/reembolso')
def reembolso(request: Request, codigo: str, body: dict = Body(default={})):
    with LOCK:
        sesion_de(request, rol='administradora')
        b = cuerpo_json(body)
        p = pedido_de(None, codigo, admin=True)
        if p['reembolso'] != 'PENDIENTE':
            raise E(409, 'SIN_REEMBOLSO_PENDIENTE', 'Este pedido no tiene un reembolso pendiente.')
        res = {'Realizado': 'REALIZADO', 'No corresponde': 'NO_CORRESPONDE'}.get(b.get('resultado'))
        com = str(b.get('comentario', '')).strip()
        if not res or not (10 <= len(com) <= 300):
            raise E(422, 'DATOS_INVALIDOS', 'Indica el resultado y un comentario de 10 a 300 caracteres.')
        db().execute('update pedidos set reembolso=?, version=version+1 where id=?', (res, p['id']))
        evento(p['id'], 'Administradora', p['estado'], p['estado'], f'Reembolso: {b.get("resultado")}', com)
        return pedido_json(db().execute('select * from pedidos where id=?', (p['id'],)).fetchone(), admin=True)


@app.get('/api/admin/eventos/{eid}')
def ver_evento(request: Request, eid: int):
    with LOCK:
        sesion_de(request, rol='administradora')
        e = db().execute('select * from eventos where id=?', (eid,)).fetchone()
        if not e:
            raise E(404, 'NO_ENCONTRADO', 'Evento no encontrado.')
        return dict(e)

# ---------------------------------------------------------------- catálogo, insumos y zonas (administradora)

def leer_monto(valor, minimo, maximo, codigo, campo):
    s = str(valor).strip() if valor is not None else ''
    if not re.match(r'^\d+(\.\d{1,2})?$', s):
        raise E(422, codigo, f'Ingresa un monto de {soles(minimo)} a {soles(maximo)} con hasta 2 decimales.', campo)
    try:
        cent = int((Decimal(s) * 100).to_integral_value())
    except InvalidOperation:
        raise E(422, codigo, 'Monto inválido.', campo)
    if not (minimo <= cent <= maximo):
        raise E(422, codigo, f'Ingresa un monto de {soles(minimo)} a {soles(maximo)}.', campo)
    return cent


@app.get('/api/admin/productos')
def admin_productos(request: Request):
    with LOCK:
        sesion_de(request, rol='administradora')
        c = db()
        out = []
        for p in c.execute('select * from productos order by id'):
            vs = [{'id': v['id'], 'atributos': json.loads(v['atributos']), 'precio': soles(v['precio']), 'activo': bool(v['activo']),
                   'insumo_id': v['insumo_id']} for v in c.execute('select * from variantes where producto_id=?', (p['id'],))]
            out.append({'id': p['id'], 'nombre': p['nombre'], 'categoria': p['categoria'], 'activo': bool(p['activo']), 'variantes': vs})
        return {'productos': out}


@app.post('/api/admin/productos', status_code=201)
def crear_producto(request: Request, body: dict = Body(default={})):
    with LOCK:
        sesion_de(request, rol='administradora')
        b = cuerpo_json(body)
        nombre = str(b.get('nombre', '')).strip()
        if not (3 <= len(nombre) <= 80):
            raise E(422, 'NOMBRE_INVALIDO', 'El nombre debe tener de 3 a 80 caracteres.', 'nombre')
        cat = b.get('categoria')
        if cat not in CATEGORIAS:
            raise E(422, 'CATEGORIA_INVALIDA', 'Categoría no válida.', 'categoria')
        desc = str(b.get('descripcion', '')).strip()
        if len(desc) > 1000 or '<' in desc or '>' in desc:
            raise E(422, 'DESCRIPCION_INVALIDA', 'La descripción admite hasta 1000 caracteres, sin HTML.', 'descripcion')
        pid = db().execute('insert into productos(nombre,categoria,descripcion,area_w,area_h) values(?,?,?,?,?)',
                           (nombre, cat, desc, int(b.get('area_w', 500)), int(b.get('area_h', 400)))).lastrowid
        return {'id': pid, 'nombre': nombre, 'categoria': cat}


@app.patch('/api/admin/productos/{pid}')
def editar_producto(request: Request, pid: int, body: dict = Body(default={})):
    with LOCK:
        sesion_de(request, rol='administradora')
        b = cuerpo_json(body)
        if not db().execute('select 1 from productos where id=?', (pid,)).fetchone():
            raise E(404, 'NO_ENCONTRADO', 'Producto no encontrado.')
        if 'activo' in b:
            db().execute('update productos set activo=? where id=?', (1 if b['activo'] else 0, pid))
        return {'id': pid, 'activo': bool(db().execute('select activo from productos where id=?', (pid,)).fetchone()[0])}


@app.post('/api/admin/variantes', status_code=201)
def crear_variante(request: Request, body: dict = Body(default={})):
    with LOCK:
        sesion_de(request, rol='administradora')
        b = cuerpo_json(body)
        c = db()
        p = c.execute('select * from productos where id=?', (b.get('producto_id'),)).fetchone()
        if not p:
            raise E(404, 'NO_ENCONTRADO', 'Producto no encontrado.')
        attrs = b.get('atributos') or {}
        perm = CATEGORIAS[p['categoria']]['permitidos']
        if perm is not None:
            if set(attrs) != set(perm) or any(attrs[k] not in perm[k] for k in perm):
                raise E(422, 'VARIANTE_NO_SUBLIMABLE', 'Esa combinación no es apta para sublimación.', 'atributos', permitidos=perm)
        elif not str(attrs.get('modelo', '')).strip():
            raise E(422, 'VARIANTE_NO_SUBLIMABLE', 'Indica el modelo.', 'atributos')
        precio = leer_monto(b.get('precio'), 1, 999_999, 'PRECIO_INVALIDO', 'precio')
        if not c.execute('select 1 from insumos where id=?', (b.get('insumo_id'),)).fetchone():
            raise E(422, 'INSUMO_INVALIDO', 'Elige el insumo asociado.', 'insumo_id')
        try:
            vid = c.execute('insert into variantes(producto_id,atributos,clave,precio,insumo_id) values(?,?,?,?,?)',
                            (p['id'], json.dumps(attrs, ensure_ascii=False), clave_attr(p['categoria'], attrs), precio, b['insumo_id'])).lastrowid
        except sqlite3.IntegrityError:
            raise E(409, 'VARIANTE_DUPLICADA', 'Esa variante ya existe en el producto.', 'atributos')
        return {'id': vid, 'atributos': attrs, 'precio': soles(precio)}


@app.patch('/api/admin/variantes/{vid}')
def editar_variante(request: Request, vid: int, body: dict = Body(default={})):
    with LOCK:
        sesion_de(request, rol='administradora')
        b = cuerpo_json(body)
        c = db()
        if not c.execute('select 1 from variantes where id=?', (vid,)).fetchone():
            raise E(404, 'NO_ENCONTRADO', 'Variante no encontrada.')
        if 'precio' in b:
            c.execute('update variantes set precio=? where id=?', (leer_monto(b['precio'], 1, 999_999, 'PRECIO_INVALIDO', 'precio'), vid))
        if 'activo' in b:
            c.execute('update variantes set activo=? where id=?', (1 if b['activo'] else 0, vid))
        v = c.execute('select * from variantes where id=?', (vid,)).fetchone()
        return {'id': vid, 'precio': soles(v['precio']), 'activo': bool(v['activo'])}


@app.get('/api/admin/insumos')
def insumos(request: Request):
    with LOCK:
        sesion_de(request, rol='administradora')
        return {'insumos': [dict(r) for r in db().execute('select * from insumos order by nombre')]}


@app.patch('/api/admin/insumos/{iid}')
def ajustar_insumo(request: Request, iid: int, body: dict = Body(default={})):
    with LOCK:
        sesion_de(request, rol='administradora')
        b = cuerpo_json(body)
        c = db()
        ins = c.execute('select * from insumos where id=?', (iid,)).fetchone()
        if not ins:
            raise E(404, 'NO_ENCONTRADO', 'Insumo no encontrado.')
        motivo = str(b.get('motivo', '')).strip()
        if not (5 <= len(motivo) <= 200):
            raise E(422, 'MOTIVO_INVALIDO', 'Indica el motivo del ajuste (5 a 200 caracteres).', 'motivo')
        for campo in ('stock', 'minimo'):
            if campo in b and (isinstance(b[campo], bool) or not isinstance(b[campo], int) or not (0 <= b[campo] <= 99_999)):
                raise E(422, 'STOCK_INVALIDO', 'Usa un número entero de 0 a 99 999.', campo)
        nuevo = b.get('stock', ins['stock'])
        c.execute('update insumos set stock=?, minimo=? where id=?', (nuevo, b.get('minimo', ins['minimo']), iid))
        c.execute('insert into ajustes_stock(insumo_id,antes,despues,motivo,fecha) values(?,?,?,?,?)', (iid, ins['stock'], nuevo, motivo, iso(ahora())))
        revisar_alerta(iid)
        return dict(c.execute('select * from insumos where id=?', (iid,)).fetchone())


@app.get('/api/admin/alertas')
def alertas(request: Request):
    with LOCK:
        sesion_de(request, rol='administradora')
        return {'alertas': [dict(r) for r in db().execute('select * from alertas order by id')]}


def zona_json(z):
    ds = [r[0] for r in db().execute('select distrito from zona_distritos where zona_id=? order by distrito', (z['id'],))]
    return {'id': z['id'], 'nombre': z['nombre'], 'costo': soles(z['costo']), 'activo': bool(z['activo']), 'distritos': ds}


def agregar_distritos(zid, ds):
    c = db()
    for d in ds or []:
        if d not in DISTRITOS_LIMA:
            raise E(422, 'DISTRITO_INVALIDO', f'"{d}" no es un distrito de Lima Metropolitana.', 'distritos')
        otra = c.execute('select z.nombre from zona_distritos d join zonas z on z.id=d.zona_id where d.distrito=?', (d,)).fetchone()
        if otra:
            raise E(409, 'DISTRITO_EN_OTRA_ZONA', f'{d} ya pertenece a {otra[0]}.', 'distritos', zona=otra[0])
    for d in ds or []:
        c.execute('insert into zona_distritos values(?,?)', (d, zid))


@app.get('/api/admin/zonas')
def zonas(request: Request):
    with LOCK:
        sesion_de(request, rol='administradora')
        return {'zonas': [zona_json(z) for z in db().execute('select * from zonas order by id')]}


@app.get('/api/zonas')
def zonas_publicas():
    with LOCK:
        return {'zonas': [zona_json(z) for z in db().execute('select * from zonas where activo=1 order by id')],
                'distritos_lima': DISTRITOS_LIMA}


@app.post('/api/admin/zonas', status_code=201)
def crear_zona(request: Request, body: dict = Body(default={})):
    with LOCK:
        sesion_de(request, rol='administradora')
        b = cuerpo_json(body)
        c = db()
        nombre = str(b.get('nombre', '')).strip()
        if not (3 <= len(nombre) <= 40):
            raise E(422, 'NOMBRE_INVALIDO', 'El nombre de la zona debe tener de 3 a 40 caracteres.', 'nombre')
        costo = leer_monto(b.get('costo'), 0, 10_000, 'COSTO_INVALIDO', 'costo')
        c.execute('begin')
        try:
            zid = c.execute('insert into zonas(nombre,costo) values(?,?)', (nombre, costo)).lastrowid
        except sqlite3.IntegrityError:
            c.execute('rollback')
            raise E(409, 'ZONA_DUPLICADA', 'Ya existe una zona con ese nombre.', 'nombre')
        try:
            agregar_distritos(zid, b.get('distritos'))
        except E:
            c.execute('rollback')
            raise
        c.execute('commit')
        return zona_json(c.execute('select * from zonas where id=?', (zid,)).fetchone())


@app.patch('/api/admin/zonas/{zid}')
def editar_zona(request: Request, zid: int, body: dict = Body(default={})):
    with LOCK:
        sesion_de(request, rol='administradora')
        b = cuerpo_json(body)
        c = db()
        z = c.execute('select * from zonas where id=?', (zid,)).fetchone()
        if not z:
            raise E(404, 'NO_ENCONTRADO', 'Zona no encontrada.')
        if 'costo' in b:
            c.execute('update zonas set costo=? where id=?', (leer_monto(b['costo'], 0, 10_000, 'COSTO_INVALIDO', 'costo'), zid))
        if 'activo' in b:
            c.execute('update zonas set activo=? where id=?', (1 if b['activo'] else 0, zid))
        if b.get('agregar_distritos'):
            agregar_distritos(zid, b['agregar_distritos'])
        return zona_json(c.execute('select * from zonas where id=?', (zid,)).fetchone())


@app.get('/api/salud')
def salud():
    return {'estado': 'ok', 'modo_prueba': MODO_PRUEBA}

# ---------------------------------------------------------------- rutas de prueba (solo BLZ_MODO_PRUEBA=1)

def solo_prueba():
    if not MODO_PRUEBA:
        raise E(404, 'NO_ENCONTRADO', 'No encontrado.')


@app.post('/__test__/reset')
def t_reset(body: dict = Body(default={})):
    solo_prueba()
    with LOCK:
        RELOJ['fijo'] = dt.datetime(2026, 12, 19, 9, 0, tzinfo=LIMA).astimezone(UTC)
        CORREO['fallos_pendientes'] = 0
        inicializar(bool(body.get('solo_admin')))
        return {'ok': True, 'reloj': fmt_fh(ahora())}


@app.post('/__test__/reloj')
def t_reloj(body: dict = Body(default={})):
    solo_prueba()
    with LOCK:
        if 'lima' in body:
            RELOJ['fijo'] = dt.datetime.fromisoformat(body['lima']).replace(tzinfo=LIMA).astimezone(UTC)
        if 'avanzar' in body:
            RELOJ['fijo'] = ahora() + dt.timedelta(seconds=body['avanzar'])
        return {'reloj_lima': lima(ahora()).strftime('%d/%m/%Y %H:%M:%S')}


@app.get('/__test__/correos')
def t_correos(para: str = None):
    solo_prueba()
    with LOCK:
        q, a = 'select * from correos', []
        if para:
            q += ' where para=?'
            a.append(para.lower())
        return {'correos': [dict(r) for r in db().execute(q + ' order by id', a)]}


@app.post('/__test__/correo/fallar')
def t_fallar(body: dict = Body(default={})):
    solo_prueba()
    CORREO['fallos_pendientes'] = int(body.get('veces', 0))
    return {'fallos_pendientes': CORREO['fallos_pendientes']}


@app.post('/__test__/secuencia')
def t_secuencia(body: dict = Body(default={})):
    solo_prueba()
    with LOCK:
        db().execute('insert or replace into secuencias values(?,?)', (body['anio'], body['ultimo']))
        return {'ok': True}


@app.post('/__test__/reprocesar-evento')
def t_reprocesar(body: dict = Body(default={})):
    solo_prueba()
    with LOCK:
        e = db().execute('select * from eventos where id=?', (body['evento_id'],)).fetchone()
        notificar_estado(e['pedido_id'])
        return {'ok': True}


@app.get('/__test__/usuario')
def t_usuario(correo: str):
    solo_prueba()
    with LOCK:
        r = db().execute('select id, correo, clave from usuarios where correo=?', (correo.lower(),)).fetchone()
        return dict(r) if r else {}


@app.post('/__test__/sembrar-pedidos')
def t_sembrar(body: dict = Body(default={})):
    """Crea pedidos directamente en la base (solo para preparar datos de listados, filtros y carga)."""
    solo_prueba()
    with LOCK:
        c = db()
        u = c.execute('select * from usuarios where correo=?', (body['correo'],)).fetchone()
        v = c.execute("select v.* from variantes v join productos p on p.id=v.producto_id where p.nombre='Taza blanca'").fetchone()
        codigos = []
        fechas = body.get('fechas_lima') or [body.get('fecha_lima')] * int(body.get('n', 1))
        for f in fechas:
            t = dt.datetime.fromisoformat(f).replace(tzinfo=LIMA).astimezone(UTC) if f else ahora()
            anio = lima(t).year
            r = c.execute('select ultimo from secuencias where anio=?', (anio,)).fetchone()
            n = (r[0] if r else 0) + 1
            c.execute('insert or replace into secuencias values(?,?)', (anio, n))
            codigo = f'BLZ-{anio}-{n:06d}'
            pid = c.execute('''insert into pedidos(codigo,usuario_id,estado,version,modalidad,subtotal,descuento,delivery,total,unidades,
                 fecha_estimada,creado,entro_pendiente,receptor,celular) values(?,?,?,1,'recojo',2200,0,0,2200,1,?,?,?,?,?)''',
                            (codigo, u['id'], body.get('estado', 'EN_PRODUCCION'), fmt_f(habiles(lima(t).date(), 3)), iso(t), iso(t),
                             u['nombres'], u['celular'])).lastrowid
            c.execute('''insert into pedido_lineas(pedido_id,variante_id,descripcion,insumo_id,cantidad,unit_base,unit_final,pct,total)
                 values(?,?,'Taza blanca 11 oz',?,1,2200,2200,0,2200)''', (pid, v['id'], v['insumo_id']))
            c.execute('insert into eventos(pedido_id,fecha,usuario,desde,hacia,accion) values(?,?,?,?,?,?)',
                      (pid, iso(t), 'Sistema', None, body.get('estado', 'EN_PRODUCCION'), 'Pedido sembrado para pruebas'))
            codigos.append(codigo)
        return {'codigos': codigos}

# ---------------------------------------------------------------- interfaz web
app.mount('/', StaticFiles(directory=os.path.join(BASE, 'static'), html=True), name='static')

inicializar()
if MODO_PRUEBA:
    RELOJ['fijo'] = dt.datetime(2026, 12, 19, 9, 0, tzinfo=LIMA).astimezone(UTC)
