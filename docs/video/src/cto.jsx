import React from 'react';
import './youtube.css';
import './hoja.css';
import './metodo.css';
import { Eyebrow, avance, escribe, cursor, montar, sube } from './tiempo';
import { ROBOTS, ROSTRUM } from './lib/criterioImpresora';
import { CRITERIO_NIVEL_C } from './lib/criterioNivelC';
import { CRITERIO_CTO } from './lib/criterioCto';
import { CRITERIO_PAISES } from './lib/criterioPaises';
import { CRITERIO_SECTORES } from './lib/criterioSectores';
import { dondeSeProbo } from './portal/agentsMapa';
import { Robot } from './portal/CriterioFamily';
import { CriterioLogo } from './portal/CriterioLogo';
import DATOS from './metodo.json';

/* «La CTO, con su equipo de agentes»: vertical 4:5, 1080×1350, para LinkedIn. El resumen de negocio de la
   CTO en diez capas, de la pregunta a la plataforma: el anuncio de la familia. No pide contacto: firma y
   deja la dirección del portal. El cómo se construye un agente es otro video (metodo.jsx).

   Lo que el portal publica de la CTO —sus agentes, su rol, sus señales y comandos, sus fuentes, dónde se
   probó— sale de src/lib, como en los demás videos. Lo que el portal no publica —el piso ronda por
   ronda, los días, las skills, la red, los defectos y el costo— sale de metodo.json, que escribe
   metodo_datos.py desde el repositorio. Aquí solo se escriben los rótulos y los tiempos. */

const EJ = DATOS.ejemplo.sigla;
const FICHA = { cto: CRITERIO_CTO }[EJ];
if (!FICHA) throw new Error(`El video no tiene la ficha del portal de ${EJ}`);

