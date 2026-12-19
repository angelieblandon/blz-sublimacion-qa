/* BLZ Sublimación — interfaz del MVP simulado */
const $ = (s, r = document) => r.querySelector(s);
const el = (tag, attrs = {}, ...hijos) => {
  const n = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (k === 'class') n.className = v; else if (k === 'text') n.textContent = v;
    else if (k.startsWith('on')) n.addEventListener(k.slice(2), v); else n.setAttribute(k, v);
  }
  hijos.flat().forEach(h => n.append(h instanceof Node ? h : document.createTextNode(h ?? '')));
  return n;
};
const cookie = n => (document.cookie.split('; ').find(c => c.startsWith(n + '=')) || '').split('=')[1];
const qs = n => new URLSearchParams(location.search).get(n);
let SESION = null;

async function api(metodo, ruta, cuerpo, headers = {}) {
  const h = { ...headers };
  if (cuerpo && !(cuerpo instanceof FormData)) h['Content-Type'] = 'application/json';
  const csrf = cookie('csrf');
  if (csrf && metodo !== 'GET') h['X-CSRF-Token'] = csrf;
  const r = await fetch(ruta, { method: metodo, headers: h, credentials: 'same-origin',
    body: cuerpo ? (cuerpo instanceof FormData ? cuerpo : JSON.stringify(cuerpo)) : undefined });
  let data = {};
  try { data = await r.json(); } catch (e) {}
  return { ok: r.ok, status: r.status, data };
}
const errorTexto = r => `${r.data.mensaje || 'Ocurrió un error'} (${r.status} ${r.data.codigo || ''})`;

async function subir(archivo, proposito) {
  const fd = new FormData(); fd.append('archivo', archivo); fd.append('proposito', proposito);
  return api('POST', '/api/archivos', fd);
}

/* --- encabezado --- */
async function encabezado() {
  const r = await api('GET', '/api/sesion');
  SESION = r.ok ? r.data.usuario : null;
  const nav = el('nav', {},
    el('a', { href: '/' , text: 'Catálogo' }),
    el('a', { href: '/carrito.html', text: 'Carrito' }),
    el('a', { href: '/pedidos.html', text: 'Mis pedidos' }));
  if (SESION && SESION.rol === 'administradora') nav.append(el('a', { href: '/admin.html', text: 'Panel' }));
  if (SESION) nav.append(el('a', { href: '#', id: 'salir', text: `Salir (${SESION.nombres})`, onclick: async e => { e.preventDefault(); await api('POST', '/api/logout'); location.href = '/'; } }));
  else nav.append(el('a', { href: '/login.html?volver=' + encodeURIComponent(location.pathname + location.search), text: 'Ingresar' }));
  document.body.prepend(el('header', { class: 'barra' }, el('div', { class: 'cont' },
    el('a', { class: 'logo', href: '/' }, 'BLZ ', el('span', { text: 'Sublimación' })), nav)));
  document.body.append(el('footer', { text: 'BLZ Sublimación · MVP simulado para el proyecto final de QA · Diciembre 2026' }));
}

