import React from 'react';
import './youtube.css';
import './hoja.css';
import './metodo.css';
import './practicas.css';
import { avance, montar, sube } from './tiempo';
import { CriterioLogo } from './portal/CriterioLogo';

/* «Cómo se construye un agente en 2026»: vertical 4:5, 1080×1350, para LinkedIn. Las prácticas para
   construir un agente que se desprenden del 2026 Agentic Coding Trends Report de Anthropic, en palabras
   propias y con la fuente en pantalla. Es un video educativo: Criterio y el autor aparecen solo en la
   firma. Las cifras son las del informe (60 %, 0 a 20 %, 27 %), con su fuente. */

const FUENTE = 'Anthropic · 2026 Agentic Coding Trends Report';

const TEXTO = {
  es: {
    usan: 'del trabajo de los desarrolladores ya se hace con IA.',
    delegan: 'de las tareas se le pueden delegar por completo.',
    gancho: 'Un buen agente no reemplaza a la persona. Se construye para trabajar con ella.',
    como: 'Así se construye, paso a paso.',
    paso: (n) => `Paso ${n} de 9`,
    pasos: [
      ['Define el problema que vale la pena', 'La persona decide qué resolver. El agente hace el trabajo táctico.'],
      ['Divide y especializa', 'Un orquestador reparte la tarea entre agentes especializados, cada uno con su propio contexto, y junta los resultados.'],
      ['Diseña para el trabajo largo', 'Un plan, puntos de control y un estado que sobrevive a muchas sesiones. Si algo falla, se recupera y sigue.'],
      ['Enséñale a pedir ayuda', 'Que marque lo que no sabe y suba a la persona las decisiones con impacto en el negocio.'],
      ['Revisión a escala; la persona, en lo que importa', 'Otros agentes revisan todo lo producido. A la persona llega lo nuevo, lo límite y lo estratégico.'],
      ['Delega lo verificable', 'Lo que se puede comprobar fácil se delega. El diseño y el criterio se quedan con la persona.'],
      ['Seguridad desde el diseño', 'La misma capacidad sirve a quien defiende y a quien ataca. La seguridad entra desde el primer día, no al final.'],
      ['En manos del experto', 'Legal, ventas y operaciones construyen sus propias soluciones, sin esperar un ticket.'],
      ['Mide lo que antes no se hacía', 'La ganancia está más en el volumen que en la velocidad: trabajo que antes no se hacía.'],
    ],
    persona: 'La persona', agente: 'El agente',
    personaQ: 'Qué problema vale la pena resolver', agenteQ: 'Escribir, probar, documentar',
    solo: 'Un agente, en secuencia', equipo: 'Un orquestador y su equipo',
    contexto: 'su contexto', sintesis: 'Resultado integrado', orquestador: 'Orquestador', especialista: 'Especialista',
    dias: ['Día 1', 'Día 2', 'Día 3', 'Día 4', 'Día 5'], control: 'Punto de control', falla: 'Falla', sigue: 'Se recupera',
    incierto: 'Lo marca como incierto', impacto: 'Decisión con impacto', sube: 'La decide la persona',
    embudo: [['Todo lo que producen los agentes', 100], ['Revisado por otros agentes', 74], ['Lo que llega a la persona', 50]],
    delega: 'Se delega', queda: 'Se queda con la persona',
    delegaL: ['Fácil de verificar', 'Bien definido', 'Repetitivo'], quedaL: ['El diseño', 'El contexto de la organización', 'El criterio'],
    capas: ['Seguridad', 'Datos', 'Agentes', 'Producto'], tarde: 'Agregada al final',
    expertos: [['Legal', 'Revisa contratos y contenidos'], ['Ventas', 'Arma su propio flujo'], ['Operaciones', 'Automatiza su proceso']],
    menos: 'Menos tiempo por tarea', mas: 'Mucho más volumen',
    noHabria: 'del trabajo asistido con IA son tareas que no se habrían hecho.',
    prioridades: 'Las cuatro prioridades',
    prioridadesL: ['Coordinar varios agentes', 'Escalar la supervisión humana con revisión automática', 'Llevar los agentes a los expertos de cada área', 'La seguridad, desde el diseño'],
    cierre: ['El objetivo no es sacar a la persona del ciclo.', 'Es que su criterio cuente donde importa.'],
    fuente: `Fuente: ${FUENTE}.`,
    url: 'josenanez.com',
  },
  en: {
    usan: 'of developers’ work already involves AI.',
    delegan: 'of tasks can be fully delegated to it.',
    gancho: 'A good agent does not replace the person. It is built to work with them.',
    como: 'This is how it is built, step by step.',
    paso: (n) => `Step ${n} of 9`,
    pasos: [
      ['Define the problem worth solving', 'The person decides what to solve. The agent does the tactical work.'],
      ['Split and specialise', 'An orchestrator divides the task among specialised agents, each with its own context, and brings the results together.'],
      ['Design for long-running work', 'A plan, checkpoints and a state that survives many sessions. When something fails, it recovers and carries on.'],
      ['Teach it to ask for help', 'It flags what it does not know and escalates decisions with business impact to the person.'],
      ['Review at scale; the person on what matters', 'Other agents review everything produced. The person gets what is new, borderline or strategic.'],
      ['Delegate what can be verified', 'What is easy to check gets delegated. Design and judgement stay with the person.'],
      ['Security by design', 'The same capability serves defenders and attackers. Security goes in on day one, not at the end.'],
      ['In the expert’s hands', 'Legal, sales and operations build their own solutions, without waiting for a ticket.'],
      ['Measure what was never done before', 'The gain is more in volume than in speed: work that used to go undone.'],
    ],
    persona: 'The person', agente: 'The agent',
    personaQ: 'Which problem is worth solving', agenteQ: 'Writing, testing, documenting',
    solo: 'One agent, in sequence', equipo: 'An orchestrator and its team',
    contexto: 'its context', sintesis: 'Integrated result', orquestador: 'Orchestrator', especialista: 'Specialist',
    dias: ['Day 1', 'Day 2', 'Day 3', 'Day 4', 'Day 5'], control: 'Checkpoint', falla: 'Failure', sigue: 'Recovers',
    incierto: 'Flags it as uncertain', impacto: 'Decision with impact', sube: 'The person decides',
    embudo: [['Everything the agents produce', 100], ['Reviewed by other agents', 74], ['What reaches the person', 50]],
    delega: 'Delegated', queda: 'Stays with the person',
    delegaL: ['Easy to verify', 'Well defined', 'Repetitive'], quedaL: ['Design', 'Organisational context', 'Judgement'],
    capas: ['Security', 'Data', 'Agents', 'Product'], tarde: 'Bolted on at the end',
    expertos: [['Legal', 'Reviews contracts and content'], ['Sales', 'Builds its own workflow'], ['Operations', 'Automates its process']],
    menos: 'Less time per task', mas: 'Much more output',
    noHabria: 'of AI-assisted work is tasks that would not have been done otherwise.',
    prioridades: 'The four priorities',
    prioridadesL: ['Coordinate multiple agents', 'Scale human oversight with automated review', 'Bring agents to every area’s experts', 'Security, by design'],
    cierre: ['The goal is not to take the person out of the loop.', 'It is to make their judgement count where it matters.'],
    fuente: `Source: ${FUENTE}.`,
    url: 'josenanez.com',
  },
};