const TEXTO = {
  es: {
    prompt: 'Eres un experto en tecnología. Revisa los cambios y dime si algo está mal.',
    gancho: ['La CTO,', 'con su equipo de agentes.'],
    capas: 'De la pregunta del comité a la plataforma, en diez capas.',
    capa: (n, t) => `Capa ${n} · ${t}`,
    ejemplo: 'El ejemplo: la CTO',
    t: ['La pregunta de negocio', 'El rol y su estándar', 'Las fuentes, verificadas', 'Las skills', 'Extrae y calcula',
      'Los comandos y el reloj', 'La prueba ciega', 'El mundo real', 'La eficiencia', 'La plataforma'],
    pregunta: '¿Qué cambio entró a producción sin su aprobación?',
    preguntaSub: 'Cada agente nace de una pregunta que el comité ya se hace.',
    rolSub: 'Dos agentes, cada uno con su parte del rol.',
    fuentesSub: 'Cada regla cita su norma, y cada norma está verificada en su fuente oficial.',
    skillsSub: 'En dorado, las que comparten: procesan lo mismo con las mismas reglas.',
    llm: 'El modelo de lenguaje (LLM) extrae',
    cita: 'Cada dato, con su cita: el archivo, la página, la fila.',
    codigo: 'El código calcula',
    regla: 'cambio en producción\n  sin aprobación\n  o antes de ella',
    senal: 'Señal',
    reglas: (n) => `${n} señales, cada una con su regla.`,
    pasos: [['Setup', 'Configura la entidad, una vez'], ['Barrido', 'Lleva cada documento a la ficha, con su cita'],
      ['Reloj diario', 'Sin pendientes, toma el camino corto'], ['Reporte', 'Lo que llega al comité']],
    comandos: (n) => `${n} comandos.`,
    candados: ['La clave la escribe un analista, antes.', 'Los agentes no la ven.', 'En las entidades de control, cualquier señal es una falla.'],
    piso: 'Piso con 95 % de confianza, en las señales, ronda por ronda',
    ronda: 'ronda',
    ensena: 'Lo que enseña la prueba',
    defectos: (a, t) => [`${a}`, ` de ${t}`],
    defectosSub: 'defectos estuvieron en el agente. El resto, en las instrucciones, el código y el material: se corrige una vez y queda corregido.',
    paises: ['país', 'países'],
    industrias: ['industria', 'industrias'],
    exporta: 'Probada con las exportaciones de ServiceNow, Jira, Flexera y la facturación de AWS: exacta contra la clave.',
    consulta: 'USD por consulta, en mediana',
    segundos: (s) => `${s} segundos de respuesta.`,
    reloj: 'Un día sin pendientes',
    antes: 'Antes', ahora: 'Ahora', tokens: 'mil tokens',
    red: (a, s, r) => `${a} agentes · ${s} skills · ${r} roles`,
    redSub: 'Todos sobre el mismo núcleo. Y Rostrum: una página para la dirección.',
    repite: 'El mismo método, doce veces.',
    repiteSub: (d, p, i) => `La CTO: de la decisión a ${p} países y ${i} industrias, en ${d} días.`,
    linea: ['Ningún agente aprueba, califica ni decide.', 'El modelo de lenguaje (LLM) extrae con su cita, el código calcula y la decisión sigue siendo de la persona.'],
    url: 'josenanez.com/es/agents',
    licencia: 'Criterio · código abierto · Apache 2.0',
  },
  en: {
    prompt: 'You are a technology expert. Review the changes and tell me if anything is wrong.',
    gancho: ['The CTO,', 'with its agent team.'],
    capas: 'From the committee’s question to the platform, in ten layers.',
    capa: (n, t) => `Layer ${n} · ${t}`,
    ejemplo: 'The example: the CTO',
    t: ['The business question', 'The role and its standard', 'The sources, verified', 'The skills', 'Extract and calculate',
      'The commands and the clock', 'The blind test', 'The real world', 'Efficiency', 'The platform'],
    pregunta: 'Which change reached production without its approval?',
    preguntaSub: 'Every agent starts from a question the committee already asks.',
    rolSub: 'Two agents, each with its part of the role.',
    fuentesSub: 'Every rule cites its standard, and every standard is verified at its official source.',
    skillsSub: 'In gold, the shared ones: they process the same things by the same rules.',
    llm: 'The language model (LLM) extracts',
    cita: 'Every data point, with its citation: the file, the page, the row.',
    codigo: 'The code calculates',
    regla: 'change in production\n  without approval\n  or before it',
    senal: 'Signal',
    reglas: (n) => `${n} signals, each with its rule.`,
    pasos: [['Setup', 'Configures the entity, once'], ['Scan', 'Brings each document into the record, with its citation'],
      ['Daily clock', 'With nothing pending, it takes the short path'], ['Report', 'What reaches the committee']],
    comandos: (n) => `${n} commands.`,
    candados: ['An analyst writes the key, beforehand.', 'The agents never see it.', 'In the control entities, any signal is a failure.'],
    piso: 'Floor at 95% confidence, on signals, round by round',
    ronda: 'round',
    ensena: 'What the testing teaches',
    defectos: (a, t) => [`${a}`, ` of ${t}`],
    defectosSub: 'defects were in the agent. The rest were in the instructions, the code and the material: fixed once, fixed for good.',
    paises: ['country', 'countries'],
    industrias: ['industry', 'industries'],
    exporta: 'Tested with exports from ServiceNow, Jira, Flexera and AWS billing: exact against the key.',
    consulta: 'USD per query, median',
    segundos: (s) => `${s} seconds to answer.`,
    reloj: 'A day with nothing pending',
    antes: 'Before', ahora: 'Now', tokens: 'thousand tokens',
    red: (a, s, r) => `${a} agents · ${s} skills · ${r} roles`,
    redSub: 'All on the same core. And Rostrum: one page for leadership.',
    repite: 'The same method, twelve times.',
    repiteSub: (d, p, i) => `The CTO: from the decision to ${p} countries and ${i} industries, in ${d} days.`,
    linea: ['No agent approves, grades or decides.', 'The language model (LLM) extracts with its citation, the code calculates and the decision stays with the person.'],
    url: 'josenanez.com/agents',
    licencia: 'Criterio · open source · Apache 2.0',
  },
};

const coma = (x, d, l) => x.toLocaleString(l === 'en' ? 'en-US' : 'es-CO', { minimumFractionDigits: d, maximumFractionDigits: d });
const uno = (n, [s, p]) => (n === 1 ? s : p);

function Cabeza({ t, n, lt }) {
  return (
    <div style={sube(lt, 0.05)}>
      <p className="mt-k">{t.capa(n, t.t[n - 1])}</p>
    </div>
  );
}