/* --- ilustraciones simples de productos --- */
const SVG = {
  'Polo': '<path d="M30 20 L50 10 Q60 22 70 10 L90 20 L100 42 L84 48 L84 100 L36 100 L36 48 L20 42 Z" fill="#fff" stroke="#1f2a44" stroke-width="3"/>',
  'Gorra': '<path d="M22 70 Q24 30 60 28 Q96 30 98 70 Z" fill="#fff" stroke="#1f2a44" stroke-width="3"/><path d="M60 70 L112 74 Q104 84 60 82 Z" fill="#1f2a44"/>',
  'Taza blanca': '<rect x="26" y="28" width="56" height="66" rx="8" fill="#fff" stroke="#1f2a44" stroke-width="3"/><path d="M82 44 Q104 46 100 64 Q98 78 82 78" fill="none" stroke="#1f2a44" stroke-width="5"/>',
  'Taza mágica': '<rect x="26" y="28" width="56" height="66" rx="8" fill="#1f2a44"/><path d="M82 44 Q104 46 100 64 Q98 78 82 78" fill="none" stroke="#1f2a44" stroke-width="5"/><circle cx="54" cy="60" r="12" fill="#e4572e"/>',
  'Plato': '<circle cx="60" cy="60" r="44" fill="#fff" stroke="#1f2a44" stroke-width="3"/><circle cx="60" cy="60" r="30" fill="none" stroke="#cfc7ba" stroke-width="3"/>',
  'Tomatodo': '<rect x="44" y="14" width="32" height="12" rx="3" fill="#1f2a44"/><rect x="38" y="26" width="44" height="80" rx="12" fill="#fff" stroke="#1f2a44" stroke-width="3"/>',
  'Llavero': '<circle cx="60" cy="24" r="10" fill="none" stroke="#1f2a44" stroke-width="3"/><rect x="34" y="36" width="52" height="64" rx="10" fill="#fff" stroke="#1f2a44" stroke-width="3"/>',
  'Bolsa de tela': '<path d="M44 34 Q44 14 60 14 Q76 14 76 34" fill="none" stroke="#1f2a44" stroke-width="4"/><rect x="26" y="34" width="68" height="72" rx="4" fill="#fff" stroke="#1f2a44" stroke-width="3"/>',
  'Lámina de metal': '<rect x="18" y="26" width="84" height="64" rx="4" fill="#e9edf2" stroke="#1f2a44" stroke-width="3"/><circle cx="26" cy="34" r="3" fill="#1f2a44"/><circle cx="94" cy="34" r="3" fill="#1f2a44"/>',
};
const ilustracion = cat => { const d = el('div', { class: 'img' }); d.innerHTML = `<svg viewBox="0 0 120 120" aria-hidden="true">${SVG[cat] || SVG['Lámina de metal']}</svg>`; return d; };

/* --- catálogo --- */
async function paginaCatalogo() {
  const r = await api('GET', '/api/productos');
  const g = $('#productos');
  r.data.productos.forEach(p => g.append(el('a', { class: 'tarjeta prod', href: `/producto.html?id=${p.id}`, 'data-producto': p.nombre },
    ilustracion(p.categoria), el('h3', { text: p.nombre }),
    el('div', { class: 'precio', text: `Desde S/ ${p.precio_desde}` }),
    el('span', { class: 'etq' + (p.estado === 'Agotado' ? ' agotado' : ''), text: p.estado }))));
}

