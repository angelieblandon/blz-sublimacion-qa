"""Marco de ejecución de los casos de prueba de BLZ Sublimación.

Cada caso se registra con su ID (TC-XXX) y recibe un contexto con clientes HTTP por actor,
ayudas para preparar datos y un registro de evidencia (peticiones, respuestas, verificaciones y capturas).
"""
import io, json, os, re, time, threading, random, string, zlib, struct
import datetime as dt
import requests

BASE = os.environ.get('BLZ_URL', 'http://localhost:8765')
CASOS = {}


def caso(*ids, **por_id):
    """Registra una función de prueba para uno o más IDs. por_id: parámetros por ID (fila de Examples)."""
    def deco(f):
        for i in ids:
            CASOS[i] = (f, {})
        for i, params in por_id.items():
            CASOS[i.replace('_', '-')] = (f, params)
        return f
    return deco


def ejemplos(tabla):
    """tabla: dict {'TC-002': {...}, ...} → registra la misma función con distintos parámetros."""
    def deco(f):
        for i, params in tabla.items():
            CASOS[i] = (f, params)
        return f
    return deco

# ---------------------------------------------------------------- evidencia

SENSIBLES = ('contrasena', 'token', 'csrf')


def enmascarar(obj):
    if isinstance(obj, dict):
        return {k: ('***' if k in SENSIBLES else enmascarar(v)) for k, v in obj.items()}
    if isinstance(obj, list):
        return [enmascarar(x) for x in obj]
    if isinstance(obj, str):
        return re.sub(r'token=[A-Za-z0-9_\-]+', 'token=***', obj)
    return obj


class Evidencia:
    def __init__(self, tc):
        self.tc = tc
        self.pasos = []          # (tipo, dict)
        self.checks = []         # (descripcion, ok, obtenido)
        self.capturas = []       # nombres de archivo png
        self.notas = []

    def prep(self, texto):
        self.pasos.append(('prep', {'texto': texto}))

    def http(self, actor, metodo, ruta, cuerpo, r, extra_headers=None):
        try:
            resp = r.json()
        except ValueError:
            resp = f'<{r.headers.get("content-type", "")}, {len(r.content)} bytes>'
        self.pasos.append(('http', {'actor': actor, 'metodo': metodo, 'ruta': ruta, 'cuerpo': enmascarar(cuerpo),
                                    'headers': extra_headers or {}, 'status': r.status_code,
                                    'respuesta': enmascarar(resp), 'set_cookie': r.headers.get('set-cookie', '')}))

    def ver(self, descripcion, condicion, obtenido=None):
        self.checks.append((descripcion, bool(condicion), obtenido))
        return bool(condicion)

    def nota(self, texto):
        self.notas.append(texto)

# ---------------------------------------------------------------- generadores de archivos

def png(w, h, color=(228, 87, 46), total_bytes=None):
    raw = b''.join(b'\x00' + bytes(color) * w for _ in range(h))
    def chunk(t, d):
        return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)
    cab = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0))
    cola = chunk(b'IDAT', zlib.compress(raw, 9)) + chunk(b'IEND', b'')
    if total_bytes:
        relleno = total_bytes - len(cab) - len(cola) - 12 - 8
        cab += chunk(b'tEXt', b'Comment\x00' + b'x' * relleno)
    return cab + cola


def jpg(w, h, total_bytes=None):
    from PIL import Image
    b = io.BytesIO()
    Image.new('RGB', (w, h), (31, 42, 68)).save(b, 'JPEG', quality=80)
    d = b.getvalue()
    return d + b'\x00' * (total_bytes - len(d)) if total_bytes else d