// El piso de la familia del ejemplo, ronda por ronda: la línea se dibuja con el tiempo.
function Curva({ lt, l, t }) {
  const p = DATOS.ejemplo.pisos;
  const W = 912, H = 460, x0 = 70, x1 = W - 120, y0 = 40, y1 = H - 60;
  const x = (i) => x0 + (i / (p.length - 1)) * (x1 - x0);
  const y = (v) => y1 - ((v - 94) / 6) * (y1 - y0);
  const d = p.map((r, i) => `${i ? 'L' : 'M'}${x(i).toFixed(1)},${y(r.senales).toFixed(1)}`).join(' ');
  const k = avance(lt, 2.0, 3.2);
  const largo = 2000;
  const fin = p[p.length - 1];
  return (
    <svg className="mt-curva" viewBox={`0 0 ${W} ${H}`}>
      {[95, 97, 99].map((v) => (
        <g key={v}>
          <line x1={x0} x2={x1} y1={y(v)} y2={y(v)} stroke={v === 95 ? '#8a867e' : '#24241f'} strokeDasharray={v === 95 ? '8 8' : 'none'} strokeWidth="2" />
          <text x={x0 - 14} y={y(v) + 8} fill="#8a867e" fontSize="22" textAnchor="end">{v} %</text>
        </g>
      ))}
      <path d={d} fill="none" stroke="#d5a84b" strokeWidth="5" strokeLinejoin="round" strokeDasharray={largo} strokeDashoffset={largo * (1 - k)} />
      {p.map((r, i) => (avance(lt, 2.0 + (i / (p.length - 1)) * 3.2, 0.2) > 0
        ? <circle key={r.rondas} cx={x(i)} cy={y(r.senales)} r={i === p.length - 1 ? 11 : 7} fill="#d5a84b" opacity={avance(lt, 2.0 + (i / (p.length - 1)) * 3.2, 0.2)} />
        : null))}
      <text x={x(0)} y={y(p[0].senales) + 44} fill="#c9c6bd" fontSize="26" textAnchor="middle" opacity={avance(lt, 2.0, 0.4)}>{coma(p[0].senales, 1, l)} %</text>
      <text x={x(p.length - 1) + 22} y={y(fin.senales) + 10} fill="#fff" fontSize="38" fontWeight="600" opacity={avance(lt, 5.2, 0.4)}>{coma(fin.senales, 1, l)} %</text>
      <text x={x0} y={H - 12} fill="#8a867e" fontSize="22">{`${t.ronda} ${p[0].rondas}`}</text>
      <text x={x1} y={H - 12} fill="#8a867e" fontSize="22" textAnchor="end">{`${t.ronda} ${fin.rondas}`}</text>
    </svg>
  );
}