/* --- detalle y personalización --- */
const COLORES = { 'blanco': '#ffffff', 'gris claro': '#d9d9d9', 'celeste': '#bfe3f5', 'rosado': '#f6cbd6' };
async function paginaProducto() {
  const r = await api('GET', `/api/productos/${qs('id')}`);
  if (!r.ok) { $('main').innerHTML = ''; $('main').append(el('h1', { text: 'Producto no encontrado' })); return; }
  const p = r.data;
  $('#nombre').textContent = p.nombre; $('#descripcion').textContent = p.descripcion;
  const area = $('#area'); area.style.width = p.area_impresion.ancho + 'px';
  area.style.aspectRatio = `${p.area_impresion.ancho} / ${p.area_impresion.alto}`;
  if (p.estado === 'Agotado') { $('#estado').textContent = 'Agotado'; $('#estado').className = 'etq agotado'; $('#agregar').classList.add('oculto'); }
  const selects = $('#atributos');
  const claves = Object.keys(p.variantes[0].atributos);
  claves.forEach(k => {
    const valores = [...new Set(p.variantes.map(v => v.atributos[k]))];
    const s = el('select', { id: 'attr-' + k, 'data-attr': k }, valores.map(v => el('option', { value: v, text: v })));
    s.addEventListener('change', cambioVariante);
    selects.append(el('label', { for: 'attr-' + k, text: k[0].toUpperCase() + k.slice(1) }), s);
  });
  const varianteActual = () => p.variantes.find(v => claves.every(k => v.atributos[k] === $('#attr-' + k).value));
  let imagen = null, temporizador = null;
  function dibujar() {
    const img = $('#prev-img'), txt = $('#prev-texto'), pdf = $('#prev-pdf'), vacio = $('#prev-vacio');
    const tieneTexto = txt.textContent.trim().length > 0;
    vacio.classList.toggle('oculto', !!imagen);
    if (imagen && imagen.pdf) { img.classList.add('oculto'); pdf.classList.remove('oculto'); return; }
    pdf.classList.add('oculto');
    if (!imagen) { img.classList.add('oculto'); return; }
    const aw = area.clientWidth, ah = area.clientHeight - (tieneTexto ? 44 : 0);
    const esc = Math.min(aw / imagen.w, ah / imagen.h);
    img.src = imagen.url; img.style.width = Math.round(imagen.w * esc) + 'px'; img.style.height = Math.round(imagen.h * esc) + 'px';
    img.classList.remove('oculto');
  }
  function cambioVariante() {
    const v = varianteActual();
    const color = $('#attr-color') ? $('#attr-color').value : 'blanco';
    $('#lienzo').style.background = COLORES[color] || '#ffffff'; $('#lienzo').dataset.color = color;
    $('#lienzo').dataset.variante = v ? v.id : '';
    cotizar(); dibujar();
  }
  async function cotizar() {
    const v = varianteActual(); const q = Number($('#cantidad').value);
    const out = $('#cotizacion'); out.innerHTML = '';
    if (!v) { out.append(el('div', { class: 'error', text: 'Combinación no disponible' })); return; }
    const c = await api('POST', '/api/cotizar', { variante_id: v.id, cantidad: q });
    if (!c.ok) { out.append(el('div', { class: 'error', id: 'error-cantidad', text: errorTexto(c) })); return; }
    out.append(el('div', {}, el('span', { text: 'Precio unitario' }), el('b', { id: 'unitario', text: `S/ ${c.data.unitario}` })),
      el('div', {}, el('span', { text: 'Descuento' }), el('b', { id: 'descuento', text: `${c.data.descuento_pct} %` })),
      el('div', {}, el('span', { text: 'Total' }), el('b', { id: 'total', text: `S/ ${c.data.total}` })));
  }
  $('#archivo').addEventListener('change', () => {
    const f = $('#archivo').files[0]; if (!f) return;
    if (f.type === 'application/pdf' || f.name.toLowerCase().endsWith('.pdf')) { imagen = { pdf: true }; dibujar(); return; }
    const url = URL.createObjectURL(f); const i = new Image();
    i.onload = () => { imagen = { url, w: i.naturalWidth, h: i.naturalHeight }; dibujar(); };
    i.src = url;
  });
  $('#texto').addEventListener('input', () => {
    $('#prev-texto').textContent = $('#texto').value; dibujar();
    clearTimeout(temporizador);
    temporizador = setTimeout(async () => {
      const v = await api('POST', '/api/textos/validar', { texto: $('#texto').value });
      $('#error-texto').textContent = v.ok ? '' : errorTexto(v);
    }, 250);
  });
  $('#cantidad').addEventListener('input', cotizar);
  if (qs('cantidad')) $('#cantidad').value = qs('cantidad');
  $('#agregar').addEventListener('click', async () => {
    const msg = $('#mensaje-agregar'); msg.textContent = '';
    if (!SESION) { location.href = '/login.html?volver=' + encodeURIComponent(`/producto.html?id=${p.id}&cantidad=${$('#cantidad').value}`); return; }
    const f = $('#archivo').files[0];
    if (!f) { msg.textContent = 'Sube el archivo de tu diseño.'; return; }
    const s = await subir(f, 'diseno'); if (!s.ok) { msg.textContent = errorTexto(s); return; }
    const a = await api('POST', '/api/carrito/lineas', { variante_id: varianteActual().id, cantidad: Number($('#cantidad').value), archivo_id: s.data.id, texto: $('#texto').value });
    if (!a.ok) { msg.textContent = errorTexto(a); return; }
    location.href = '/carrito.html';
  });
  cambioVariante();
  window.addEventListener('resize', dibujar);
}

