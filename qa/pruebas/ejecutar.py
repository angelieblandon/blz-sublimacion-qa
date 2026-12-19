"""Ejecuta los casos de prueba de BLZ Sublimación en orden de riesgo y guarda la evidencia.

Uso:
    python ejecutar.py --ciclo 1            # todos los casos
    python ejecutar.py --ciclo 2 --solo TC-010,TC-011

Levanta el servidor en modo de prueba (puerto 8765), reinicia los datos antes de cada caso y escribe:
    qa/resultados_qa/evidencias/TC-XXX/evidencia.md (+ capturas .png)
    qa/resultados_qa/resultados_ciclo<N>.json
"""
import argparse, json, os, subprocess, sys, time, traceback, datetime as dt, shutil
import requests

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
RES = os.path.join(RAIZ, 'qa', 'resultados_qa')
sys.path.insert(0, AQUI)
import marco
import casos_cuentas_catalogo, casos_pedidos_pagos, casos_navegador  # noqa: F401 (registran los casos)

MOTIVO_NS = {
    'TC-201': 'El entorno simulado corre en http://localhost sin certificado TLS; HTTPS solo se puede verificar en el entorno publicado.',
    'TC-202': 'El entorno de ejecución solo tiene Chromium; Safari, Edge y Firefox requieren una granja de navegadores o equipos reales.',
    'TC-203': 'No existe un entorno de producción con respaldos programados; la restauración se verifica al publicar.',
}


def levantar_servidor():
    datos = os.path.join('/tmp', 'blz_datos_qa')
    shutil.rmtree(datos, ignore_errors=True)
    env = dict(os.environ, BLZ_MODO_PRUEBA='1', BLZ_DATOS=datos)
    p = subprocess.Popen([sys.executable, '-m', 'uvicorn', 'servidor:app', '--host', '127.0.0.1', '--port', '8765', '--log-level', 'warning'],
                         cwd=os.path.join(RAIZ, 'app'), env=env)
    for _ in range(60):
        try:
            if requests.get(marco.BASE + '/api/salud', timeout=1).ok:
                return p
        except requests.RequestException:
            time.sleep(0.5)
    raise RuntimeError('El servidor no respondió')


def bloque(v, limite=1800):
    t = json.dumps(v, ensure_ascii=False, indent=1) if not isinstance(v, str) else v
    return t if len(t) <= limite else t[:limite] + f'\n… (recortado, {len(t)} caracteres)'


