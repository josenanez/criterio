import React from 'react';
import './youtube.css';
import './hoja.css';
import './metodo.css';
import { avance, escribe, cursor, montar, sube } from './tiempo';
import { ROBOTS, ROSTRUM } from './lib/criterioImpresora';
import { Robot } from './portal/CriterioFamily';
import { CriterioLogo } from './portal/CriterioLogo';
import DATOS from './metodo.json';

/* «Un agente no es un prompt»: vertical 4:5, 1080×1350, para LinkedIn. Cómo se diseña, se construye, se
   prueba y se despliega un agente, con los archivos y los comandos reales del repositorio y la CTO de
   ejemplo. No pide contacto: firma y deja la dirección de la página del método.

   Cada recorte de archivo —la decisión, el rol, la fuente, la skill, el motor, el contrato, el rastro, la
   clave, la ronda, la versión— sale de metodo.json, que metodo_datos.py lee del repositorio: si el
   archivo cambia, el video cambia con él. Aquí solo se escriben los rótulos, las explicaciones y los
   tiempos. El resumen de negocio de la CTO es otro video (cto.jsx). */

const P = DATOS.proceso;
const FASES = { es: ['Diseñar', 'Construir', 'Probar', 'Desplegar'], en: ['Design', 'Build', 'Test', 'Deploy'] };
const corto = (s, n) => (s.length > n ? `${s.slice(0, n - 1).trimEnd()}…` : s);

const TEXTO = {
  es: {
    prompt: 'Eres un experto en tecnología. Revisa los cambios y dime si algo está mal.',
    gancho: ['Un agente', 'no es un prompt.'],
    proceso: 'Es un proceso: diseñar, construir, probar y desplegar.',
    ejemplo: 'Con los archivos reales de la CTO.',
    pasos: {
      decision: ['La decisión, escrita', 'Qué problema resuelve, con qué agentes y qué no hará. Antes de una línea de código.'],
      rol: ['El rol, en un archivo', 'Lo que hace cada agente, lo que nunca hace y cada señal con su regla.'],
      fuente: ['Las fuentes, verificadas', 'Cada norma, verificada en su fuente oficial y fechada. Cada regla la cita.'],
      skill: ['Las skills', 'Cómo se procesa cada tipo de documento. El agente la carga cuando la necesita.'],
      motor: ['El motor', 'El modelo de lenguaje (LLM) extrae cada dato con su cita. El código calcula la señal: la misma entrada, la misma respuesta.'],
      contrato: ['El contrato de cada comando', 'Qué recibe y qué escribe. La prueba lo compara contra cada corrida.'],
      rastro: ['El rastro', 'Cada corrida la registra el sistema, no el modelo: la pista de auditoría.'],
      material: ['El material', 'Organizaciones completas por industria y país, con sus trampas. Y entidades de control sanas.'],
      clave: ['La clave ciega', 'Lo que debe salir, escrito antes por un analista. Los agentes no la ven.'],
      ronda: ['La ronda', 'Los agentes trabajan sobre el material; cada señal y cada dato se califican contra la clave.'],
      defectos: ['Cada defecto, con su origen', 'estuvieron en el agente. El resto, en las instrucciones, el código y el material: se corrige una vez y queda corregido.'],
      puertas: ['Las puertas', 'Nada se libera con una puerta en rojo.'],
      liberar: ['Liberar', 'Cada versión con su huella SHA-256: lo que se instala se puede comprobar.'],
      instalar: ['Instalar y configurar', 'En una conversación: configura la entidad, pide los términos y deja el reloj diario.'],
      operar: ['Operar', 'Rostrum, una página para la dirección. Las preguntas vuelven al agente. Una versión cada viernes.'],
    },
    piso: 'de piso en señales',
    rondas: (a, b, n) => `de ${a} % a ${b} % en ${n} rondas`,
    verde: (n) => `${n} puertas en verde`,
    de: 'de',
    repite: 'El mismo proceso, doce roles.',
    linea: ['Ningún agente aprueba, califica ni decide.', 'El modelo de lenguaje (LLM) extrae con su cita, el código calcula y la decisión sigue siendo de la persona.'],
    url: 'josenanez.com/es/agents/metodo',
    licencia: 'Criterio · código abierto · Apache 2.0',
    pide: 'qué cambio entró sin aprobación',
  },
  en: {
    prompt: 'You are a technology expert. Review the changes and tell me if anything is wrong.',
    gancho: ['An agent', 'is not a prompt.'],
    proceso: 'It is a process: design, build, test and deploy.',
    ejemplo: 'With the CTO’s real files.',
    pasos: {
      decision: ['The decision, written down', 'What problem it solves, with which agents and what it will not do. Before a line of code.'],
      rol: ['The role, in one file', 'What each agent does, what it never does and every signal with its rule.'],
      fuente: ['The sources, verified', 'Every standard verified at its official source and dated. Every rule cites it.'],
      skill: ['The skills', 'How each kind of document is processed. The agent loads it when it needs it.'],
      motor: ['The engine', 'The language model (LLM) extracts each data point with its citation. The code calculates the signal: same input, same answer.'],
      contrato: ['Each command’s contract', 'What it takes and what it writes. The test checks it against every run.'],
      rastro: ['The trail', 'Every run is logged by the system, not by the model: the audit trail.'],
      material: ['The material', 'Complete organisations by industry and country, with their traps. And healthy control entities.'],
      clave: ['The blind key', 'What must come out, written beforehand by an analyst. The agents never see it.'],
      ronda: ['The round', 'The agents work on the material; every signal and every data point is graded against the key.'],
      defectos: ['Every defect, with its origin', 'were in the agent. The rest were in the instructions, the code and the material: fixed once, fixed for good.'],
      puertas: ['The gates', 'Nothing ships with a gate in red.'],
      liberar: ['Release', 'Every version with its SHA-256 fingerprint: what gets installed can be checked.'],
      instalar: ['Install and configure', 'In one conversation: it configures the entity, asks for the terms and sets the daily clock.'],
      operar: ['Operate', 'Rostrum, one page for leadership. Questions go back to the agent. A new version every Friday.'],
    },
    piso: 'signal floor',
    rondas: (a, b, n) => `from ${a}% to ${b}% over ${n} rounds`,
    verde: (n) => `${n} gates in green`,
    de: 'of',
    repite: 'The same process, twelve roles.',
    linea: ['No agent approves, grades or decides.', 'The language model (LLM) extracts with its citation, the code calculates and the decision stays with the person.'],
    url: 'josenanez.com/agents/metodo',
    licencia: 'Criterio · open source · Apache 2.0',
    pide: 'which change went in without approval',
  },
};