/* --- ingreso y registro --- */
async function paginaLogin() {
  const volver = qs('volver') || '/';
  $('#form-login').addEventListener('submit', async e => {
    e.preventDefault();
    const r = await api('POST', '/api/login', { correo: $('#correo').value, contrasena: $('#contrasena').value });
    if (!r.ok) { $('#error-login').textContent = errorTexto(r); return; }
    location.href = volver;
  });
  $('#form-registro').addEventListener('submit', async e => {
    e.preventDefault();
    const r = await api('POST', '/api/registro', { nombres: $('#r-nombres').value, apellidos: $('#r-apellidos').value, correo: $('#r-correo').value,
      celular: $('#r-celular').value, contrasena: $('#r-contrasena').value, consentimiento: $('#r-consentimiento').checked });
    if (!r.ok) { $('#error-registro').textContent = errorTexto(r); return; }
    location.href = volver;
  });
}

/* --- carrito y confirmación --- */
async function paginaCarrito() {
  if (!SESION) { location.href = '/login.html?volver=/carrito.html'; return; }
  const claveIdem = (crypto.randomUUID && crypto.randomUUID()) || String(Date.now());
  const z = await api('GET', '/api/zonas');
  const sel = $('#distrito');
  z.data.distritos_lima.forEach(d => sel.append(el('option', { value: d, text: d })));
  async function pintar() {
    const modalidad = $('#modalidad').value;
    const q = modalidad === 'delivery' ? `?modalidad=delivery&distrito=${encodeURIComponent(sel.value)}` : '?modalidad=recojo';
    $('#campos-delivery').classList.toggle('oculto', modalidad !== 'delivery');
    let r = await api('GET', '/api/carrito' + q);
    $('#error-entrega').textContent = '';
    if (!r.ok) { $('#error-entrega').textContent = errorTexto(r); r = await api('GET', '/api/carrito'); }
    const c = r.data, lista = $('#lineas'); lista.innerHTML = '';
    if (!c.lineas.length) { lista.append(el('div', { class: 'mensaje' }, 'Tu carrito está vacío. ', el('a', { href: '/', text: 'Ver catálogo' }))); $('#checkout').classList.add('oculto'); return; }
    c.lineas.forEach(l => {
      const cant = el('input', { type: 'number', min: '1', max: '200', value: l.cantidad, 'aria-label': 'Cantidad' });
      cant.addEventListener('change', async () => { const x = await api('PATCH', `/api/carrito/lineas/${l.id}`, { cantidad: Number(cant.value) }); if (!x.ok) alertaLinea(x); pintar(); });
      lista.append(el('div', { class: 'tarjeta linea-carrito', 'data-linea': l.id },
        el('div', {}, el('b', { text: l.descripcion }), el('div', { class: 'nota', text: `S/ ${l.unitario} c/u · ${l.descuento_pct} % dscto. · Total S/ ${l.total}` + (l.texto ? ` · Texto: "${l.texto}"` : '') }),
          l.disponible ? '' : el('span', { class: 'etq mal', text: 'No disponible' })),
        cant, el('button', { class: 'boton sec peq quitar', onclick: async () => { await api('DELETE', `/api/carrito/lineas/${l.id}`); pintar(); } }, 'Quitar')));
    });
    $('#res-subtotal').textContent = `S/ ${c.subtotal}`; $('#res-descuento').textContent = `S/ ${c.descuento}`;
    $('#res-delivery').textContent = c.delivery ? `S/ ${c.delivery}` : '—'; $('#res-total').textContent = c.total ? `S/ ${c.total}` : '—';
    $('#res-fecha').textContent = c.fecha_estimada || '—';
  }
  const alertaLinea = x => { $('#error-confirmar').textContent = errorTexto(x); };
  $('#modalidad').addEventListener('change', pintar); sel.addEventListener('change', pintar);
  $('#confirmar').addEventListener('click', async () => {
    $('#error-confirmar').textContent = '';
    const cuerpo = { receptor: $('#receptor').value, celular: $('#celular').value, modalidad: $('#modalidad').value };
    if (cuerpo.modalidad === 'delivery') Object.assign(cuerpo, { distrito: sel.value, direccion: $('#direccion').value, referencia: $('#referencia').value });
    const r = await api('POST', '/api/pedidos', cuerpo, { 'Idempotency-Key': claveIdem });
    if (!r.ok) { $('#error-confirmar').textContent = errorTexto(r); return; }
    location.href = `/pedido.html?codigo=${r.data.codigo}`;
  });
  $('#receptor').value = `${SESION.nombres} ${SESION.apellidos}`;
  pintar();
}

