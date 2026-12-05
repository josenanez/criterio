import React from 'react';
import './youtube.css';
import './hoja.css';
import './metodo.css';
import './practicas.css';
import './ciclo.css';
import { avance, escribe, cursor, montar, sube } from './tiempo';
import { CriterioLogo } from './portal/CriterioLogo';

/* «Cómo se construye un agente, archivo por archivo»: vertical 4:5, 1080×1350, para LinkedIn. Las prácticas
   técnicas de The AI-Native SDLC Playbook de Anthropic: las seis etapas del ciclo y, en cada una, la
   capacidad del agente con el archivo que la hace posible. Los ejemplos de archivo son propios (un caso
   bancario), no copiados del documento; la fuente va en pantalla y Criterio solo en la firma. */

const FUENTE = 'Anthropic · The AI-Native SDLC Playbook';
// Con `?formato=16x9`, el mismo video en horizontal, 1920×1080, para YouTube: el texto a la izquierda y el archivo a la derecha.
const ANCHO = new URLSearchParams(location.search).get('formato') === '16x9';
if (ANCHO) document.documentElement.classList.add('ancho');
const ETAPAS = { es: ['Planear', 'Diseñar', 'Construir', 'Probar', 'Desplegar', 'Mantener'], en: ['Plan', 'Design', 'Build', 'Test', 'Deploy', 'Maintain'] };

const k = (t) => ({ t, c: 'k' });
const h = (t) => ({ t, c: 'hl' });
const p = (t) => ({ t, c: 'p' });