const coma = (x, l) => x.toLocaleString(l === 'en' ? 'en-US' : 'es-CO', { minimumFractionDigits: 1, maximumFractionDigits: 1 });

function Fases({ l, f, lt }) {
  return (
    <div className="pr-fases" style={sube(lt, 0.05, 0.3)}>
      {FASES[l].map((x, i) => <span key={x} className={i === f ? 'ahora' : i < f ? 'hecha' : ''}>{x}</span>)}
    </div>
  );
}

// Un archivo o una terminal: la ruta arriba y las líneas que aparecen una tras otra; `hl` resalta lo que importa.
function Panel({ ruta, lineas, lt, desde = 1.0, paso = 0.22 }) {
  return (
    <div className="pr-panel" style={sube(lt, desde - 0.3, 0.4)}>
      <div className="pr-ruta"><i /><i /><i /><span>{ruta}</span></div>
      <div className="pr-codigo">
        {lineas.map((x, k) => {
          const a = desde + k * paso;
          if (lt < a) return <div key={k} />;
          const { t, c } = typeof x === 'string' ? { t: x, c: '' } : x;
          const largo = t.length > 70 ? 140 : 70;
          return <div key={k} className={c}>{escribe(t, lt, a, largo)}{lt < a + t.length / largo ? cursor(t, lt, a, largo) : null}</div>;
        })}
      </div>
    </div>
  );
}

function Paso({ l, f, paso, lt, children }) {
  const [titulo, expl] = TEXTO[l].pasos[paso];
  return (
    <div>
      <Fases l={l} f={f} lt={lt} />
      <p className="pr-titulo" style={sube(lt, 0.15)}>{titulo}</p>
      <p className="pr-expl" style={sube(lt, 0.45)}>{expl}</p>
      {children}
    </div>
  );
}