/* --- mis pedidos --- */
async function paginaPedidos() {
  if (!SESION) { location.href = '/login.html?volver=/pedidos.html'; return; }
  const pagina = Number(qs('pagina') || 1);
  const r = await api('GET', `/api/pedidos?pagina=${pagina}`);
  const t = $('#lista');
  if (r.data.mensaje) { t.append(el('div', { class: 'mensaje' }, r.data.mensaje + '. ', el('a', { href: '/', text: 'Ver catálogo' }))); return; }
  const tabla = el('table', { class: 'tabla' }, el('thead', {}, el('tr', {}, ['Código', 'Fecha', 'Total', 'Estado'].map(x => el('th', { text: x })))));
  const tb = el('tbody'); r.data.pedidos.forEach(p => tb.append(el('tr', {}, el('td', {}, el('a', { href: `/pedido.html?codigo=${p.codigo}`, text: p.codigo })),
    el('td', { text: p.fecha }), el('td', { text: `S/ ${p.total}` }), el('td', { text: p.estado }))));
  tabla.append(tb); t.append(tabla);
  if (r.data.total > pagina * 10) t.append(el('a', { class: 'boton sec peq', href: `/pedidos.html?pagina=${pagina + 1}` }, 'Siguiente página'));
}

/* --- detalle del pedido (cliente) --- */
function pintarPedido(p, destino) {
  destino.innerHTML = '';
  destino.append(
    el('div', { class: 'fila' }, el('h1', { text: p.codigo }), el('span', { class: 'etq', id: 'estado-pedido', text: p.estado })),
    el('div', { class: 'dos' },
      el('div', { class: 'tarjeta' }, el('h2', { text: 'Resumen' }),
        el('div', { text: `Entrega: ${p.modalidad === 'delivery' ? 'Delivery a ' + p.distrito + ' — ' + p.direccion : 'Recojo en tienda'}` }),
        el('div', { text: `Recibe: ${p.receptor} · ${p.celular}` }),
        el('div', { text: `Subtotal S/ ${p.subtotal} · Descuento S/ ${p.descuento} · Delivery S/ ${p.delivery}` }),
        el('div', {}, el('b', { text: `Total S/ ${p.total}` })),
        el('div', { text: `Fecha estimada de entrega: ${p.fecha_estimada}` }),
        p.saldo_pendiente !== '0.00' ? el('div', { class: 'etq aviso', text: `Saldo pendiente S/ ${p.saldo_pendiente}` }) : '',
        p.reembolso !== 'No aplica' ? el('div', { class: 'etq aviso', text: `Reembolso: ${p.reembolso}` }) : '',
        el('h2', { text: 'Productos' }),
        ...p.lineas.map(l => el('div', { class: 'nota' }, `${l.cantidad} × ${l.descripcion} — S/ ${l.total}` + (l.texto ? ` — Texto: "${l.texto}"` : '') + ` — Diseño v${l.version_diseno}`)),
        el('h2', { text: 'Pagos' }),
        ...(p.pagos.length ? p.pagos.map(x => el('div', { class: 'nota' }, `${x.tipo} · ${x.medio} · S/ ${x.monto} · ${x.estado}` + (x.motivo_rechazo ? ` — ${x.motivo_rechazo}` : ''))) : [el('div', { class: 'nota', text: 'Sin pagos registrados' })])),
      el('div', { class: 'tarjeta' }, el('h2', { text: 'Historial' }),
        el('ul', { class: 'timeline', id: 'timeline' }, p.eventos.map(e => el('li', {}, el('div', { class: 'cuando', text: `${e.fecha} · ${e.usuario}` }),
          el('div', {}, el('b', { text: e.accion }), e.hacia ? ` → ${e.hacia}` : ''), e.comentario ? el('div', { class: 'comentario', text: e.comentario }) : ''))))));
}

