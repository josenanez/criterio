import React from 'react';
import './youtube.css';
import './hoja.css';
import './metodo.css';
import './practicas.css';
import './ciclo.css';
import { avance, escribe, cursor, montar, sube } from './tiempo';
import { CriterioLogo } from './portal/CriterioLogo';
import DATOS from './ciclo.json';

/* «Cómo se construye un agente, archivo por archivo»: vertical 4:5, 1080×1350, para LinkedIn. Las prácticas
   técnicas de The AI-Native SDLC Playbook de Anthropic: las seis etapas del ciclo y, en cada una, la
   capacidad del agente con el archivo que la hace posible. Los ejemplos de archivo son propios (un caso
   bancario), no copiados del documento; la fuente va en pantalla y Criterio solo en la firma. */

// Con `?formato=16x9`, el mismo video en horizontal, 1920×1080, para YouTube: el texto a la izquierda y el archivo a la derecha.
const ANCHO = new URLSearchParams(location.search).get('formato') === '16x9';
if (ANCHO) document.documentElement.classList.add('ancho');
// Las etapas, los pasos y los textos viven en ciclo.json: los usa también la página de método del portal.
const ETAPAS = DATOS.etapas;
const PASOS = DATOS.pasos;
const TEXTO = DATOS.texto;

function Etapas({ l, e, lt }) {
  return (
    <div className="pr-fases cc-etapas" style={sube(lt, 0.05, 0.3)}>
      {ETAPAS[l].map((x, i) => <span key={x} className={i === e ? 'ahora' : i < e ? 'hecha' : ''}>{x}</span>)}
    </div>
  );
}

function Panel({ ruta, lineas, lt, desde, paso = 0.2 }) {
  return (
    <div className="pr-panel cc-panel" style={sube(lt, desde - 0.3, 0.4)}>
      <div className="pr-ruta"><i /><i /><i /><span>{ruta}</span></div>
      <div className="pr-codigo">
        {lineas.map((x, n) => {
          const a = desde + n * paso;
          if (lt < a) return <div key={n} />;
          const { t, c } = typeof x === 'string' ? { t: x, c: '' } : x;
          return <div key={n} className={c}>{escribe(t, lt, a, 80)}{lt < a + t.length / 80 ? cursor(t, lt, a, 80) : null}</div>;
        })}
      </div>
    </div>
  );
}

function Paso({ l, d, lt }) {
  const t = TEXTO[l];
  let desde = 1.1;
  const paneles = d.paneles.map(([ruta, lineas]) => {
    const el = <Panel key={ruta} ruta={ruta} lineas={lineas} lt={lt} desde={desde} />;
    desde += lineas.length * 0.2 + 0.4;
    return el;
  });
  const tiers = d.tiers ? (
    <div className="cc-tiers" style={sube(lt, desde)}>{d.tiers.map(([a, b], n) => <div key={a} className={n === 2 ? 'oro' : ''}><b>{a}</b><span>{b}</span></div>)}</div>
  ) : null;
  const regla = <p className="cc-regla" style={sube(lt, desde + 0.5)}>{d.regla}</p>;
  const cabeza = (
    <>
      <Etapas l={l} e={d.e} lt={lt} />
      <p className="mt-k" style={{ ...sube(lt, 0.1), marginTop: 34 }}>{`${t.capacidad} · ${d.cap}`}</p>
      <p className="cc-titulo" style={sube(lt, 0.2)}>{d.titulo}</p>
      <p className="cc-expl" style={sube(lt, 0.5)}>{d.expl}</p>
    </>
  );
  if (ANCHO) {
    return (
      <div className="cc-paso">
        {cabeza}
        <div className="cc-dos">
          <div className="cc-der">{paneles}</div>
          <div className="cc-izq">{tiers}{regla}</div>
        </div>
        <p className="pc-fuente" style={{ opacity: avance(lt, 1.0, 0.4) }}>{t.fuente}</p>
      </div>
    );
  }
  return (
    <div className="cc-paso">
      {cabeza}
      {paneles}
      {tiers}
      {regla}
      <p className="pc-fuente" style={{ opacity: avance(lt, 1.0, 0.4) }}>{t.fuente}</p>
    </div>
  );
}