/* Cada paso: etapa, capacidad, título, explicación, archivo(s) y la regla que deja. */
const PASOS = {
  es: [
    { e: 0, cap: 'Intención', titulo: 'La idea queda escrita, no en una reunión', expl: 'Quien tiene la idea la conversa con el agente y el resultado se guarda en git. El dueño del producto lo aprueba.',
      paneles: [['intent/estado-credito/intent.md', [k('# Intención: estado de la solicitud de crédito'), p('Autor: M. Rojas (operaciones) · Estado: borrador'), k('## Problema'), 'Los clientes llaman para saber cómo va su crédito.', k('## Resultado esperado'), 'Ver estado, siguiente paso y fecha en la app.', k('## Restricciones'), h('Sin datos personales nuevos en la sesión.'), k('## Preguntas abiertas'), '¿Los asesores externos también lo ven?']]],
      regla: 'Legible para la persona y procesable por el agente.' },
    { e: 1, cap: 'Conocimiento de la organización', titulo: 'Requisitos y diseño en una sola sesión', expl: 'El agente toma el intent.md aprobado y escribe la especificación aplicando las skills de marca, seguridad y cumplimiento.',
      paneles: [['intent/estado-credito/spec.md', [k('# Especificación (desde intent.md)'), p('Skills: marca · seguridad · cumplimiento'), k('## Requisitos'), '1. GET /solicitudes/{id}/estado', '2. Panel en la app con estado y fecha', k('## Diseño'), 'Reusa la autenticación actual; sin PII nueva', k('## Áreas de preocupación'), h('! Cumplimiento exige guardar 5 años;'), h('  UX propone borrar el historial a 90 días')]]],
      regla: 'La política se aplica al escribir, no semanas después en una revisión.' },
    { e: 2, cap: 'Plan antes de código', titulo: 'Nada se implementa sin un plan aprobado', expl: 'En plan mode el agente recorre el código sin cambiar nada. Propone el plan, la persona lo corrige y se guarda.',
      paneles: [['intent/estado-credito/plan.md', [k('# Plan (desde spec.md)'), k('## Archivos que cambian'), 'api/rutas/estado.py · app/EstadoPanel.tsx', 'api/pruebas/test_estado.py', k('## Orden'), '1. Endpoint  2. Panel  3. Navegación', k('## Riesgos'), h('El core admite 50 consultas/s: usar caché'), k('## Prueba'), 'test_estado.py cubre los cuatro estados']]],
      regla: 'El agente no edita un archivo hasta que la persona acepta el plan.' },
    { e: 2, cap: 'Memoria', titulo: 'Lo que sabe el equipo, en un archivo', expl: 'Lo que necesitaría alguien nuevo el primer día: comandos, convenciones y los errores que más se repiten.',
      paneles: [['CLAUDE.md', [k('# Servicio de créditos'), k('## Comandos'), '- Probar: make test   - Estilo: make lint', k('## Convenciones'), h('- El dinero es Decimal, nunca float.'), '- Cada endpoint lleva prueba de integración.', k('## Lo que el agente hace mal'), '- No subir versiones de dependencias.', '- El paquete v1/ está congelado; se cambia v2/.']]],
      regla: 'Si se equivoca dos veces en lo mismo, la corrección va aquí. Menos de una página.' },
    { e: 2, cap: 'Conocimiento', titulo: 'Las políticas, como skills', expl: 'Una carpeta con un SKILL.md: cuándo se activa y qué hacer. La firma quien es dueño de la política.',
      paneles: [['.claude/skills/api-segura/SKILL.md', [p('---'), h('name: api-segura'), 'description: Estándar de seguridad de APIs.', '  Úsala al crear o cambiar un endpoint externo.', p('---'), '1. Todo endpoint exige el token del gateway.', '2. Valida el cuerpo contra el esquema.', '3. Cada cambio de estado deja un evento de auditoría.', h('4. Los campos pii nunca van a los logs.')]]],
      regla: 'La skill aconseja: hace raras las violaciones. El hook las hace casi imposibles.' },
    { e: 2, cap: 'Límites', titulo: 'Los hooks: controles que obligan', expl: 'Un script corre antes de cada acción del agente y decide si la permite, la bloquea o pide aprobación.',
      paneles: [['.claude/settings.json', [k('"PreToolUse": [{ "matcher": "Edit|Write",'), '  "hooks": [{ "type": "command",', '    "command": ".claude/hooks/protegidos.sh" }]'], ],
        ['.claude/hooks/protegidos.sh', ['ruta=$(jq -r .tool_input.file_path)', 'if [[ $ruta == */v1/* ]]; then', '  echo "v1 está congelado: cambia en v2/" >&2', h('  exit 2   # bloquea; el motivo llega al agente'), 'fi']]],
      regla: 'Rápidos y sobre el archivo que cambió. Lo pesado va al commit o al PR.' },
    { e: 2, cap: 'Equipo', titulo: 'Subagentes y sesiones en paralelo', expl: 'Un subagente tiene su propio contexto y sus propias herramientas. Cada sesión en paralelo trabaja en su propio worktree.',
      paneles: [['.claude/agents/verificador.md', [p('---'), h('name: verificador'), 'description: Ejecuta la app y comprueba el cambio', h('tools: Bash, Read'), p('---'), 'Arranca con make run. Prueba el cambio y los dos', 'flujos vecinos. Reporta lo que no coincida con', 'plan.md. No corrijas nada.']],
        ['terminal', [p('$ claude --worktree estado-credito'), p('$ claude --worktree limite-consultas')]]],
      regla: 'Dos o tres sesiones para empezar. El límite es cuánto alcanza a revisar una persona.' },
    { e: 3, cap: 'Verificación', titulo: 'Que el agente compruebe su propio trabajo', expl: 'Pruebas, build o una captura de pantalla: el agente repite hasta que pasa, antes de que una persona lo vea.',
      paneles: [['CLAUDE.md', [k('## Verifica tu trabajo'), '- make build  (debe terminar en "Build OK")', '- make test   (todo en verde)', '- make lint   (cero advertencias)', 'Córrelos antes de decir que terminaste', 'y pega la salida.', h('Si una prueba falla, arregla el código,'), h('no la prueba.')]]],
      regla: 'Para un error, primero la prueba que falla. Un hook impide editar las pruebas durante el arreglo.' },
    { e: 3, cap: 'Regresión', titulo: 'Evals en CI para la configuración del agente', expl: 'Si cambia CLAUDE.md, una skill o un hook, se corren otra vez tareas reales para confirmar que el agente sigue cumpliendo.',
      paneles: [['.github/workflows/evals.yml', ['on:', h("  pull_request: { paths: ['CLAUDE.md', '.claude/**'] }"), "  schedule: [{ cron: '0 2 * * *' }]", p('...'), 'for e in evals/*.json; do', h('  claude -p "$(jq -r .prompt $e)" \\'), '    --allowedTools "Read,Edit,Bash(make test)" \\', '    --output-format json > r.json', '  ./evals/revisar.sh "$e" r.json', 'done']]],
      regla: 'De 20 a 50 tareas reales para empezar. Cada incidente en producción se vuelve un eval.' },
    { e: 4, cap: 'Revisión', titulo: 'El agente revisa y es revisado', expl: 'Cada PR pasa por las mismas revisiones, con hallazgos por severidad. La persona juzga la intención y el riesgo.',
      paneles: [['REVIEW.md', [k('# Instrucciones de revisión'), k('## Pasadas'), '- Errores: lógica, casos borde, regresiones', '- Seguridad: inyección, autenticación, PII en logs', h('- Cumplimiento: coincide con spec.md y plan.md'), k('## Qué es Importante'), 'Lo que rompe, filtra datos o viola una política.', k('## Detalles menores'), 'Máximo cinco por revisión; el resto, contados.']]],
      regla: 'El agente que escribió el código no puede aprobarlo. Aprueba una persona.' },
    { e: 4, cap: 'Gobierno', titulo: 'Reglas que nadie puede desactivar', expl: 'TI instala la configuración administrada. Ningún ingeniero, archivo ni comando puede ampliar los permisos.',
      paneles: [['managed-settings.json', [k('"permissions": {'), h('  "deny": ["Read(.env*)", "Read(./secrets/**)",'), h('           "Bash(curl *)"],'), '  "allow": ["Bash(git *)", "Bash(make test)"] },', k('"sandbox": { "enabled": true, "failIfUnavailable": true,'), '  "network": { "allowedDomains": ["git.banco.co"] } },', '"allowManagedHooksOnly": true,', '"allowManagedMcpServersOnly": true']]],
      tiers: [['Desarrollo', 'Despliega solo'], ['Pruebas', 'Intermedio'], ['Producción', 'Prepara; autoriza una persona']],
      regla: 'El agente actúa hasta la puerta de producción y no la cruza.' },
    { e: 5, cap: 'Autonomía', titulo: 'El ciclo se cierra solo', expl: 'Un script vigila una métrica. Si sale de su banda, invoca al agente, y el nivel define qué puede hacer.',
      paneles: [['bands.yaml', ['metric: tasa_de_fallas_ci', 'baseline: rolling_30d', 'rules: western_electric', 'tiers:', '  1sigma: { action: log }', '  2sigma: { action: diagnose, tools: "Read,Grep" }', h('  3sigma: { action: propose,'), h('           routes: [pull_request, runbook:rollback] }')]]],
      regla: 'La detección es código, sin modelo. Lo que encuentra vuelve al ciclo como un nuevo intent.md.' },
  ],
  en: [
    { e: 0, cap: 'Intent', titulo: 'The idea gets written down, not lost in a meeting', expl: 'Whoever has the idea works it through with the agent and the result is committed to git. The product owner approves it.',
      paneles: [['intent/loan-status/intent.md', [k('# Intent: loan application status'), p('Author: M. Rojas (operations) · Status: draft'), k('## Problem'), 'Customers call to ask how their loan is going.', k('## Proposed outcome'), 'See status, next step and date in the app.', k('## Constraints'), h('No new personal data in the session.'), k('## Open questions'), 'Do external advisers see it too?']]],
      regla: 'Readable by the person and actionable by the agent.' },
    { e: 1, cap: 'Organisational knowledge', titulo: 'Requirements and design in one session', expl: 'The agent takes the approved intent.md and writes the spec, applying the brand, security and compliance skills.',
      paneles: [['intent/loan-status/spec.md', [k('# Spec (from intent.md)'), p('Skills: brand · security · compliance'), k('## Requirements'), '1. GET /applications/{id}/status', '2. In-app panel with status and date', k('## Design'), 'Reuses current auth; no new PII', k('## Areas of concern'), h('! Compliance requires 5-year retention;'), h('  UX proposes deleting history after 90 days')]]],
      regla: 'Policy is applied while writing, not weeks later in a review.' },
    { e: 2, cap: 'Plan before code', titulo: 'Nothing is built without an approved plan', expl: 'In plan mode the agent explores the code without changing anything. It proposes the plan, the person corrects it and it is committed.',
      paneles: [['intent/loan-status/plan.md', [k('# Plan (from spec.md)'), k('## Files that change'), 'api/routes/status.py · app/StatusPanel.tsx', 'api/tests/test_status.py', k('## Order'), '1. Endpoint  2. Panel  3. Navigation', k('## Risks'), h('Core allows 50 requests/s: use a cache'), k('## Proof'), 'test_status.py covers the four states']]],
      regla: 'The agent edits no file until the person accepts the plan.' },
    { e: 2, cap: 'Memory', titulo: 'What the team knows, in one file', expl: 'What a new joiner would need on day one: commands, conventions and the mistakes that keep coming back.',
      paneles: [['CLAUDE.md', [k('# Loans service'), k('## Commands'), '- Test: make test   - Style: make lint', k('## Conventions'), h('- Money is Decimal, never float.'), '- Every endpoint gets an integration test.', k('## What the agent gets wrong'), '- Do not bump dependency versions.', '- Package v1/ is frozen; change v2/.']]],
      regla: 'Make the same mistake twice and the fix goes here. Under one page.' },
    { e: 2, cap: 'Knowledge', titulo: 'Policies, as skills', expl: 'A folder with a SKILL.md: when it triggers and what to do. The policy owner signs it off.',
      paneles: [['.claude/skills/secure-api/SKILL.md', [p('---'), h('name: secure-api'), 'description: API security standard.', '  Use when creating or changing an external endpoint.', p('---'), '1. Every endpoint requires the gateway token.', '2. Validate the body against the schema.', '3. Every state change emits an audit event.', h('4. Fields tagged pii never reach the logs.')]]],
      regla: 'A skill advises: it makes violations rare. A hook makes them close to impossible.' },
    { e: 2, cap: 'Limits', titulo: 'Hooks: controls that enforce', expl: 'A script runs before each agent action and decides whether to allow it, block it or ask for approval.',
      paneles: [['.claude/settings.json', [k('"PreToolUse": [{ "matcher": "Edit|Write",'), '  "hooks": [{ "type": "command",', '    "command": ".claude/hooks/protected.sh" }]']],
        ['.claude/hooks/protected.sh', ['path=$(jq -r .tool_input.file_path)', 'if [[ $path == */v1/* ]]; then', '  echo "v1 is frozen: change v2/" >&2', h('  exit 2   # blocks; the reason goes to the agent'), 'fi']]],
      regla: 'Fast and scoped to the file that changed. Heavy checks belong at the commit or PR.' },
    { e: 2, cap: 'Team', titulo: 'Subagents and parallel sessions', expl: 'A subagent has its own context and its own tools. Each parallel session works in its own worktree.',
      paneles: [['.claude/agents/verifier.md', [p('---'), h('name: verifier'), 'description: Runs the app and checks the change', h('tools: Bash, Read'), p('---'), 'Start with make run. Exercise the change and the', 'two neighbouring flows. Report anything that does', 'not match plan.md. Do not fix anything.']],
        ['terminal', [p('$ claude --worktree loan-status'), p('$ claude --worktree rate-limit')]]],
      regla: 'Two or three sessions to start. The limit is how much one person can review.' },
    { e: 3, cap: 'Verification', titulo: 'Let the agent check its own work', expl: 'Tests, a build or a screenshot: the agent iterates until it passes, before a person sees it.',
      paneles: [['CLAUDE.md', [k('## Verify your work'), '- make build  (must end with "Build OK")', '- make test   (all green)', '- make lint   (zero warnings)', 'Run them before reporting done', 'and paste the output.', h('If a test fails, fix the code,'), h('not the test.')]]],
      regla: 'For a bug, write the failing test first. A hook blocks edits to tests during the fix.' },
    { e: 3, cap: 'Regression', titulo: 'Evals in CI for the agent’s configuration', expl: 'When CLAUDE.md, a skill or a hook changes, real tasks run again to confirm the agent still does the work.',
      paneles: [['.github/workflows/evals.yml', ['on:', h("  pull_request: { paths: ['CLAUDE.md', '.claude/**'] }"), "  schedule: [{ cron: '0 2 * * *' }]", p('...'), 'for e in evals/*.json; do', h('  claude -p "$(jq -r .prompt $e)" \\'), '    --allowedTools "Read,Edit,Bash(make test)" \\', '    --output-format json > r.json', '  ./evals/check.sh "$e" r.json', 'done']]],
      regla: '20 to 50 real tasks to start. Every production incident becomes an eval.' },
    { e: 4, cap: 'Review', titulo: 'The agent reviews and is reviewed', expl: 'Every PR gets the same review passes, with findings by severity. The person judges intent and risk.',
      paneles: [['REVIEW.md', [k('# Review instructions'), k('## Passes'), '- Bugs: logic, edge cases, regressions', '- Security: injection, auth, PII in logs', h('- Compliance: matches spec.md and plan.md'), k('## What Important means'), 'Breaks behaviour, leaks data or breaches policy.', k('## Nits'), 'At most five per review; count the rest.']]],
      regla: 'The agent that wrote the code cannot approve it. A person approves.' },
    { e: 4, cap: 'Governance', titulo: 'Rules no one can switch off', expl: 'IT installs the managed settings. No engineer, file or flag can widen the permissions.',
      paneles: [['managed-settings.json', [k('"permissions": {'), h('  "deny": ["Read(.env*)", "Read(./secrets/**)",'), h('           "Bash(curl *)"],'), '  "allow": ["Bash(git *)", "Bash(make test)"] },', k('"sandbox": { "enabled": true, "failIfUnavailable": true,'), '  "network": { "allowedDomains": ["git.bank.example"] } },', '"allowManagedHooksOnly": true,', '"allowManagedMcpServersOnly": true']]],
      tiers: [['Development', 'Deploys freely'], ['Staging', 'In between'], ['Production', 'Prepares; a person authorises']],
      regla: 'The agent acts up to the production gate and does not cross it.' },
    { e: 5, cap: 'Autonomy', titulo: 'The loop closes itself', expl: 'A script watches a metric. When it leaves its band, it invokes the agent, and the tier sets what it may do.',
      paneles: [['bands.yaml', ['metric: ci_failure_rate', 'baseline: rolling_30d', 'rules: western_electric', 'tiers:', '  1sigma: { action: log }', '  2sigma: { action: diagnose, tools: "Read,Grep" }', h('  3sigma: { action: propose,'), h('           routes: [pull_request, runbook:rollback] }')]]],
      regla: 'Detection is code, with no model. What it finds re-enters the loop as a new intent.md.' },
  ],
};