async function paginaPedido() {
  if (!SESION) { location.href = '/login.html?volver=' + encodeURIComponent(location.pathname + location.search); return; }
  const r = await api('GET', `/api/pedidos/${qs('codigo')}`);
  const main = $('#contenido');
  if (!r.ok) { main.append(el('h1', { text: 'Pedido no encontrado' })); return; }
  const p = r.data; pintarPedido(p, main);
  const acciones = el('div', { class: 'tarjeta' }, el('h2', { text: 'Acciones' })); main.append(acciones);
  const msg = el('div', { class: 'error', id: 'error-accion' });
  const formPago = tipos => {
    const tipo = el('select', { id: 'pago-tipo' }, tipos.map(t => el('option', { value: t, text: t === 'total' ? `Total S/ ${p.total}` : t === 'adelanto' ? 'Adelanto 50 %' : `Saldo S/ ${p.saldo_pendiente}` })));
    const medio = el('select', { id: 'pago-medio' }, ['Yape', 'Plin', 'Transferencia'].map(m => el('option', { value: m, text: m })));
    const op = el('input', { id: 'pago-operacion', placeholder: 'Número de operación' });
    const comp = el('input', { id: 'pago-comprobante', type: 'file', accept: '.jpg,.jpeg,.png,.pdf' });
    const clave = (crypto.randomUUID && crypto.randomUUID()) || String(Date.now());
    acciones.append(el('label', { text: 'Pagar' }), tipo, medio, op, comp, el('button', { class: 'boton', id: 'registrar-pago', onclick: async () => {
      if (!comp.files[0]) { msg.textContent = 'Sube tu comprobante.'; return; }
      const s = await subir(comp.files[0], 'comprobante'); if (!s.ok) { msg.textContent = errorTexto(s); return; }
      const x = await api('POST', `/api/pedidos/${p.codigo}/pagos`, { tipo: tipo.value, medio: medio.value, operacion: op.value, comprobante_id: s.data.id }, { 'Idempotency-Key': clave });
      if (!x.ok) { msg.textContent = errorTexto(x); return; } location.reload();
    } }, 'Registrar pago'));
  };
  if (p.estado_codigo === 'PENDIENTE_PAGO') formPago(p.unidades >= 12 ? ['total', 'adelanto'] : ['total']);
  if (p.saldo_pendiente !== '0.00' && ['DISENO_EN_REVISION', 'DISENO_OBSERVADO', 'EN_PRODUCCION', 'LISTO_ENTREGA'].includes(p.estado_codigo)
      && !p.pagos.some(x => x.tipo === 'saldo' && x.estado === 'Por validar')) formPago(['saldo']);
  if (p.estado_codigo === 'DISENO_OBSERVADO') {
    const obs = [...p.eventos].reverse().find(e => e.accion.startsWith('Diseño observado'));
    const arch = el('input', { type: 'file', id: 'corr-archivo', accept: '.png,.jpg,.jpeg,.pdf' });
    const txt = el('input', { id: 'corr-texto', value: p.lineas[0].texto || '' });
    acciones.append(el('div', { class: 'mensaje', text: `Observación: ${obs ? obs.comentario : ''}` }), el('label', { text: 'Nuevo archivo' }), arch,
      el('label', { text: 'Texto' }), txt, el('button', { class: 'boton', id: 'reenviar', onclick: async () => {
        const cuerpo = { linea_id: p.lineas[0].id, version: p.version, texto: txt.value };
        if (arch.files[0]) { const s = await subir(arch.files[0], 'diseno'); if (!s.ok) { msg.textContent = errorTexto(s); return; } cuerpo.archivo_id = s.data.id; }
        const x = await api('POST', `/api/pedidos/${p.codigo}/correccion`, cuerpo); if (!x.ok) { msg.textContent = errorTexto(x); return; } location.reload();
      } }, 'Reenviar corrección'));
  }
  if (['PENDIENTE_PAGO', 'PAGO_POR_VALIDAR', 'DISENO_EN_REVISION', 'DISENO_OBSERVADO'].includes(p.estado_codigo)) {
    const mot = el('select', { id: 'cancel-motivo' }, ['Ya no lo necesito', 'Me equivoqué en el pedido', 'Demora en la atención', 'Otro'].map(m => el('option', { value: m, text: m })));
    const otro = el('input', { id: 'cancel-texto', placeholder: 'Si elegiste "Otro", cuéntanos el motivo' });
    acciones.append(el('label', { text: 'Cancelar pedido' }), mot, otro, el('button', { class: 'boton sec', id: 'cancelar', onclick: async () => {
      if (!confirmarAccion('¿Seguro que quieres cancelar el pedido?')) return;
      const x = await api('POST', `/api/pedidos/${p.codigo}/cancelar`, { motivo: mot.value, texto: otro.value, version: p.version });
      if (!x.ok) { msg.textContent = errorTexto(x); return; } location.reload();
    } }, 'Cancelar pedido'));
  }
  acciones.append(msg);
}
/* confirmación en línea sin diálogos del navegador */
function confirmarAccion() { return true; }