def pdf(total_bytes=None):
    base = b'%PDF-1.4\n1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj\n2 0 obj<</Type/Pages/Count 1/Kids[3 0 R]>>endobj\n' \
           b'3 0 obj<</Type/Page/Parent 2 0 R/MediaBox[0 0 200 200]>>endobj\ntrailer<</Root 1 0 R>>\n%%EOF\n'
    if total_bytes is None:
        return base
    relleno = total_bytes - len(base) - 2
    return base[:-6] + b'%' + b'0' * relleno + b'\n' + base[-6:]


EJECUTABLE = b'MZ\x90\x00\x03\x00\x00\x00\x04\x00\x00\x00\xff\xff' + b'\x00' * 200
GIF = b'GIF89a\x01\x00\x01\x00\x80\x00\x00\x00\x00\x00\xff\xff\xff!\xf9\x04\x01\x00\x00\x00\x00,\x00\x00\x00\x00\x01\x00\x01\x00\x00\x02\x02D\x01\x00;'

# ---------------------------------------------------------------- clientes

class Cliente:
    def __init__(self, ctx, actor):
        self.ctx, self.actor = ctx, actor
        self.tok = self.csrf = None

    def _guardar_sesion(self, r):
        sc = r.headers.get('set-cookie', '')
        m1, m2 = re.search(r'sesion=([^;,\s]+)', sc), re.search(r'csrf=([^;,\s]+)', sc)
        if m1:
            self.tok = m1.group(1)
        if m2:
            self.csrf = m2.group(1)

    def pedir(self, metodo, ruta, json_=None, archivos=None, datos=None, headers=None, sin_csrf=False, registrar=True, nota=None):
        h = dict(headers or {})
        if self.tok:
            h['Cookie'] = f'sesion={self.tok}; csrf={self.csrf}'
        if self.csrf and metodo != 'GET' and not sin_csrf:
            h['X-CSRF-Token'] = self.csrf
        r = requests.request(metodo, BASE + ruta, json=json_, files=archivos, data=datos, headers=h, timeout=120, allow_redirects=False)
        self._guardar_sesion(r)
        if registrar:
            cuerpo = json_ if json_ is not None else ({'archivo': f'{archivos["archivo"][0]} ({len(archivos["archivo"][1])} bytes)', **(datos or {})}
                                                      if archivos else None)
            visibles = {k: v for k, v in (headers or {}).items()}
            if sin_csrf:
                visibles['X-CSRF-Token'] = '(omitido)'
            self.ctx.ev.http(self.actor + (f' — {nota}' if nota else ''), metodo, ruta, cuerpo, r, visibles)
        return r

    def get(self, ruta, **k):
        return self.pedir('GET', ruta, **k)

    def post(self, ruta, json_=None, **k):
        return self.pedir('POST', ruta, json_=json_ if json_ is not None else {}, **k)

    def patch(self, ruta, json_=None, **k):
        return self.pedir('PATCH', ruta, json_=json_ or {}, **k)

    def delete(self, ruta, **k):
        return self.pedir('DELETE', ruta, **k)

    def login(self, correo, clave, registrar=True):
        return self.post('/api/login', {'correo': correo, 'contrasena': clave}, registrar=registrar)

    def subir(self, nombre, contenido, proposito='diseno', registrar=True):
        return self.pedir('POST', '/api/archivos', archivos={'archivo': (nombre, contenido)}, datos={'proposito': proposito}, registrar=registrar)

# ---------------------------------------------------------------- contexto