// La red de todas las skills: los roles entran uno tras otro alrededor del núcleo.
function Red({ lt, l }) {
  const filas = DATOS.red.filas;
  const W = 912, H = 820, cx = W / 2, cy = H / 2 + 10, R = 250;
  const roles = [...new Set(filas.map((f) => f[0]))];
  const ang = (s) => -Math.PI / 2 + (roles.indexOf(s) * 2 * Math.PI) / roles.length;
  const agentes = new Map(), skills = new Map();
  for (const [s, a, k] of filas) {
    if (!agentes.has(a)) agentes.set(a, s);
    const v = skills.get(k);
    if (v) v.n += 1; else skills.set(k, { rol: s, n: 1 });
  }
  const pa = new Map(), ps = new Map();
  for (const s of roles) {
    const a0 = ang(s), c = [cx + R * Math.cos(a0), cy + R * Math.sin(a0)];
    const A = [...agentes].filter(([, r]) => r === s).map(([a]) => a);
    const S = [...skills].filter(([, v]) => v.rol === s).map(([k]) => k);
    A.forEach((a, j) => { const t = a0 + Math.PI + (j - (A.length - 1) / 2) * 1.2; pa.set(a, [c[0] + 30 * Math.cos(t), c[1] + 30 * Math.sin(t)]); });
    const sp = Math.min(0.42, 2.6 / S.length);
    S.forEach((k, j) => { const t = a0 + (j - (S.length - 1) / 2) * sp; ps.set(k, [c[0] + 92 * Math.cos(t), c[1] + 92 * Math.sin(t)]); });
  }
  const visible = (s) => avance(lt, 1.0 + roles.indexOf(s) * 0.35, 0.5);
  return (
    <svg className="mt-red" viewBox={`0 0 ${W} ${H}`}>
      {[...pa].map(([a, [x, y]]) => <line key={`n-${a}`} x1={cx} y1={cy} x2={x} y2={y} stroke="#2b2b28" strokeWidth="2" opacity={visible(agentes.get(a))} />)}
      {filas.map(([s, a, k]) => {
        const comun = skills.get(k).n > 1, [x1, y1] = pa.get(a), [x2, y2] = ps.get(k);
        return <line key={`${a}-${k}`} x1={x1} y1={y1} x2={x2} y2={y2} stroke={comun ? '#d5a84b' : '#6b675f'} strokeWidth={comun ? 2.4 : 1.4} opacity={visible(s) * (comun ? 0.9 : 0.6)} />;
      })}
      {[...ps].map(([k, [x, y]]) => <circle key={k} cx={x} cy={y} r={skills.get(k).n > 1 ? 8 : 5} fill={skills.get(k).n > 1 ? '#d5a84b' : '#8a867e'} opacity={visible(skills.get(k).rol)} />)}
      {[...pa].map(([a, [x, y]]) => <circle key={a} cx={x} cy={y} r="8" fill="#fff" opacity={visible(agentes.get(a))} />)}
      {roles.map((s) => {
        const t = ang(s), x = cx + (R + 128) * Math.cos(t), y = cy + (R + 128) * Math.sin(t) + 9;
        return <text key={s} x={x} y={y} fill="#fff" fontSize="26" fontWeight="600" textAnchor="middle" opacity={visible(s)}>{s.toUpperCase()}</text>;
      })}
      <circle cx={cx} cy={cy} r="74" fill="#161614" stroke="#8a867e" strokeWidth="2" />
      <text x={cx} y={cy - 2} fill="#fff" fontSize="24" fontWeight="600" textAnchor="middle">{l === 'en' ? 'Core' : 'Núcleo'}</text>
      <text x={cx} y={cy + 28} fill="#d5a84b" fontSize="22" textAnchor="middle">+ Rostrum</text>
    </svg>
  );
}