function escenas(l) {
  const t = TEXTO[l];
  const anchos = { antes: [10, 12, 44, 12, 12, 10], despues: [10, 12, 8, 12, 12, 10] };
  return [
    { dura: 9, oscuro: true, sinMarca: true, render: (lt) => (
      <div className="mt-gancho">
        <h1 className="cc-h1" style={sube(lt, 0.2, 0.5)}>{t.gancho[0]} <span>{t.gancho[1]}</span></h1>
        {['antes', 'despues'].map((q, j) => (
          <div key={q} className="cc-barra" style={sube(lt, 1.2 + j * 1.0)}>
            <p className="pc-et">{t[q]}</p>
            <div>{ETAPAS[l].map((x, i) => (
              <i key={x} className={i === 2 ? 'oro' : ''} style={{ flex: j === 1 && i === 2 ? anchos.antes[2] - (anchos.antes[2] - anchos.despues[2]) * avance(lt, 2.4, 1.0) : anchos[q][i] }}><span>{x}</span></i>))}</div>
          </div>))}
        <p className="mt-sub" style={sube(lt, 3.6)}>{t.lento}</p>
        <p className="mt-nota" style={sube(lt, 4.6)}>{t.como}</p>
        <p className="pc-fuente" style={{ opacity: avance(lt, 1.0, 0.4), position: 'static', marginTop: 40 }}>{t.fuente}</p>
      </div>) },
    { dura: 9, oscuro: true, render: (lt) => (
      <div className="cc-paso">
        <Etapas l={l} e={-1} lt={lt} />
        <p className="cc-titulo" style={{ ...sube(lt, 0.2), marginTop: 50 }}>{t.cadenaT}</p>
        <p className="cc-expl" style={sube(lt, 0.5)}>{t.cadenaS}</p>
        <div className="cc-cadena">{t.cadena.map((x, i) => (
          <div key={x} style={sube(lt, 1.2 + i * 0.45, 0.35)}><small>{ETAPAS[l][i]}</small><b className={i === 5 ? 'oro' : ''}>{x}</b>{i < 5 ? <em>↓</em> : <em className="oro">↺</em>}</div>))}</div>
        <p className="pc-fuente" style={{ opacity: avance(lt, 1.0, 0.4) }}>{t.fuente}</p>
      </div>) },
    ...PASOS[l].map((d) => ({ dura: d.paneles.length > 1 || d.tiers ? 10 : 9, oscuro: true, render: (lt) => <Paso l={l} d={d} lt={lt} /> })),
    { dura: 9, oscuro: true, render: (lt) => (
      <div className="cc-paso">
        <p className="mt-k" style={sube(lt, 0.1)}>{t.resumenT}</p>
        <div className="cc-resumen">{t.resumen.map(([a, b], i) => (
          <div key={a} style={sube(lt, 0.4 + i * 0.18, 0.3)}><b>{a}</b><span>{b}</span></div>))}</div>
        <p className="pc-gancho" style={{ ...sube(lt, 2.8, 0.6), marginTop: 60 }}>{t.cierre[0]} <span>{t.cierre[1]}</span></p>
        <p className="pc-fuente" style={{ opacity: avance(lt, 1.0, 0.4) }}>{t.fuente}</p>
      </div>) },
    { dura: 6, oscuro: true, sinMarca: true, render: (lt) => (
      <div className="mt-firma">
        <p className="autor" style={{ ...sube(lt, 0.3), marginTop: 0 }}>José Ñáñez</p>
        <p className="url" style={sube(lt, 0.8)}>{t.url}</p>
        <div style={{ ...sube(lt, 1.3), marginTop: 40, zoom: 1.2 }}><CriterioLogo locale={l} oscuro /></div>
      </div>) },
  ];
}

const l = new URLSearchParams(location.search).get('l') === 'en' ? 'en' : 'es';
montar(escenas(l), 'José Ñáñez');