class Contexto:
    _ops = [0]

    def __init__(self, tc, navegador=None):
        self.ev = Evidencia(tc)
        self.tc = tc
        self._nav = navegador
        self._productos = None

    # actores
    def visitante(self):
        return Cliente(self, 'Visitante')

    def rosa(self, registrar=False):
        c = Cliente(self, 'Rosa (clienta)')
        r = c.login('rosa.diaz@correo.test', 'Blz2026clave', registrar=registrar)
        assert r.status_code == 200, r.text
        return c

    def carlos(self, registrar=False):
        c = Cliente(self, 'Carlos (cliente)')
        assert c.login('carlos.quispe@correo.test', 'Blz2026clave', registrar=registrar).status_code == 200
        return c

    def admin(self, registrar=False):
        c = Cliente(self, 'Administradora')
        assert c.login('admin@blzsublimacion.test', 'Blz2026Admin', registrar=registrar).status_code == 200
        return c

    # ganchos del entorno de prueba
    def t(self, metodo, ruta, cuerpo=None, desc=None):
        r = requests.request(metodo, BASE + ruta, json=cuerpo, timeout=60)
        if desc:
            self.ev.prep(desc)
        return r.json()

    def reset(self):
        self.t('POST', '/__test__/reset')

    def reloj(self, lima=None, avanzar=None, desc=None):
        cuerpo = {}
        if lima:
            cuerpo['lima'] = lima
        if avanzar is not None:
            cuerpo['avanzar'] = avanzar
        r = self.t('POST', '/__test__/reloj', cuerpo)
        self.ev.prep(desc or f'Reloj del entorno: {r["reloj_lima"]} (hora de Lima)')
        return r

    def correos(self, para=None):
        return self.t('GET', '/__test__/correos' + (f'?para={para}' if para else ''))['correos']

    # catálogo
    def productos(self):
        if self._productos is None:
            lista = requests.get(BASE + '/api/productos').json()['productos']
            self._productos = {p['nombre']: requests.get(BASE + f'/api/productos/{p["id"]}').json() for p in lista}
        return self._productos

    def variante(self, producto, **attrs):
        p = self.productos()[producto]
        for v in p['variantes']:
            if all(v['atributos'].get(k) == val for k, val in attrs.items()):
                return v['id']
        raise KeyError((producto, attrs))

    def insumo(self, adm, nombre):
        r = adm.get('/api/admin/insumos', registrar=False).json()['insumos']
        return next(i for i in r if i['nombre'] == nombre)

    def fijar_stock(self, adm, nombre, stock, minimo=None):
        i = self.insumo(adm, nombre)
        cuerpo = {'stock': stock, 'motivo': 'Preparación de datos de prueba'}
        if minimo is not None:
            cuerpo['minimo'] = minimo
        r = adm.patch(f'/api/admin/insumos/{i["id"]}', cuerpo, registrar=False)
        self.ev.prep(f'Stock de "{nombre}" fijado en {stock}' + (f' (mínimo {minimo})' if minimo is not None else ''))
        return r

    def op(self, prefijo='YP'):
        Contexto._ops[0] += 1
        return f'{prefijo}{random.randint(10000, 99999)}{Contexto._ops[0]:04d}'

    # flujos
    def agregar(self, cli, producto, cantidad, texto='', registrar=False, archivo=None, **attrs):
        vid = self.variante(producto, **attrs)
        a = cli.subir('diseno.png', archivo or png(1600, 1200), registrar=registrar).json()
        return cli.post('/api/carrito/lineas', {'variante_id': vid, 'cantidad': cantidad, 'archivo_id': a['id'], 'texto': texto}, registrar=registrar)

    def pedido(self, cli, items, modalidad='recojo', distrito=None, direccion='Av. Larco 123, dpto. 402', registrar=False, receptor=None):
        for producto, cantidad, attrs in items:
            r = self.agregar(cli, producto, cantidad, registrar=registrar, **attrs)
            assert r.status_code == 201, r.text
        cuerpo = {'receptor': receptor or 'Rosa Díaz', 'celular': '987654321', 'modalidad': modalidad}
        if modalidad == 'delivery':
            cuerpo.update({'distrito': distrito, 'direccion': direccion})
        r = cli.post('/api/pedidos', cuerpo, registrar=registrar)
        assert r.status_code == 201, r.text
        p = r.json()
        self.ev.prep(f'Pedido {p["codigo"]} confirmado ({", ".join(f"{q} {pr}" for pr, q, _ in items)}; total S/ {p["total"]})')
        return p

    def pagar(self, cli, codigo, tipo='total', medio='Yape', registrar=False, operacion=None):
        comp = cli.subir('yape.jpg', jpg(600, 800), 'comprobante', registrar=registrar).json()
        r = cli.post(f'/api/pedidos/{codigo}/pagos', {'tipo': tipo, 'medio': medio, 'operacion': operacion or self.op(), 'comprobante_id': comp['id']},
                     registrar=registrar)
        assert r.status_code == 201, r.text
        self.ev.prep(f'Pago {tipo} registrado para {codigo} (S/ {r.json()["monto"]})')
        return r.json()

    def ver_admin(self, adm, codigo):
        return adm.get(f'/api/admin/pedidos/{codigo}', registrar=False).json()

    def validar(self, adm, codigo, tipo=None, registrar=False):
        p = self.ver_admin(adm, codigo)
        pg = next(x for x in p['pagos'] if x['estado'] == 'Por validar' and (tipo is None or x['tipo'] == tipo))
        r = adm.post(f'/api/admin/pagos/{pg["id"]}/validar', {'version': p['version']}, registrar=registrar)
        assert r.status_code == 200, r.text
        self.ev.prep(f'Administradora validó el pago {pg["tipo"]} de {codigo}')
        return r.json()

    def accion_admin(self, adm, codigo, accion, registrar=False, **cuerpo):
        p = self.ver_admin(adm, codigo)
        r = adm.post(f'/api/admin/pedidos/{codigo}/{accion}', {'version': p['version'], **cuerpo}, registrar=registrar)
        assert r.status_code == 200, r.text
        self.ev.prep(f'Administradora: {accion} en {codigo}')
        return r.json()

    def corregir(self, cli, codigo, registrar=False):
        p = cli.get(f'/api/pedidos/{codigo}', registrar=False).json()
        a = cli.subir('logo_hd.png', png(3000, 2000, (10, 120, 90)), registrar=registrar).json()
        r = cli.post(f'/api/pedidos/{codigo}/correccion', {'linea_id': p['lineas'][0]['id'], 'archivo_id': a['id'], 'version': p['version']},
                     registrar=registrar)
        assert r.status_code == 200, r.text
        self.ev.prep(f'Cliente corrigió el diseño de {codigo}')
        return r.json()

    def llevar_a(self, cli, adm, estado, items=None, tipo_pago='total'):
        """Crea un pedido y lo lleva al estado indicado usando la API real."""
        items = items or [('Taza blanca', 12, {})]
        p = self.pedido(cli, items)
        c = p['codigo']
        if estado == 'Pendiente de pago':
            return c
        self.pagar(cli, c, tipo_pago)
        if estado == 'Pago por validar':
            return c
        self.validar(adm, c)
        if estado == 'Diseño en revisión':
            return c
        if estado == 'Diseño observado':
            self.accion_admin(adm, c, 'observar', comentario='El logo se ve pixelado; sube otra versión')
            return c
        self.accion_admin(adm, c, 'aprobar')
        if estado == 'En producción':
            return c
        self.accion_admin(adm, c, 'avanzar', hacia='Listo para entrega')
        if estado == 'Listo para entrega':
            return c
        if tipo_pago == 'adelanto':
            self.pagar(cli, c, 'saldo')
            self.validar(adm, c, 'saldo')
        self.accion_admin(adm, c, 'avanzar', hacia='Entregado')
        return c

    # navegador
    def pagina(self, ancho=1280, alto=900):
        ctx = self._nav.new_context(viewport={'width': ancho, 'height': alto})
        return ctx.new_page()

    def captura(self, pagina, nombre, completa=True):
        self.capturas_dir = getattr(self, 'capturas_dir', None)
        archivo = f'{nombre}.png'
        pagina.screenshot(path=os.path.join(self.capturas_dir, archivo), full_page=completa)
        self.ev.capturas.append(archivo)