function escenas(l) {
  const t = TEXTO[l];
  const agentes = FICHA.agentes;
  const senales = agentes.reduce((s, a) => s + a.senales.length, 0);
  const comandos = agentes.reduce((s, a) => s + a.comandos.length, 0);
  const filas = CRITERIO_NIVEL_C[EJ].portada.filas.map((x) => x[l]);
  const { paises, sectores } = dondeSeProbo(EJ);
  const orden = (c) => CRITERIO_PAISES.findIndex((p) => p.codigo === c);
  const lugares = [...paises].sort((x, y) => orden(x) - orden(y)).map((c) => CRITERIO_PAISES.find((p) => p.codigo === c)?.nombre[l] ?? c);
  const industrias = CRITERIO_SECTORES.filter((x) => sectores.includes(x.id)).map((x) => x.nombre[l]);
  const senal = agentes[0].senales[0][l];
  const c = DATOS.costo;
  const todos = ROSTRUM.familias.flatMap((f) => f.agentes);
  return [
    { dura: 6.5, oscuro: true, sinMarca: true, render: (lt) => (
      <div className="mt-gancho">
        <div className="mt-prompt" style={{ opacity: 1 - 0.65 * avance(lt, 2.2, 0.6) }}>{escribe(t.prompt, lt, 0.2, 52)}{cursor(t.prompt, lt, 0.2, 52)}</div>
        <h1 style={sube(lt, 2.4, 0.6)}>{t.gancho[0]}<br /><span>{t.gancho[1]}</span></h1>
        <p className="mt-sub" style={sube(lt, 3.4)}>{t.capas}</p>
        <div className="mt-capas">{Array.from({ length: 10 }, (_, k) => (
          <i key={k} style={{ transform: `scaleX(${avance(lt, 3.9 + k * 0.12, 0.4)})`, opacity: 0.35 + 0.065 * k }} />))}</div>
      </div>) },
    { dura: 5.5, oscuro: true, render: (lt) => (
      <div className="mt-pregunta">
        <Cabeza t={t} n={1} lt={lt} />
        <p className="q">{escribe(t.pregunta, lt, 0.5, 30)}{cursor(t.pregunta, lt, 0.5, 30)}</p>
        <p className="mt-sub" style={sube(lt, 2.6)}>{t.preguntaSub}</p>
        <div style={sube(lt, 3.2)}><span className="mt-ejemplo">{t.ejemplo}</span></div>
      </div>) },
    { dura: 6.5, oscuro: true, render: (lt) => (
      <div>
        <Cabeza t={t} n={2} lt={lt} />
        <div className="mt-bots">{agentes.map((a, k) => (
          <div key={a.id} style={sube(lt, 0.4 + k * 0.4)}>
            <div className="yt-bot"><Robot kind={a.id} vivo /></div>
            <p className="n">{a.nombre}</p><p className="r">{a.rol[l]}</p>
          </div>))}</div>
        <div className="mt-filas">{filas.map(([que, como], k) => (
          <div key={que} style={sube(lt, 1.5 + k * 0.35, 0.4)}><b>{que}</b><span>{como}</span></div>))}</div>
      </div>) },
    { dura: 6, oscuro: true, render: (lt) => (
      <div>
        <Cabeza t={t} n={3} lt={lt} />
        <p className="mt-sub" style={sube(lt, 0.3)}>{t.fuentesSub}</p>
        <div className="mt-fuentes">{FICHA.fuentes.map((f, k) => (
          <div key={f.id} className="mt-fuente" style={sube(lt, 0.8 + k * 0.3, 0.4)}><b>{f.id}</b><span>{f.fuente}</span></div>))}</div>
      </div>) },
    { dura: 6, oscuro: true, render: (lt) => {
      const sk = DATOS.ejemplo.skills;
      const usos = Object.values(sk).flat().reduce((m, k) => ({ ...m, [k]: (m[k] ?? 0) + 1 }), {});
      return (
        <div>
          <Cabeza t={t} n={4} lt={lt} />
          <p className="mt-sub" style={sube(lt, 0.3)}>{t.skillsSub}</p>
          <div className="mt-skills">{agentes.map((a, k) => (
            <div key={a.id} className="mt-agente" style={sube(lt, 0.7 + k * 0.5)}>
              <div><div className="yt-bot"><Robot kind={a.id} vivo /></div><p className="n">{a.nombre}</p></div>
              <div className="mt-chips">{(sk[a.id] ?? []).map((s, j) => (
                <span key={s} className={`mt-chip ${usos[s] > 1 ? 'comun' : ''}`} style={sube(lt, 1.2 + k * 0.5 + j * 0.25, 0.35)}>{s}</span>))}</div>
            </div>))}</div>
        </div>);
    } },
    { dura: 7, oscuro: true, render: (lt) => (
      <div>
        <Cabeza t={t} n={5} lt={lt} />
        <div className="mt-dos">
          <div className="mt-caja" style={sube(lt, 0.4)}>
            <h3>{t.llm}</h3>
            <div className="mt-doc">{[92, 78, 88, 64, 84, 70, 90].map((w, k) => (
              <i key={k} className={k === 3 && lt > 1.6 ? 'cita' : ''} style={{ width: `${w}%` }} />))}</div>
            <p className="mt-cita" style={sube(lt, 2.0)}>{t.cita}</p>
          </div>
          <div className="mt-caja" style={sube(lt, 1.0)}>
            <h3>{t.codigo}</h3>
            <pre className="mt-regla" style={{ margin: 0, opacity: avance(lt, 2.6, 0.4) }}>{t.regla}</pre>
            <div className="mt-senal" style={sube(lt, 3.6)}><b>{t.senal}</b>{senal}</div>
          </div>
        </div>
        <p className="mt-sub" style={sube(lt, 4.6)}>{t.reglas(senales)}</p>
      </div>) },
    { dura: 5.5, oscuro: true, render: (lt) => (
      <div>
        <Cabeza t={t} n={6} lt={lt} />
        <div className="mt-linea">{t.pasos.map(([n, d], k) => (
          <div key={n} className="mt-paso" style={sube(lt, 0.5 + k * 0.45)}><span className="c">{k + 1}</span><div><b>{n}</b><span>{d}</span></div></div>))}</div>
        <p className="mt-sub" style={sube(lt, 2.6)}>{t.comandos(comandos)}</p>
      </div>) },
    { dura: 8, oscuro: true, render: (lt) => (
      <div>
        <Cabeza t={t} n={7} lt={lt} />
        <div className="mt-candados">{t.candados.map((x, k) => <div key={x} style={sube(lt, 0.4 + k * 0.4)}>{x}</div>)}</div>
        <div style={{ opacity: avance(lt, 1.7, 0.4) }}><Curva lt={lt} l={l} t={t} /></div>
        <p className="mt-nota" style={sube(lt, 2.0)}>{t.piso}</p>
      </div>) },
    { dura: 6, oscuro: true, render: (lt) => {
      const [a, de] = t.defectos(DATOS.defectos.agente, DATOS.defectos.total);
      return (
        <div className="mt-pregunta">
          <p className="mt-k" style={sube(lt, 0.05)}>{t.ensena}</p>
          <p className="mt-grande" style={sube(lt, 0.5, 0.6)}>{a}<small>{de}</small></p>
          <p className="mt-sub" style={sube(lt, 1.4)}>{t.defectosSub}</p>
        </div>);
    } },
    { dura: 7, oscuro: true, render: (lt) => (
      <div>
        <Cabeza t={t} n={8} lt={lt} />
        <div className="mt-cuentas" style={sube(lt, 0.4)}>
          <div><p className="v">{Math.round(lugares.length * avance(lt, 0.6, 1))}</p><p className="k">{uno(lugares.length, t.paises)}</p></div>
          <div><p className="v">{Math.round(industrias.length * avance(lt, 0.9, 1))}</p><p className="k">{uno(industrias.length, t.industrias)}</p></div>
        </div>
        <p className="mt-lista" style={sube(lt, 1.6)}><b>{lugares.join(' · ')}</b></p>
        <p className="mt-lista" style={sube(lt, 2.2)}>{industrias.join(' · ')}</p>
        <p className="mt-sub" style={sube(lt, 3.2)}>{t.exporta}</p>
      </div>) },
    { dura: 6.5, oscuro: true, render: (lt) => {
      const ancho = (v) => `${(v / c.reloj_antes) * 100}%`;
      return (
        <div>
          <Cabeza t={t} n={9} lt={lt} />
          <p className="mt-grande" style={{ ...sube(lt, 0.4, 0.6), fontSize: 190 }}>{coma(c.consulta_usd, 2, l)}</p>
          <p className="mt-sub" style={sube(lt, 0.9)}>{t.consulta}. {t.segundos(c.consulta_s)}</p>
          <p className="mt-k" style={{ ...sube(lt, 1.8), marginTop: 70 }}>{t.reloj}</p>
          <div className="mt-barra" style={sube(lt, 2.2)}><span>{t.antes}</span>
            <div style={{ width: ancho(c.reloj_antes * avance(lt, 2.3, 0.8)), background: '#6b675f', color: '#fff' }}>{`${Math.round(c.reloj_antes / 1000)} ${t.tokens}`}</div></div>
          <div className="mt-barra" style={sube(lt, 2.8)}><span>{t.ahora}</span>
            <div style={{ width: `max(${ancho(c.reloj_ahora * avance(lt, 2.9, 0.8))}, 330px)`, background: '#d5a84b' }}>{`${Math.round(c.reloj_ahora / 1000)} ${t.tokens} · −${Math.round(100 * (1 - c.reloj_ahora / c.reloj_antes))} %`}</div></div>
        </div>);
    } },
    { dura: 8, oscuro: true, render: (lt) => (
      <div>
        <Cabeza t={t} n={10} lt={lt} />
        <p className="mt-sub" style={{ ...sube(lt, 0.3), marginTop: 18 }}>{t.red(DATOS.red.agentes, DATOS.red.skills, DATOS.red.roles)}</p>
        <Red lt={lt} l={l} />
        <p className="mt-nota" style={{ ...sube(lt, 5.4), marginTop: 0 }}>{t.redSub}</p>
      </div>) },
    { dura: 7, oscuro: true, render: (lt) => (
      <div>
        <p className="mt-h" style={sube(lt, 0.1)}>{t.repite}</p>
        <div className="mt-equipo">{todos.map((a, k) => (
          <div key={a.id} style={sube(lt, 0.6 + k * 0.08, 0.35)}><div className="yt-bot"><Robot kind={a.id} vivo /></div><p>{a.nombre}</p></div>))}</div>
        <p className="mt-sub" style={sube(lt, 3.4)}>{t.repiteSub(DATOS.ejemplo.dias, lugares.length, industrias.length)}</p>
      </div>) },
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