const TEXTO = {
  es: {
    gancho: ['El código dejó de ser', 'el cuello de botella.'],
    antes: 'Antes', despues: 'Con agentes',
    lento: 'Lo lento ahora es todo lo que rodea al código.',
    como: 'Así se construye un agente que cubre el ciclo completo, archivo por archivo.',
    cadenaT: 'Cada etapa deja un archivo en git', cadenaS: 'La siguiente etapa parte de él. La cadena completa es el rastro de auditoría.',
    cadena: ['intent.md', 'spec.md', 'plan.md', 'código y pruebas', 'PR revisado', 'nuevo intent.md'],
    capacidad: 'Capacidad',
    resumenT: 'Un agente completo, en archivos',
    resumen: [['intent.md', 'Intención'], ['spec.md', 'Diseño'], ['plan.md', 'Plan'], ['CLAUDE.md', 'Memoria'], ['SKILL.md', 'Conocimiento'], ['hooks', 'Límites'], ['agents/', 'Equipo'], ['evals', 'Regresión'], ['REVIEW.md', 'Revisión'], ['managed settings', 'Gobierno'], ['bands.yaml', 'Autonomía']],
    cierre: ['El ciclo corre solo.', 'La decisión sigue siendo de la persona.'],
    fuente: `Fuente: ${FUENTE}.`,
    url: 'josenanez.com',
  },
  en: {
    gancho: ['Code is no longer', 'the bottleneck.'],
    antes: 'Before', despues: 'With agents',
    lento: 'What is slow now is everything around the code.',
    como: 'This is how an agent that covers the whole cycle is built, file by file.',
    cadenaT: 'Every stage commits a file to git', cadenaS: 'The next stage starts from it. The whole chain is the audit trail.',
    cadena: ['intent.md', 'spec.md', 'plan.md', 'code and tests', 'reviewed PR', 'new intent.md'],
    capacidad: 'Capability',
    resumenT: 'A complete agent, in files',
    resumen: [['intent.md', 'Intent'], ['spec.md', 'Design'], ['plan.md', 'Plan'], ['CLAUDE.md', 'Memory'], ['SKILL.md', 'Knowledge'], ['hooks', 'Limits'], ['agents/', 'Team'], ['evals', 'Regression'], ['REVIEW.md', 'Review'], ['managed settings', 'Governance'], ['bands.yaml', 'Autonomy']],
    cierre: ['The loop runs on its own.', 'The decision stays with the person.'],
    fuente: `Source: ${FUENTE}.`,
    url: 'josenanez.com',
  },
};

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
