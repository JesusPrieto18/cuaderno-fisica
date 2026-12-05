/* Modelos SI: presión absoluta, temperatura kelvin, trabajo positivo del gas. */
const thermalPhysics = (() => {
  const R = 8.31446261815324, kB = 1.380649e-23, NA = 6.02214076e23;
  function process({kind, n, ti, vi, vf, tf, degrees}) {
    const cv = degrees * R / 2, gamma = 1 + R / cv, pi = n * R * ti / vi;
    if (kind === 'isochoric') vf = vi;
    else if (kind === 'isothermal') tf = ti;
    else if (kind === 'isobaric') tf = ti * vf / vi;
    else tf = ti * (vi / vf) ** (gamma - 1);
    const pf = n * R * tf / vf, du = n * cv * (tf - ti);
    const w = kind === 'isothermal' ? n * R * ti * Math.log(vf / vi)
      : kind === 'isobaric' ? pi * (vf - vi) : kind === 'isochoric' ? 0 : -du;
    const q = kind === 'adiabatic' ? 0 : du + w;
    const points = Array.from({length: 121}, (_, i) => {
      const x = i / 120, v = vi + (vf - vi) * x;
      const p = kind === 'isochoric' ? pi + (pf - pi) * x
        : kind === 'isothermal' ? n * R * ti / v
        : kind === 'isobaric' ? pi : pi * (vi / v) ** gamma;
      return [v * 1000, p / 1000];
    });
    return {pi, pf, ti, tf, vi, vf, cv, gamma, du, w, q, points};
  }
  function entropy({m1, m2, c1, c2, t1, t2}) {
    const a = m1 * c1, b = m2 * c2, dt = t2 - t1, tf = t1 + b / (a + b) * dt;
    // Cerca del equilibrio, evaluar log(1+u)-u por serie evita cancelar
    // dos contribuciones grandes. No se recorta ΔS para ocultar errores.
    const logRemainder = u => {
      let sum = 0, power = u * u;
      for (let k = 2; k <= 12; k++) {sum += (k % 2 ? 1 : -1) * power / k; power *= u;}
      return sum;
    };
    const at = x => {
      if (Math.abs(dt) < .001 * Math.min(t1, t2)) {
        const u = x * b / (a + b) * dt / t1, v = -x * a / (a + b) * dt / t2;
        return a * logRemainder(u) + b * logRemainder(v) + x * a * (b / (a + b)) * (dt / t1) * (dt / t2);
      }
      return a * Math.log1p(x * (tf - t1) / t1) + b * Math.log1p(x * (tf - t2) / t2);
    };
    const s1 = a * Math.log1p((tf - t1) / t1), s2 = b * Math.log1p((tf - t2) / t2);
    return {tf, s1, s2, total: at(1), q1: a * (tf - t1), q2: b * (tf - t2),
      tolerance: 64 * Number.EPSILON * (a + b), points: Array.from({length:101}, (_, i) => [i / 100, at(i / 100)])};
  }
  function maxwell(molarMass, t) {
    const rms = Math.sqrt(3 * R * t / molarMass), mp = Math.sqrt(2 * R * t / molarMass);
    const mean = Math.sqrt(8 * R * t / (Math.PI * molarMass));
    const density = v => 4 * Math.PI * (molarMass / (2 * Math.PI * R * t)) ** 1.5 * v * v * Math.exp(-molarMass * v * v / (2 * R * t));
    return {rms, mp, mean, density, energy: 1.5 * kB * t, molarEnergy: 1.5 * R * t,
      particleMass: molarMass / NA, points: Array.from({length:241}, (_, i) => {const v = 3 * rms * i / 240; return [v, density(v)];})};
  }
  return {R, process, entropy, maxwell};
})();