function Paso({ t, n, lt, children }) {
  const [titulo, expl] = t.pasos[n - 1];
  return (
    <div className="pc-paso">
      <div className="pc-barra" style={sube(lt, 0.05, 0.3)}>{Array.from({ length: 9 }, (_, k) => <i key={k} className={k < n ? 'on' : ''} />)}</div>
      <p className="mt-k" style={{ ...sube(lt, 0.1), marginTop: 34 }}>{t.paso(n)}</p>
      <p className="pr-titulo" style={{ ...sube(lt, 0.2), marginTop: 18 }}>{titulo}</p>
      <p className="pr-expl" style={sube(lt, 0.5)}>{expl}</p>
      <div className="pc-dibujo">{children}</div>
      <p className="pc-fuente" style={{ opacity: avance(lt, 1.0, 0.4) }}>{t.fuente}</p>
    </div>
  );
}

const caja = (lt, d) => sube(lt, d, 0.4);

function escenas(l) {
  const t = TEXTO[l];
  return [
    { dura: 9, oscuro: true, sinMarca: true, render: (lt) => (
      <div className="mt-gancho">
        <p className="pc-cifra" style={sube(lt, 0.2, 0.5)}>{`${Math.round(60 * avance(lt, 0.3, 1.2))} %`}</p>
        <p className="mt-sub" style={{ ...sube(lt, 0.6), marginTop: 6 }}>{t.usan}</p>
        <p className="pc-cifra oro" style={{ ...sube(lt, 2.0, 0.5), marginTop: 50 }}>{l === 'en' ? '0–20%' : '0–20 %'}</p>
        <p className="mt-sub" style={{ ...sube(lt, 2.3), marginTop: 6 }}>{t.delegan}</p>
        <p className="pc-gancho" style={sube(lt, 4.0, 0.6)}>{t.gancho}</p>
        <p className="mt-nota" style={sube(lt, 5.4)}>{t.como}</p>
        <p className="pc-fuente" style={{ opacity: avance(lt, 1.0, 0.4), position: 'static', marginTop: 40 }}>{t.fuente}</p>
      </div>) },
    { dura: 7, oscuro: true, render: (lt) => (
      <Paso t={t} n={1} lt={lt}>
        <div className="pc-fila" style={caja(lt, 1.0)}><b>{t.persona}</b><span>{t.personaQ}</span></div>
        <div className="pc-flecha" style={{ opacity: avance(lt, 1.5, 0.3) }}>↓</div>
        <div className="pc-fila gris" style={caja(lt, 1.8)}><b>{t.agente}</b><span>{t.agenteQ}</span></div>
      </Paso>) },
    { dura: 8.5, oscuro: true, render: (lt) => (
      <Paso t={t} n={2} lt={lt}>
        <div className="pc-dos">
          <div style={caja(lt, 1.0)}>
            <p className="pc-et">{t.solo}</p>
            <div className="pc-ventana">{[1, 2, 3, 4].map((k) => <i key={k} style={{ opacity: avance(lt, 1.2 + k * 0.25, 0.2) }} />)}</div>
          </div>
          <div style={caja(lt, 2.2)}>
            <p className="pc-et">{t.equipo}</p>
            <div className="pc-nodo oro">{t.orquestador}</div>
            <div className="pc-hijos">{[1, 2, 3].map((k) => (
              <div key={k} className="pc-nodo" style={{ opacity: avance(lt, 2.6 + k * 0.3, 0.3) }}>{t.especialista}<small>{t.contexto}</small></div>))}</div>
            <div className="pc-nodo blanco" style={{ opacity: avance(lt, 3.8, 0.3) }}>{t.sintesis}</div>
          </div>
        </div>
      </Paso>) },
    { dura: 8, oscuro: true, render: (lt) => (
      <Paso t={t} n={3} lt={lt}>
        <div className="pc-linea">
          <div className="pc-riel" style={{ transform: `scaleX(${avance(lt, 1.0, 2.6)})` }} />
          {t.dias.map((d, k) => (
            <div key={d} className="pc-hito" style={{ left: `${k * 20.5 + 1}%`, opacity: avance(lt, 1.1 + k * 0.5, 0.3) }}>
              <i className={k === 2 ? 'falla' : ''} /><b>{d}</b><span>{k === 2 ? t.falla : t.control}</span>
            </div>))}
          <p className="pc-sigue" style={{ ...sube(lt, 2.9), left: '38%' }}>↺ {t.sigue}</p>
        </div>
      </Paso>) },
    { dura: 7.5, oscuro: true, render: (lt) => (
      <Paso t={t} n={4} lt={lt}>
        <div className="pc-fila gris" style={caja(lt, 1.0)}><b>{t.agente}</b><span>{t.incierto}</span></div>
        <div className="pc-fila alerta" style={caja(lt, 1.8)}><b>!</b><span>{t.impacto}</span></div>
        <div className="pc-flecha" style={{ opacity: avance(lt, 2.4, 0.3) }}>↑</div>
        <div className="pc-fila" style={caja(lt, 2.7)}><b>{t.persona}</b><span>{t.sube}</span></div>
      </Paso>) },
    { dura: 7.5, oscuro: true, render: (lt) => (
      <Paso t={t} n={5} lt={lt}>
        {t.embudo.map(([e, w], k) => (
          <div key={e} className={`pc-embudo ${k === 2 ? 'oro' : ''}`} style={{ width: `${w}%`, ...caja(lt, 1.0 + k * 0.6) }}>{e}</div>))}
      </Paso>) },
    { dura: 7.5, oscuro: true, render: (lt) => (
      <Paso t={t} n={6} lt={lt}>
        <div className="pc-dos">
          <div style={caja(lt, 1.0)}><p className="pc-et">{t.delega}</p>{t.delegaL.map((x, k) => <p key={x} className="pc-item" style={caja(lt, 1.3 + k * 0.25)}>{x}</p>)}</div>
          <div style={caja(lt, 2.0)}><p className="pc-et oro">{t.queda}</p>{t.quedaL.map((x, k) => <p key={x} className="pc-item oro" style={caja(lt, 2.3 + k * 0.25)}>{x}</p>)}</div>
        </div>
      </Paso>) },
    { dura: 7.5, oscuro: true, render: (lt) => (
      <Paso t={t} n={7} lt={lt}>
        <div className="pc-dos">
          <div>{[...t.capas].reverse().map((c, k) => (
            <div key={c} className={`pc-capa ${c === t.capas[0] ? 'oro' : ''}`} style={caja(lt, 1.0 + k * 0.3)}>{c}</div>))}</div>
          <div style={{ opacity: 0.55 * avance(lt, 2.6, 0.4) }}>
            <p className="pc-et">{t.tarde}</p>
            {t.capas.slice(1).reverse().map((c) => <div key={c} className="pc-capa">{c}</div>)}
            <div className="pc-capa tachada">{t.capas[0]}</div>
          </div>
        </div>
      </Paso>) },
    { dura: 7, oscuro: true, render: (lt) => (
      <Paso t={t} n={8} lt={lt}>
        {t.expertos.map(([r, d], k) => (
          <div key={r} className="pc-fila" style={caja(lt, 1.0 + k * 0.4)}><b>{r}</b><span>{d}</span></div>))}
      </Paso>) },
    { dura: 8, oscuro: true, render: (lt) => (
      <Paso t={t} n={9} lt={lt}>
        <div className="pc-barras">
          <div><i style={{ height: `${120 * avance(lt, 1.0, 0.8)}px` }} /><span>{t.menos}</span></div>
          <div><i className="oro" style={{ height: `${330 * avance(lt, 1.5, 1.0)}px` }} /><span>{t.mas}</span></div>
        </div>
        <p className="pc-cifra oro" style={{ ...sube(lt, 2.8, 0.5), marginTop: 30, fontSize: 120 }}>{l === 'en' ? '27%' : '27 %'}</p>
        <p className="mt-sub" style={{ ...sube(lt, 3.1), marginTop: 6 }}>{t.noHabria}</p>
      </Paso>) },
    { dura: 8.5, oscuro: true, render: (lt) => (
      <div>
        <p className="mt-k" style={sube(lt, 0.1)}>{t.prioridades}</p>
        <div className="pc-prioridades">{t.prioridadesL.map((x, k) => (
          <div key={x} style={caja(lt, 0.5 + k * 0.4)}><b>{k + 1}</b><span>{x}</span></div>))}</div>
        <p className="pc-gancho" style={{ ...sube(lt, 2.6, 0.6), marginTop: 70 }}>{t.cierre[0]} <span>{t.cierre[1]}</span></p>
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