function escenas(l) {
  const t = TEXTO[l];
  const pisos = DATOS.ejemplo.pisos;
  const fam = P.familia;
  const todos = ROSTRUM.familias.flatMap((f) => f.agentes);
  const json = (k, v, coma_ = true) => `  "${k}": ${JSON.stringify(v)}${coma_ ? ',' : ''}`;
  return [
    { dura: 7, oscuro: true, sinMarca: true, render: (lt) => (
      <div className="mt-gancho">
        <div className="mt-prompt" style={{ opacity: 1 - 0.65 * avance(lt, 2.2, 0.6) }}>{escribe(t.prompt, lt, 0.2, 52)}{cursor(t.prompt, lt, 0.2, 52)}</div>
        <h1 style={sube(lt, 2.4, 0.6)}>{t.gancho[0]}<br /><span>{t.gancho[1]}</span></h1>
        <p className="mt-sub" style={sube(lt, 3.4)}>{t.proceso}</p>
        <div className="pr-fases" style={{ ...sube(lt, 4.2), marginTop: 50 }}>{FASES[l].map((x, i) => (
          <span key={x} className={lt > 4.4 + i * 0.35 ? 'ahora' : ''}>{x}</span>))}</div>
        <p className="mt-nota" style={sube(lt, 5.6)}>{t.ejemplo}</p>
      </div>) },
    { dura: 7, oscuro: true, render: (lt) => (
      <Paso l={l} f={0} paso="decision" lt={lt}>
        <Panel lt={lt} ruta={P.decision.ruta} lineas={[{ t: `# ${P.decision.titulo}`, c: 'hl' }, '', ...P.decision.secciones.map((x) => ({ t: x, c: 'k' }))]} />
      </Paso>) },
    { dura: 8, oscuro: true, render: (lt) => (
      <Paso l={l} f={0} paso="rol" lt={lt}>
        <Panel lt={lt} ruta={fam.ruta} paso={0.25} lineas={['{', json('id', fam.agente), json('nombre', fam.nombre), json('rol', fam.rol[l]),
          { t: json('nunca', corto(fam.nunca[l], 52)), c: 'hl' }, '  "senales": [', { t: `    { "id": "${fam.senal.id}",`, c: 'hl' }, `      "${l}": "${corto(fam.senal[l], 44)}" }`, '  ]', '}']} />
      </Paso>) },
    { dura: 7, oscuro: true, render: (lt) => (
      <Paso l={l} f={0} paso="fuente" lt={lt}>
        <Panel lt={lt} ruta={P.fuente.ruta} lineas={['{', json('id', P.fuente.id), json('fuente', corto(P.fuente.fuente, 52)), json('consultada', P.fuente.consultada),
          { t: json('estado', P.fuente.estado, false), c: 'hl' }, '}']} />
      </Paso>) },
    { dura: 7, oscuro: true, render: (lt) => (
      <Paso l={l} f={1} paso="skill" lt={lt}>
        <Panel lt={lt} ruta={P.skill.ruta} lineas={['---', { t: P.skill.lineas[0], c: 'hl' }, corto(P.skill.lineas[1], 150), '---']} />
      </Paso>) },
    { dura: 9, oscuro: true, render: (lt) => (
      <Paso l={l} f={1} paso="motor" lt={lt}>
        <Panel lt={lt} ruta={P.motor.ruta} paso={0.5} lineas={[...P.motor.lineas.slice(0, 2).map((x) => ({ t: x, c: 'hl' })), '    …']} />
      </Paso>) },
    { dura: 7, oscuro: true, render: (lt) => (
      <Paso l={l} f={1} paso="contrato" lt={lt}>
        <Panel lt={lt} ruta={P.contrato.ruta} lineas={[`"${P.contrato.comando}": {`, `  "argumento": ${JSON.stringify(P.contrato.argumento)},`, { t: '  "escribe": [', c: 'k' },
          ...P.contrato.escribe.map((x, k) => ({ t: `    ${JSON.stringify(x)}${k < P.contrato.escribe.length - 1 ? ',' : ''}`, c: 'hl' })), '  ]', '}']} />
      </Paso>) },
    { dura: 6, oscuro: true, render: (lt) => (
      <Paso l={l} f={1} paso="rastro" lt={lt}>
        <Panel lt={lt} ruta={P.rastro.ruta} paso={0.35} lineas={P.rastro.lineas.map((x) => ({ t: x, c: 'hl' }))} />
      </Paso>) },
    { dura: 7, oscuro: true, render: (lt) => (
      <Paso l={l} f={2} paso="material" lt={lt}>
        <div className="pr-panel" style={sube(lt, 0.7, 0.4)}>
          <div className="pr-ruta"><i /><i /><i /><span>{P.material.ruta}/</span></div>
          <div className="pr-codigo pr-arbol">{P.material.entidades.map((e, k) => (
            <div key={e} className={e.startsWith('control') ? 'ok' : ''} style={{ opacity: avance(lt, 1.0 + k * 0.12, 0.25) }}>{`${e}/`}</div>))}</div>
        </div>
      </Paso>) },
    { dura: 7, oscuro: true, render: (lt) => (
      <Paso l={l} f={2} paso="clave" lt={lt}>
        <Panel lt={lt} ruta={`${P.material.ruta}/${P.material.entidades[0]}/clave.json`} lineas={['"esperado": [',
          ...P.material.esperado.map((x) => ({ t: `  { "signal": "${x.signal}", "key": "${x.key}" },`, c: 'hl' })), '  …', ']']} />
      </Paso>) },
    { dura: 8.5, oscuro: true, render: (lt) => {
      const a = pisos[0], b = pisos[pisos.length - 1];
      return (
        <Paso l={l} f={2} paso="ronda" lt={lt}>
          <Panel lt={lt} ruta={P.ronda.ruta} paso={0.45} lineas={P.ronda.lineas.map((x) => `$ ${corto(x, 62)}`)} />
          <div className="pr-mini" style={sube(lt, 3.2)}>
            <p className="v">{`${coma(Math.min(b.senales, a.senales + (b.senales - a.senales) * avance(lt, 3.3, 1.6)), l)} %`}</p>
            <p className="k">{t.piso}<br />{t.rondas(coma(a.senales, l), coma(b.senales, l), b.rondas)}</p>
          </div>
        </Paso>);
    } },
    { dura: 6.5, oscuro: true, render: (lt) => {
      const [titulo, expl] = t.pasos.defectos;
      return (
        <div>
          <Fases l={l} f={2} lt={lt} />
          <p className="pr-titulo" style={sube(lt, 0.15)}>{titulo}</p>
          <p className="mt-grande" style={sube(lt, 0.6, 0.6)}>{DATOS.defectos.agente}<small>{` ${t.de} ${DATOS.defectos.total}`}</small></p>
          <p className="pr-expl" style={sube(lt, 1.3)}>{expl}</p>
        </div>);
    } },
    { dura: 5.5, oscuro: true, render: (lt) => (
      <Paso l={l} f={2} paso="puertas" lt={lt}>
        <Panel lt={lt} ruta="terminal" paso={0.9} lineas={[`$ python3 ${P.puertas.ruta}`, { t: t.verde(P.puertas.total), c: 'ok' }]} />
      </Paso>) },
    { dura: 6.5, oscuro: true, render: (lt) => (
      <Paso l={l} f={3} paso="liberar" lt={lt}>
        <Panel lt={lt} ruta={P.liberar.ruta} lineas={['{', `  "version": "${P.liberar.version}",`, { t: `  "sha256": "${P.liberar.huella}…",`, c: 'hl' }, '  "familias": { "cto": … },', '}']} />
      </Paso>) },
    { dura: 7.5, oscuro: true, render: (lt) => (
      <Paso l={l} f={3} paso="instalar" lt={lt}>
        <Panel lt={lt} ruta="Claude Code" paso={0.55} lineas={['/plugin marketplace add josenanez/criterio', '/plugin install criterio-cto@criterio',
          { t: '/criterio-cto:cto-setup', c: 'hl' }, { t: `/criterio-changes:fausto ${t.pide}`, c: 'k' }]} />
      </Paso>) },
    { dura: 7.5, oscuro: true, render: (lt) => (
      <Paso l={l} f={3} paso="operar" lt={lt}>
        <p className="pr-expl" style={{ ...sube(lt, 0.9), color: '#fff', marginTop: 40 }}>{t.repite}</p>
        <div className="mt-equipo" style={{ zoom: 0.82 }}>{todos.map((a, k) => (
          <div key={a.id} style={sube(lt, 1.2 + k * 0.07, 0.3)}><div className="yt-bot"><Robot kind={a.id} vivo /></div><p>{a.nombre}</p></div>))}</div>
      </Paso>) },
    { dura: 7.5, oscuro: true, sinMarca: true, render: (lt) => (
      <div className="mt-firma">
        <p className="linea" style={sube(lt, 0.2, 0.6)}>{t.linea[0]} <span>{t.linea[1]}</span></p>
        <p className="autor" style={sube(lt, 2.2)}>José Ñáñez</p>
        <p className="url" style={sube(lt, 2.6)}>{t.url}</p>
        <div style={{ ...sube(lt, 3.0), marginTop: 40, zoom: 1.2 }}><CriterioLogo locale={l} oscuro /></div>
        <p className="lic" style={sube(lt, 3.3)}>{t.licencia}</p>
      </div>) },
  ];
}

// Los gestos de los robots: la misma hoja de estilo que usan el portal, Rostrum y los README.
const estilo = document.createElement('style');
estilo.textContent = ROBOTS.css;
document.head.appendChild(estilo);
const l = new URLSearchParams(location.search).get('l') === 'en' ? 'en' : 'es';
montar(escenas(l), 'Criterio');