def escribir_evidencia(meta, ev, estado, dur, fecha, error=None):
    carpeta = os.path.join(RES, 'evidencias', meta['id'])
    os.makedirs(carpeta, exist_ok=True)
    pre, pasos, esp = meta['datos']
    L = [f'# {meta["id"]} — {meta["esc"]}', '',
         '| Campo | Valor |', '|---|---|',
         f'| Historia | {meta["hu"]} |', f'| Riesgo | {meta["riesgo"]} ({meta["nivel"]}) |', f'| Técnica | {meta["tec"]} |',
         f'| Tipo de ejecución | {meta["ej"]} |', f'| Fecha de ejecución | {fecha} |', f'| Duración | {dur:.2f} s |',
         f'| **Estado** | **{estado}** |', '',
         '## Diseño del caso', '', f'- **Precondición:** {pre}', f'- **Pasos:** {pasos}', f'- **Resultado esperado:** {esp}', '']
    if estado == 'BLOCKED':
        L += ['## Motivo del bloqueo', '', MOTIVO_NS.get(meta['id'], 'No simulable en el entorno de prueba.'), '']
    else:
        L += ['## Resultado obtenido', '', '| # | Verificación | Resultado | Obtenido |', '|---|---|---|---|']
        for i, (d, ok, ob) in enumerate(ev.checks, 1):
            obt = json.dumps(ob, ensure_ascii=False) if not isinstance(ob, str) else ob
            obt = (obt or '').replace('|', '\\|').replace('\n', ' ')[:300]
            L.append(f'| {i} | {d.replace("|", "/")} | {"✅ Cumple" if ok else "❌ No cumple"} | {obt} |')
        if error:
            L += ['', '**Error durante la ejecución:**', '', '```text', error[-2500:], '```']
        if ev.notas:
            L += ['', '**Notas:** ' + ' · '.join(ev.notas)]
        L += ['', '## Registro de ejecución', '']
        n = 0
        for tipo, d in ev.pasos:
            if tipo == 'prep':
                L.append(f'- 🔧 *Preparación:* {d["texto"]}')
            else:
                n += 1
                cab = f'{d["metodo"]} {d["ruta"]}'
                L += ['', f'**{n}. {d["actor"]} → `{cab}` → {d["status"]}**', '']
                if d['headers']:
                    L.append('Cabeceras: ' + ', '.join(f'`{k}: {v}`' for k, v in d['headers'].items()))
                if d['cuerpo'] is not None:
                    L += ['', 'Petición:', '```json', bloque(d['cuerpo'], 700), '```']
                L += ['Respuesta:', '```json', bloque(d['respuesta']), '```']
                if d['set_cookie'] and 'sesion=' in d['set_cookie']:
                    flags = [f for f in ('HttpOnly', 'Secure', 'SameSite=lax') if f in d['set_cookie']]
                    L.append(f'Cookie de sesión emitida (valor oculto); atributos: {", ".join(flags)}')
        if ev.capturas:
            L += ['', '## Capturas', '']
            L += [f'![{c}]({c})' for c in ev.capturas]
    with open(os.path.join(carpeta, 'evidencia.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ciclo', type=int, default=1)
    ap.add_argument('--solo', default='')
    a = ap.parse_args()
    meta = {c['id']: c for c in json.load(open(os.path.join(AQUI, 'casos_metadatos.json'), encoding='utf-8'))['cases']}
    orden = sorted(meta.values(), key=lambda c: (-c['R'], c['riesgo'], c['id']))
    if a.solo:
        ids = set(a.solo.split(','))
        orden = [c for c in orden if c['id'] in ids]
    srv = levantar_servidor()
    from playwright.sync_api import sync_playwright
    pw = sync_playwright().start()
    nav = pw.chromium.launch()
    resultados = []
    try:
        for i, m in enumerate(orden, 1):
            tc = m['id']
            fecha = dt.datetime.now(dt.timezone(dt.timedelta(hours=-5))).strftime('%d/%m/%Y %H:%M:%S')
            ctx = marco.Contexto(tc, nav)
            ctx.capturas_dir = os.path.join(RES, 'evidencias', tc)
            if os.path.isdir(ctx.capturas_dir):
                shutil.rmtree(ctx.capturas_dir)
            os.makedirs(ctx.capturas_dir, exist_ok=True)
            t0, error = time.time(), None
            if m['ej'] == 'NS':
                estado = 'BLOCKED'
            elif tc not in marco.CASOS:
                estado, error = 'BLOCKED', 'Caso sin automatizar'
            else:
                f, params = marco.CASOS[tc]
                try:
                    ctx.reset()
                    f(ctx, **params)
                    estado = 'PASSED' if ctx.ev.checks and all(ok for _, ok, _ in ctx.ev.checks) else 'FAILED'
                except Exception:
                    error = traceback.format_exc()
                    estado = 'FAILED'
            dur = time.time() - t0
            escribir_evidencia(m, ctx.ev, estado, dur, fecha, error)
            fallas = [d for d, ok, _ in ctx.ev.checks if not ok]
            resultados.append({'id': tc, 'hu': m['hu'], 'riesgo': m['riesgo'], 'nivel': m['nivel'], 'tecnica': m['tec'], 'ej': m['ej'],
                               'escenario': m['esc'], 'estado': estado, 'duracion': round(dur, 2), 'verificaciones': len(ctx.ev.checks),
                               'fallas': fallas, 'error': (error or '').strip().split('\n')[-1][:300], 'capturas': ctx.ev.capturas, 'fecha': fecha})
            print(f'[{i:3d}/{len(orden)}] {tc} {estado:7s} {dur:6.2f}s {m["esc"][:60]}' + (f'  ← {fallas or resultados[-1]["error"]}' if estado == 'FAILED' else ''), flush=True)
    finally:
        nav.close(); pw.stop(); srv.terminate()
    salida = os.path.join(RES, f'resultados_ciclo{a.ciclo}.json')
    previos = []
    if a.solo and os.path.exists(salida):
        previos = [r for r in json.load(open(salida, encoding='utf-8'))['resultados'] if r['id'] not in {x['id'] for x in resultados}]
    todos = sorted(previos + resultados, key=lambda r: r['id'])
    json.dump({'ciclo': a.ciclo, 'generado': dt.datetime.now().isoformat(timespec='seconds'), 'resultados': todos},
              open(salida, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    from collections import Counter
    print('Resumen:', dict(Counter(r['estado'] for r in todos)))


if __name__ == '__main__':
    main()
