<picture><source media="(prefers-color-scheme: dark)" srcset="../../docs/img/marca/es/criterio-cae-oscuro.svg"><img src="../../docs/img/marca/es/criterio-cae-claro.svg" alt="Criterio CAE · La auditoría interna" height="48"></picture>

# criterio-cae · la familia de la auditoría interna

**Tres agentes y un portal, alrededor de sus fichas.** Cada uno extiende a una persona distinta de la
auditoría interna —quien responde por el plan, quien responde por los trabajos y quien lleva el
seguimiento de los hallazgos— y comparten la carpeta y la metodología de la entidad: cada uno escribe
solo su ficha.

[English](README.md) · [← Criterio](../../README.es.md) · Apache 2.0

![Criterio CAE](../../docs/img/es/cae.png)

| | |
|---|---|
| **Alcance** | El plan de auditoría de una entidad contra su matriz de riesgos, su universo auditable y su capacidad; cada trabajo contra su programa, sus papeles y su informe; y cada hallazgo hasta su cierre, con su evidencia, sobre las Normas Globales de Auditoría Interna |
| **Objetivo** | Que cada riesgo alto tenga un trabajo, que cada hallazgo se pueda rastrear hasta el papel que lo soporta y que cada plan de acción llegue a su cierre con la evidencia de que se implementó |
| **Compuesta por** | [Prudencia](../../plugins/criterio-audit-plan/README.es.md) · [Justo](../../plugins/criterio-audit-work/README.es.md) · [Remedios](../../plugins/criterio-remediation/README.es.md) · [Rostrum](../../plugins/criterio-server/README.es.md) |
| **El soporte** | Las Normas Globales de Auditoría Interna y sus requisitos temáticos, el Modelo de las Tres Líneas, COSO 2013 y la regulación de la auditoría interna en el sector financiero, con su fuente y su estado: [`FUENTES.es.md`](FUENTES.es.md) |
| **Estado** | Estable, lanzada en su versión 1.0.0: el motor probado sobre todo su material, con su clave y sus entidades de control. En la 0.2.0, la ronda con los tres agentes sobre todas las entidades del material; en la 1.0.0, la ronda 2 en Colombia, Perú y Brasil: 76 señales y 352 datos, con un piso del 95,1 % en las señales y del 98,9 % en los datos, y ningún control con una señal. **No se ha probado todavía sobre la documentación de una organización concreta** |
| **Enfoque** | Documentos y exportaciones, nunca sistemas: ningún agente entra a los sistemas auditados ni a la herramienta de auditoría |
| **Compromiso** | Generar, difundir y conservar el conocimiento es una obligación profesional |
| **Qué no es** | No reemplaza al auditor: no emite opiniones, no firma informes, no cambia la prioridad de un hallazgo, no cierra planes y no acepta riesgos |
| **Licencia** | [Apache 2.0](../../LICENSE) |
| **Qué viene** | La ronda con los tres agentes: [la hoja de ruta](#hoja-de-ruta) |

---

## Qué hace la familia

La auditoría interna es el área que más trabaja contra documentos, porque su producto es una opinión
sostenida en evidencia: cada hallazgo tiene que poder rastrearse hasta el papel de trabajo que lo
soporta, y cada plan de acción hasta la evidencia de que se implementó. Esa trazabilidad hoy se revisa a
mano, trabajo por trabajo. La familia la calcula, con la estructura de las Normas Globales de Auditoría
Interna de The IIA (F-01) —citadas por su número y su título, nunca por su texto— y la metodología de la
organización ([decisión 0033](../../docs/decisions/0033-la-familia-cae.md)).

- **Prudencia** pone el plan al lado de la matriz de riesgos y del universo auditable, y dice qué riesgo
  alto no tiene un trabajo, qué unidad pasó su ciclo y qué cambio no tiene su acta.
- **Justo** pone cada hallazgo al lado de su criterio y de su papel, y cada informe al lado de sus papeles.
- **Remedios** lleva cada hallazgo hasta su cierre: el plan vencido, la fecha que se corre, el cierre sin
  evidencia y el riesgo aceptado que no llegó al consejo.

## Lo que sigue siendo de las personas

Decidir qué se audita, concluir sobre el control interno, poner la prioridad de un hallazgo, validar una
evidencia, cerrar un plan, aceptar un riesgo y comunicar al comité. Los agentes dicen qué falta y dónde;
la opinión es siempre del auditor.

## La estructura de carpetas recomendada

<!-- cae:carpetas · generado por scripts/familias.py; no se edita a mano -->
Una carpeta por entidad, con su identificación fiscal al inicio del nombre. Dentro, el estatuto y la metodología de auditoría con el equipo, el plan con el universo auditable, la matriz de riesgos y las actas del comité, una carpeta por trabajo con su programa, sus papeles y su informe, y el seguimiento de los hallazgos con sus evidencias.

```
auditoria/
└── <entidad>/
    ├── 00-referencia/
    ├── 10-plan/
    ├── 20-trabajos/
    └── 30-seguimiento/
estado-auditoria/
```

**`<entidad>/`** · Lo que la auditoría interna lleva de la entidad

| Carpeta | Qué va | Agente |
|---|---|---|
| `00-referencia/` | El estatuto y la metodología de auditoría —los ciclos, la escala de prioridad, los plazos de seguimiento—, el informe de la última evaluación externa de calidad y el equipo: cada auditor con sus horas disponibles y los cargos que tuvo | Prudencia, Justo, Remedios |
| `10-plan/` | El universo auditable, la matriz de riesgos de la segunda línea, el plan anual con sus trabajos y sus horas, y las actas del comité que lo aprueban y lo cambian | Prudencia |
| `20-trabajos/` | Una carpeta por trabajo con su código: el programa de trabajo, el índice de papeles, los papeles de trabajo y el informe; `muestras` con el registro de cada muestra y las poblaciones de donde salen | Justo |
| `30-seguimiento/` | El registro de hallazgos y planes de acción, una carpeta por hallazgo con sus evidencias y explicaciones de atraso, el registro de riesgos aceptados y los informes del revisor fiscal, del auditor externo y del supervisor, y los requerimientos del supervisor con su plazo | Remedios |

**`estado-auditoria/`** · Lo que escriben Prudencia, Justo y Remedios: la configuración, la ficha de cada periodo, los informes y los índices. Ninguna persona lo edita, y ningún agente escribe fuera de aquí.
<!-- /cae:carpetas -->

Un archivo sin el formato esperado no se adivina: se reporta con lo que le falta.

## Instalación de la familia

Necesita Claude Code 2.1.110 o posterior; si algo falla, [la instalación paso a paso](../../docs/instalacion.es.md).

**La familia se instala de una vez.** El plugin `criterio-cae` trae a sus agentes y a Rostrum, y
`/criterio-cae:cae-setup` los configura en orden, en una sola conversación: lo que ya se respondió
no se vuelve a preguntar.

```
/plugin marketplace add josenanez/criterio
/plugin install criterio-cae@criterio
/criterio-cae:cae-setup
```

Después, a cada agente se le pide en tus palabras, sin saber cómo se llama cada comando:
`/criterio-audit-plan:prudencia`, `/criterio-audit-work:justo` y `/criterio-remediation:remedios`
([decisión 0027](../../docs/decisions/0027-cada-agente-se-pide-en-palabras.md)).

## De qué responde cada agente, y dónde está su detalle

<!-- cae:familia-agentes · generado por scripts/familias.py; no se edita a mano -->
| | De qué responde | Lo que nunca hace | Su página | Sus pruebas |
|---|---|---|---|---|
| **Prudencia** · el plan de auditoría | El plan de auditoría contra el universo auditable y la matriz de riesgos: los riesgos altos sin un trabajo, las unidades que pasaron su ciclo, la evaluación de riesgos vencida, las áreas que el plan tiene que considerar, los cambios sin aprobación, los trabajos atrasados, las horas que no alcanzan, el requisito temático que falta y la evaluación externa de calidad | No aprueba el plan, no decide qué se audita, no emite una opinión y no copia el texto de las Normas | [criterio-audit-plan](../../plugins/criterio-audit-plan/README.es.md) · 10 comandos, 4 skills | [resultados](../../tests/criterio-audit-plan/RESULTADOS.md) |
| **Justo** · los trabajos de auditoría | Cada trabajo contra su programa y sus papeles: el programa sin aprobar, el hallazgo sin su criterio, su condición, su causa, su efecto o su prioridad, el hallazgo sin papel, el paso sin ejecutar, el papel sin revisión, el informe que no dice lo que dicen los papeles, la prioridad que no da la metodología y el auditor que revisa lo que tuvo a su cargo | No emite una opinión, no firma ni aprueba un informe, no cambia la prioridad de un hallazgo, no edita un papel de trabajo y no califica a las personas | [criterio-audit-work](../../plugins/criterio-audit-work/README.es.md) · 10 comandos, 4 skills | [resultados](../../tests/criterio-audit-work/RESULTADOS.md) |
| **Remedios** · el seguimiento de los hallazgos | Cada hallazgo hasta su cierre: el plan de acción sin responsable o sin fecha, el vencido sin evidencia ni explicación, la fecha que se corre una y otra vez, el cierre sin evidencia o sin validación, el hallazgo que vuelve, el riesgo aceptado que no llegó a la alta dirección o al consejo y el hallazgo externo que no está en el registro | No cierra un hallazgo, no valida una evidencia por su cuenta, no acepta un riesgo y no comunica nada al comité: prepara lo que el responsable de auditoría lleva | [criterio-remediation](../../plugins/criterio-remediation/README.es.md) · 9 comandos, 4 skills | [resultados](../../tests/criterio-remediation/RESULTADOS.md) |
| **Rostrum** · el portal | Publicar lo que escriben los agentes donde el equipo lo vea, y recibir la pregunta de quien no abre una carpeta | **No escribe en el estado ni recalcula nada**, y no decide nada | [criterio-server](../../plugins/criterio-server/README.es.md) · 3 comandos, uno para todas las familias | [resultados](../../tests/criterio-server/RESULTADOS.md) |
<!-- /cae:familia-agentes -->

## Cómo se configura y cada cuánto corre cada uno

<!-- cae:configuracion · generado por scripts/familias.py; no se edita a mano -->
| | Prudencia | Justo | Remedios |
|---|---|---|---|
| **Se instala** | `criterio-audit-plan` | `criterio-audit-work` | `criterio-remediation` |
| **Instancias** | Una por entidad | Una por entidad | Una por entidad |
| **Se configura con** | `/criterio-audit-plan:plan-setup` | `/criterio-audit-work:work-setup` | `/criterio-remediation:remediation-setup` |
| **Cuánto tarda eso** | Quince minutos | Quince minutos | Quince minutos |
| **Qué le tienes que decir** | Entidad y su identificación fiscal, país, el periodo, el ciclo de rotación de cada nivel de riesgo, desde qué calificación un riesgo es alto, quién aprueba el plan según el estatuto, la fecha de la última evaluación de riesgos y la de la última evaluación externa de calidad | Entidad y su identificación fiscal, país, el periodo, la escala de prioridad de la metodología —cada nivel con su impacto y su probabilidad— y quién aprueba el programa y los papeles | Entidad y su identificación fiscal, país, el periodo y cuántas veces permite la metodología correr la fecha de un plan |
| **Dónde queda** | `.criterio/plan/<entidad>/config.json`, escrito por el comando | `.criterio/trabajos/<entidad>/config.json`, escrito por el comando | `.criterio/seguimiento/<entidad>/config.json`, escrito por el comando |
| **El que se le pone a un reloj** | `/criterio-audit-plan:plan-wake` | `/criterio-audit-work:work-wake` | `/criterio-remediation:remediation-wake` |
| **Qué toca cada día** | Decide si toca procesar el plan —documentos nuevos o la revisión semanal— o un reporte con señales abiertas, y lo corre; si no toca nada, se calla | Decide si toca procesar los trabajos —documentos nuevos o la revisión semanal— o un reporte con señales abiertas, y lo corre; si no toca nada, se calla | Decide si toca procesar el seguimiento —documentos nuevos o la revisión semanal— o un reporte con señales abiertas, y lo corre; si no toca nada, se calla |
| **Qué lo despierta además del reloj** | Una pregunta que alguien dejó en Rostrum | Una pregunta que alguien dejó en Rostrum | Una pregunta que alguien dejó en Rostrum |
<!-- /cae:configuracion -->

**Nadie edita un archivo de configuración a mano.** Se dice en la conversación y el comando lo reescribe.
Los ciclos, la escala de prioridad y los plazos salen de la metodología de auditoría de la organización.

## Las pruebas de la familia

**Una sola puerta corre todo lo que este repositorio comprueba**, de todas las familias a la vez:

```
python3 scripts/verificar.py
```

Lo propio de la CAE está en [`tests/criterio-cae/`](../../tests/criterio-cae/): material sintético con
una clave que el motor no ve y dos entidades de control, donde cualquier señal es una falla. **Una señal
de más cuenta igual que una de menos.** Qué se siembra y qué no prueba el material, en
[`EVIDENCIA.md`](../../tests/criterio-cae/EVIDENCIA.md).

## Hoja de ruta

<!-- hoja de ruta: generado por scripts/hoja.py desde hoja-de-ruta.json; no se edita a mano -->

La familia crece por incrementos. Cada uno es una versión con su prueba completa y su análisis estadístico publicados, con las mismas métricas, para que la evolución se pueda comparar.

| Versión | Estado | Qué entra | Prueba |
|---|---|---|---|
| 0.1.0 | Liberada | **Prudencia, Justo y Remedios, construidos, con el motor probado**<br>· Los comandos, sus skills y el motor, con las veinticuatro señales: el plan contra los riesgos, el universo y su capacidad de Prudencia; cada hallazgo contra su criterio y sus papeles de Justo; cada hallazgo hasta su cierre de Remedios<br>· Las Normas Globales de Auditoría Interna (F-01) y los requisitos temáticos vigentes (F-02), cada señal atada a su norma<br>· Material de banca, cooperativas y seguros en Colombia, Perú y Brasil, con dos entidades de control | El motor contra la clave de todo el material, sin una alarma en los controles |
| 0.2.0 | Liberada | **La ronda con los tres agentes**<br>· Las rondas con Prudencia, Justo y Remedios sobre todo el material, con una clave que no ven<br>· Los plazos de la regulación de Colombia, Perú y Brasil, desde su texto oficial (F-10 a F-12) | Cada agente contra la clave, con el piso de Wilson de la decisión 0020 |
| 1.0.0 | Liberada | **Estable, y el lanzamiento**<br>· La ronda 2 con los tres agentes sobre material ampliado: cada defecto sembrado más de una vez<br>· La extracción, calificada registro por registro<br>· El lanzamiento: estable con la ronda 2, abre su 1.0.0 (decisión 0021) | La ronda 2 en Colombia, Perú y Brasil: 76 de 76 señales, 352 de 352 datos y ningún control con una señal |
| 1.1.0 | Liberada | **México**<br>· Una entidad de la banca en México, con todas las señales sembradas, corrida por Prudencia, Justo y Remedios | La ronda 3 en México: 26 de 26 señales y 72 de 72 datos |
| 1.2.0 | Liberada | **Ecuador**<br>· Una entidad de las cooperativas en Ecuador, con todas las señales sembradas, corrida por Prudencia, Justo y Remedios | La ronda 4 en Ecuador: 26 de 26 señales y 72 de 72 datos |
| 1.3.0 | Liberada | **Chile y Panamá**<br>· Una entidad de los seguros en Chile, con todas las señales sembradas, corrida por Prudencia, Justo y Remedios<br>· Una entidad de la banca en Panamá, con todas las señales sembradas, corrida por Prudencia, Justo y Remedios | La ronda 5 en Chile y Panamá: 52 de 52 señales y 144 de 144 datos |
| 1.4.0 | Liberada | **La manufactura**<br>· Una entidad de la manufactura en México, con todas las señales sembradas, corrida por Prudencia, Justo y Remedios | La ronda 6 en México: 26 de 26 señales y 72 de 72 datos |
| 1.5.0 | Liberada | **TeamMate+ y AuditBoard**<br>· El universo auditable y el plan anual de TeamMate+, y los hallazgos y los planes de acción de AuditBoard con sus prórrogas, desde exportaciones reales<br>· Sin matriz de riesgos, Prudencia toma el riesgo inherente del universo para la cobertura del plan<br>· Remedios toma la evidencia que la herramienta adjunta a cada acción | Prudencia, Justo y Remedios: 9 unidades de riesgo alto sin trabajo, 10 trabajos atrasados, 4 unidades con el ciclo vencido, 15 planes vencidos y 30 con prórrogas repetidas; exacto contra la clave del analista; la prueba de José con exportaciones reales sintetizadas (2026-12-01) |
| 1.6.0 | Liberada | **Más industrias: sector público, minería y energía**<br>· Material de prueba de sector público en Colombia, minería en el Perú y energía en Panamá, con sus documentos, sus cifras y sus situaciones<br>· El comité de auditoría de una entidad pública, con su propio nombre | Prudencia, Justo y Remedios en las 3 entidades: 26 de 26 señales en cada una, ninguna de más |
| 1.7.0 | Liberada | **El muestreo**<br>· Justo reproduce cada muestra aleatoria con su semilla sobre su población, y señala la que no tiene semilla o no llega al mínimo de la metodología<br>· El comando sample-check, con su skill audit-sampling | El motor contra la clave de las entidades, todas las señales levantadas y ninguna sin levantar; falta la ronda con el agente |
| 1.8.0 | Liberada | **El universo auditable y los requerimientos del supervisor**<br>· Prudencia cruza la matriz de riesgos con el universo auditable: un riesgo en una unidad que el universo no tiene queda fuera de cualquier plan<br>· Remedios sigue los requerimientos del supervisor con el plazo que da cada uno: vencidos sin respuesta o respondidos tarde<br>· Los comandos universe-check y supervisor-check, con sus skills audit-universe y regulator-requests | El motor contra la clave de las entidades del material, con el universo y los requerimientos sembrados; ronda enfocada con los agentes |
| 1.9.0 | Liberada | **El informe en inglés**<br>· Con report.language en en, el motor escribe el reporte en inglés: los textos, las tablas, los nombres de las señales y los estados. Las señales, los montos y las claves no cambian de idioma<br>· El setup toma el idioma de la conversación y lo dice en el resumen; no es una pregunta más | Las evaluaciones del material en inglés, iguales que en español (tests/idioma.py), y una ronda con la sesión en inglés |
| 2.0.0 | Liberada | **La eficiencia en cada comando**<br>· El reloj escribe y deja registrados todos los reportes que tocan en una sola llamada al motor, y del barrido procesa solo lo nuevo<br>· Los barridos y las instalaciones piden el reporte en una sola llamada al motor (reporte --revisar), en lugar de calcular y después reportar<br>· Ninguna prueba corre sin la familia optimizada (decisión 0041), y cada prueba abre un país o una industria (decisión 0040)<br>· Las telecomunicaciones: el material de un operador móvil en el Perú, con 26 señales sembradas | El motor, contra el material de la familia (evaluar.py); el costo nuevo se mide en la próxima ronda publicada, contra la línea base |
| Incremento 14 | Siguiente | **Ideagen y SAP Audit Management**<br>· Las exportaciones de Ideagen (Pentana) y de SAP Audit Management, con los encabezados de una exportación real | Cada exportación procesada contra su clave |

<!-- /hoja de ruta -->

## Los skills de la familia

<!-- cae:skills-familia · generado por scripts/familias.py; no se edita a mano -->
Ocho skills distintos entre los tres agentes. **Los que comparten son copias literales, no un módulo importado**: un plugin instalado tiene que correr solo. `scripts/sincronizar.py` las copia y `scripts/sincronizar.py --check` falla si se separan.

| Skill | Prudencia | Justo | Remedios |
|---|:--:|:--:|:--:|
| `audit-intake` | ● | ● | ● |
| `audit-methodology` | ● | ● | ● |
| `audit-sampling` | · | ● | · |
| `audit-universe` | ● | · | · |
| `finding-record` | · | ● | · |
| `follow-up-record` | · | · | ● |
| `plan-record` | ● | · | · |
| `regulator-requests` | · | · | ● |
<!-- /cae:skills-familia -->

## Estado

<!-- cae:estado · generado por scripts/familias.py; no se edita a mano -->
| Agente | Se instala | Su prueba |
|---|---|---|
| **Prudencia** · El plan de auditoría | `criterio-audit-plan` · 10 comandos, 4 skills | El motor, probado; una primera ronda con el agente; la completa, pendiente · [resultados](../../tests/criterio-audit-plan/RESULTADOS.md) |
| **Justo** · Los trabajos de auditoría | `criterio-audit-work` · 10 comandos, 4 skills | El motor, probado; una primera ronda con el agente; la completa, pendiente · [resultados](../../tests/criterio-audit-work/RESULTADOS.md) |
| **Remedios** · El seguimiento de los hallazgos | `criterio-remediation` · 9 comandos, 4 skills | El motor, probado; una primera ronda con el agente; la completa, pendiente · [resultados](../../tests/criterio-remediation/RESULTADOS.md) |
| **Rostrum** · el portal | `criterio-server` · 3 comandos, para todas las familias | — |

Las pruebas usan material sintético construido sobre información real de empresas, anonimizada antes de procesarse: ningún nombre, identificación, cifra ni dato personal que permita reconocer a una empresa o a una persona se conserva ni se publica. Lo que se publica de cada prueba son sus resultados, sin datos.
<!-- /cae:estado -->