(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  if (!$('mix-result')) return;
  const fmt = (x, d = 2) => (Math.abs(x) < .5 * 10 ** -d ? 0 : x).toLocaleString('es-VE', {maximumFractionDigits:d, minimumFractionDigits:d});
  const sci = x => x.toLocaleString('es-VE', {notation:'scientific', maximumFractionDigits:3});
  const num = x => x !== 0 && (Math.abs(x) < .001 || Math.abs(x) >= 1e6) ? sci(x)
    : Math.abs(x) > 0 && Math.abs(x) < 1 ? x.toLocaleString('es-VE', {maximumSignificantDigits:5}) : fmt(x);
  const R = thermalPhysics.R;
  function mix() {
    const t = +$('hot-water').value, tf = (20 + t) / 2, q = .5 * 4186 * (tf - 20);
    $('water-input').value = fmt(t, 0) + ' °C';
    $('mix-fill').setAttribute('d', `M30 60H${30 + 5.4 * tf}`);
    $('mix-result').textContent = `Temperatura final: ${fmt(tf)} °C. El agua fría recibe ${fmt(q)} J y el agua caliente cede ${fmt(q)} J.`;
  }
  function gas() {
    const v = +$('volume').value, p = R * 300 / v;
    $('volume-input').value = fmt(v, 1) + ' L';
    $('pv-state').setAttribute('cx', 70 + v * 12);
    $('pv-state').setAttribute('cy', 275 - p * .46);
    $('gas-result').textContent = `V = ${fmt(v, 1)} L = ${fmt(v * .001, 4)} m³. Presión absoluta: ${fmt(p)} kPa = ${fmt(p * 1000)} Pa.`;
  }
  $('pv-curve').setAttribute('d', Array.from({length:141}, (_, i) => {const v = 5 + i / 4; return `${i ? 'L' : 'M'}${70 + v * 12} ${275 - R * 300 / v * .46}`;}).join(' '));
  function carnot() {
    const h = +$('hot').value, c = +$('cold').value, e = 1 - c / h, w = 1000 * e;
    $('hot-input').value = h + ' K'; $('cold-input').value = c + ' K';
    $('work-bar').setAttribute('width', 560 * e);
    $('carnot-result').textContent = `Eficiencia máxima: ${fmt(e * 100)} %. Trabajo entregado: ${fmt(w)} J/ciclo. Calor cedido: ${fmt(1000 - w)} J/ciclo.`;
  }
  // Las entradas vacías, fuera de rango o no finitas no conservan resultados obsoletos.
  function read(ids, resultId, svgId) {
    let invalid = null;
    const values = {};
    for (const id of ids) {
      const input = $(id), valid = input.checkValidity() && Number.isFinite(input.valueAsNumber);
      input.setAttribute('aria-invalid', String(!valid));
      input.setAttribute('aria-describedby', resultId);
      if (!valid && !invalid) invalid = input;
      values[id] = input.valueAsNumber;
    }
    $(svgId).hidden = !!invalid;
    if (invalid) {
      const label = document.querySelector(`label[for="${invalid.id}"]`).textContent;
      $(resultId).textContent = `${label}: introduce un número entre ${invalid.min} y ${invalid.max}. Se recalculará al corregirlo.`;
      return null;
    }
    return values;
  }
  function results(id, lines) {
    const list = document.createElement('ul');
    list.className = 'thermal-results';
    for (const line of lines) {
      const item = document.createElement('li');
      item.textContent = line;
      list.append(item);
    }
    $(id).replaceChildren(list);
  }
  const ns = 'http://www.w3.org/2000/svg';
  function el(tag, attrs, text) {
    const node = document.createElementNS(ns, tag);
    Object.entries(attrs).forEach(([k, v]) => node.setAttribute(k, v));
    if (text !== undefined) node.textContent = text;
    return node;
  }
  function chart(id, points, xMax, yMax, xLabel, yLabel, description) {
    const svg = $(id); svg.replaceChildren();
    svg.append(el('title', {}, description));
    const x = v => 92 + v / xMax * 500, y = v => 280 - v / yMax * 220;
    svg.append(el('path', {d:'M92 52V280H600', fill:'none', stroke:'#242424', 'stroke-width':1.5}));
    for (let i = 0; i <= 4; i++) {
      const xv = xMax * i / 4, yv = yMax * i / 4;
      svg.append(el('path', {d:`M${x(xv)} 280v5 M87 ${y(yv)}h5`, stroke:'#595959'}));
      svg.append(el('text', {x:x(xv), y:305, 'text-anchor':'middle'}, num(xv)));
      svg.append(el('text', {x:82, y:y(yv)+5, 'text-anchor':'end'}, num(yv)));
    }
    svg.append(el('text', {x:92, y:28}, yLabel));
    svg.append(el('text', {x:592, y:338, 'text-anchor':'end'}, xLabel));
    const path = points.map(([vx, vy], i) => `${i ? 'L' : 'M'}${x(vx)} ${y(vy)}`).join(' ');
    svg.append(el('path', {d:path, fill:'none', stroke:'#285b70', 'stroke-width':3}));
    return {svg, x, y, path};
  }
  function marker(ch, vx, vy, shape, name, color = '#7e2836') {
    const x = ch.x(vx), y = ch.y(vy);
    const attrs = {fill:color, stroke:'#f8f7f4', 'stroke-width':1.5};
    const node = shape === 'circle' ? el('circle', {...attrs, cx:x, cy:y, r:6})
      : shape === 'square' ? el('rect', {...attrs, x:x-5, y:y-5, width:10, height:10})
      : el('path', {...attrs, d:`M${x} ${y-7}l7 7-7 7-7-7Z`});
    node.append(el('title', {}, name)); ch.svg.append(node);
  }
  function processes() {
    const kind = $('process-kind').value, isochoric = kind === 'isochoric';
    $('process-vf-control').hidden = isochoric; $('process-vf').disabled = isochoric;
    $('process-tf-control').hidden = !isochoric; $('process-tf').disabled = !isochoric;
    $('process-help').textContent = isochoric ? 'Volumen constante: cambia la temperatura final para recorrer la recta vertical.' : 'El volumen final determina el estado final según la trayectoria elegida.';
    const ids = ['process-n', 'process-t', 'process-vi', isochoric ? 'process-tf' : 'process-vf'];
    const a = read(ids, 'process-result', 'process-svg'); if (!a) return;
    const n = a['process-n'];
    const s = thermalPhysics.process({kind, n, ti:a['process-t'], vi:a['process-vi'] / 1000,
      vf:a['process-vf'] / 1000, tf:a['process-tf'], degrees:$('process-gas').value === 'mono' ? 3 : 5});
    const ch = chart('process-svg', s.points, Math.max(s.vi, s.vf)*1200, Math.max(s.pi, s.pf)*.0012,
      'V (L)', 'p (kPa)', 'Trayectoria pV; I inicial, F final. ' + $('process-kind').selectedOptions[0].textContent);
    if (!isochoric) {
      const area = el('path', {d:`${ch.path}L${ch.x(s.vf*1000)} 280L${ch.x(s.vi*1000)} 280Z`, fill:'#b4d1da', opacity:.4});
      ch.svg.insertBefore(area, ch.svg.querySelector('path'));
    }
    marker(ch, s.vi*1000, s.pi/1000, 'circle', 'I: estado inicial');
    marker(ch, s.vf*1000, s.pf/1000, 'square', 'F: estado final');
    ch.svg.append(el('text', {x:ch.x(s.vi*1000)+9, y:ch.y(s.pi/1000)-12}, 'I'));
    ch.svg.append(el('text', {x:ch.x(s.vf*1000)+9, y:ch.y(s.pf/1000)+23}, 'F'));
    const residual = s.q-s.w-s.du;
    const dimensionsOK = Math.abs(s.pi*s.vi-n*R*s.ti) < 1e-8*Math.max(1,n*R*s.ti)
      && Math.abs((s.pi/1000)*(s.vi*1000)-n*R*s.ti) < 1e-8*Math.max(1,n*R*s.ti);
    results('process-result', [
      `Inicial: Tᵢ = ${num(s.ti)} K`,
      `Vᵢ = ${num(s.vi*1000)} L = ${num(s.vi)} m³`,
      `pᵢ = ${num(s.pi/1000)} kPa`,
      `Final: T𝒻 = ${num(s.tf)} K`,
      `V𝒻 = ${num(s.vf*1000)} L = ${num(s.vf)} m³`,
      `p𝒻 = ${num(s.pf/1000)} kPa`,
      `W = ${num(s.w)} J`,
      `Q = ${num(s.q)} J`,
      `ΔU = ${num(s.du)} J`,
      `Cᵥ = ${fmt(s.cv)} J/(mol·K)`,
      `γ = ${fmt(s.gamma,4)}`,
      `Cierre Q − W − ΔU = ${num(residual)} J`,
      `Validación dimensional ${dimensionsOK ? 'correcta' : 'fallida'}: pᵢVᵢ = ${num(s.pi*s.vi)} Pa·m³ = ${num(n*R*s.ti)} J = nRTᵢ`,
      `kPa·L da el mismo valor`,
      `Las unidades de W, Q y ΔU son J.`
    ]);
  }
  function entropy() {
    const a = read(['entropy-m1','entropy-m2','entropy-c1','entropy-c2','entropy-t1','entropy-t2'], 'entropy-result','entropy-svg'); if (!a) return;
    const s = thermalPhysics.entropy(Object.fromEntries(Object.entries(a).map(([k,v]) => [k.replace('entropy-',''),v])));
    chart('entropy-svg', s.points, 1, Math.max(s.total*1.15, 1e-6), 'Fracción de calor transferido x', 'ΔS total (J/K)', 'Entropía total generada durante el contacto térmico');
    const verdict = s.total >= 0 ? 'ΔS total ≥ 0: satisface la segunda ley.'
      : s.total >= -s.tolerance ? 'ΔS total ≈ 0 dentro de la tolerancia de redondeo numérico.' : 'Error numérico: ΔS total negativa fuera de tolerancia.';
    results('entropy-result', [
      `Equilibrio: T𝒻 = ${num(s.tf)} K`,
      `Q₁ = ${num(s.q1)} J`,
      `Q₂ = ${num(s.q2)} J`,
      `Q₁ + Q₂ = ${num(s.q1+s.q2)} J`,
      `ΔS₁ = ${num(s.s1)} J/K`,
      `ΔS₂ = ${num(s.s2)} J/K`,
      `ΔS total = ${num(s.total)} J/K`,
      `${verdict} Las capacidades (J/K) multiplican logaritmos adimensionales.`
    ]);
  }
  function maxwell() {
    const a = read(['mb-mass','mb-temperature'], 'mb-result','mb-svg'); if (!a) return;
    const mass = a['mb-mass']/1000, s = thermalPhysics.maxwell(mass, a['mb-temperature']);
    const ch = chart('mb-svg', s.points, 3*s.rms, 1.15*s.density(s.mp), 'Rapidez v (m/s)', 'f(v) (s/m)', 'Densidad de probabilidad de Maxwell–Boltzmann');
    for (const [v,shape,name,color] of [[s.mp,'circle','Más probable','#285b70'],[s.mean,'square','Media','#242424'],[s.rms,'diamond','RMS','#7e2836']]) {
      ch.svg.append(el('path', {d:`M${ch.x(v)} 280V${ch.y(s.density(v))}`, stroke:color, 'stroke-dasharray':'4 4'}));
      marker(ch,v,s.density(v),shape,name,color);
    }
    results('mb-result', [
      `M = ${num(mass)} kg/mol`,
      `masa por partícula = ${sci(s.particleMass)} kg`,
      `Rapidez más probable = ${fmt(s.mp)} m/s`,
      `rapidez media = ${fmt(s.mean)} m/s`,
      `v rms = ${fmt(s.rms)} m/s`,
      `Energía cinética media de traslación = ${sci(s.energy)} J por partícula`,
      `energía molar de traslación = ${num(s.molarEnergy)} J/mol`,
      `Comprobación: M(v rms)²/3 = ${num(mass*s.rms*s.rms/3)} J/mol = RT.`
    ]);
  }
  for (const [ids, fn] of [[['hot-water'],mix],[['volume'],gas],[['hot','cold'],carnot],
    [['process-kind','process-gas','process-n','process-t','process-vi','process-vf','process-tf'],processes],
    [['entropy-m1','entropy-m2','entropy-c1','entropy-c2','entropy-t1','entropy-t2'],entropy],
    [['mb-mass','mb-temperature'],maxwell]]) {
    ids.forEach(id => $(id).addEventListener($(id).tagName === 'SELECT' ? 'change' : 'input', fn));
    fn();
  }
})();