/* --- panel de la administradora --- */
async function paginaAdmin() {
  if (!SESION || SESION.rol !== 'administradora') { $('main').innerHTML = ''; $('main').append(el('h1', { text: 'Acceso solo para la administradora' })); return; }
  const res = await api('GET', '/api/admin/resumen');
  const cards = $('#resumen');
  cards.append(el('div', { class: 'tarjeta' }, el('b', { text: res.data.total }), 'Pedidos'),
    el('div', { class: 'tarjeta' }, el('b', { text: res.data.pagos_por_validar }), 'Pagos por validar'),
    el('div', { class: 'tarjeta' }, el('b', { text: res.data.disenos_por_revisar }), 'Diseños por revisar'),
    el('div', { class: 'tarjeta' }, el('b', { text: res.data.alertas_stock }), 'Alertas de stock'));
  const estados = $('#f-estado'); estados.append(el('option', { value: '', text: 'Todos' }));
  Object.keys(res.data.por_estado).forEach(e => estados.append(el('option', { value: e, text: `${e} (${res.data.por_estado[e]})` })));
  async function buscar() {
    const p = new URLSearchParams();
    if (estados.value) p.set('estado', estados.value);
    if ($('#f-desde').value) p.set('desde', $('#f-desde').value);
    if ($('#f-hasta').value) p.set('hasta', $('#f-hasta').value);
    if ($('#f-cliente').value) p.set('cliente', $('#f-cliente').value);
    const r = await api('GET', '/api/admin/pedidos?' + p.toString());
    const t = $('#lista'); t.innerHTML = '';
    if (!r.ok) { t.append(el('div', { class: 'error', text: errorTexto(r) })); return; }
    if (r.data.mensaje) { t.append(el('div', { class: 'mensaje', text: r.data.mensaje })); return; }
    const tabla = el('table', { class: 'tabla' }, el('thead', {}, el('tr', {}, ['Código', 'Fecha', 'Cliente', 'Total', 'Estado'].map(x => el('th', { text: x })))));
    const tb = el('tbody');
    r.data.pedidos.forEach(x => tb.append(el('tr', {}, el('td', {}, el('a', { href: '#', text: x.codigo, onclick: e => { e.preventDefault(); detalle(x.codigo); } })),
      el('td', { text: x.fecha }), el('td', { text: x.cliente }), el('td', { text: `S/ ${x.total}` }), el('td', { text: x.estado }))));
    tabla.append(tb); t.append(tabla);
  }
  async function detalle(codigo) {
    const r = await api('GET', `/api/admin/pedidos/${codigo}`); const p = r.data; const d = $('#detalle'); pintarPedido(p, d);
    const acc = el('div', { class: 'tarjeta' }, el('h2', { text: 'Acciones de la administradora' })); d.append(acc);
    const msg = el('div', { class: 'error' });
    const accion = async (ruta, cuerpo) => { const x = await api('POST', ruta, { version: p.version, ...cuerpo }); if (!x.ok) { msg.textContent = errorTexto(x); return; } detalle(codigo); };
    p.pagos.filter(x => x.estado === 'Por validar').forEach(x => {
      const motivo = el('input', { placeholder: 'Motivo del rechazo (10 a 300 caracteres)' });
      acc.append(el('div', { class: 'fila' }, el('span', { text: `Pago ${x.tipo} S/ ${x.monto} · ${x.medio} ${x.operacion}` }),
        el('button', { class: 'boton peq sec', onclick: async () => { const e = await api('GET', `/api/archivos/${x.comprobante_id}/enlace`); if (e.ok) window.open(e.data.url); } }, 'Ver comprobante'),
        el('button', { class: 'boton peq', onclick: () => accion(`/api/admin/pagos/${x.id}/validar`, {}) }, 'Validar'),
        motivo, el('button', { class: 'boton peq sec', onclick: () => accion(`/api/admin/pagos/${x.id}/rechazar`, { motivo: motivo.value }) }, 'Rechazar')));
    });
    if (p.estado_codigo === 'DISENO_EN_REVISION') {
      const com = el('textarea', { placeholder: 'Comentario para el cliente (10 a 500 caracteres)' });
      acc.append(el('label', { text: 'Revisión del diseño' }), com, el('div', { class: 'fila' },
        el('button', { class: 'boton peq', onclick: () => accion(`/api/admin/pedidos/${codigo}/aprobar`, {}) }, 'Aprobar'),
        el('button', { class: 'boton peq sec', onclick: () => accion(`/api/admin/pedidos/${codigo}/observar`, { comentario: com.value }) }, 'Observar'),
        el('button', { class: 'boton peq sec', onclick: () => accion(`/api/admin/pedidos/${codigo}/rechazar`, { comentario: com.value }) }, 'Rechazar')));
    }
    if (p.estado_codigo === 'EN_PRODUCCION') acc.append(el('button', { class: 'boton', onclick: () => accion(`/api/admin/pedidos/${codigo}/avanzar`, { hacia: 'Listo para entrega' }) }, 'Pasar a Listo para entrega'));
    if (p.estado_codigo === 'LISTO_ENTREGA') acc.append(el('button', { class: 'boton', onclick: () => accion(`/api/admin/pedidos/${codigo}/avanzar`, { hacia: 'Entregado' }) }, 'Marcar como Entregado'));
    acc.append(msg);
  }
  $('#buscar').addEventListener('click', buscar);
  buscar();
}

/* --- arranque --- */
document.addEventListener('DOMContentLoaded', async () => {
  await encabezado();
  const pagina = document.body.dataset.pagina;
  ({ catalogo: paginaCatalogo, producto: paginaProducto, login: paginaLogin, carrito: paginaCarrito,
     pedidos: paginaPedidos, pedido: paginaPedido, admin: paginaAdmin }[pagina] || (() => {}))();
});
