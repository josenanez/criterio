<picture><source media="(prefers-color-scheme: dark)" srcset="../../docs/img/marca/es/criterio-chro-oscuro.svg"><img src="../../docs/img/marca/es/criterio-chro-claro.svg" alt="Criterio CHRO · El talento" height="48"></picture>

# criterio-chro · la familia del talento

**Dos agentes y un portal, alrededor de sus fichas.** Cada uno extiende a una persona distinta de la
gestión humana —quien responde por los perfiles de cargo y quien responde por la selección— y comparten
la carpeta y la referencia de la entidad: cada uno escribe solo su ficha.

[English](README.md) · [← Criterio](../../README.es.md) · Apache 2.0

![Criterio CHRO](../../docs/img/es/chro.png)

| | |
|---|---|
| **Alcance** | Los perfiles de cargo de una entidad contra la ocupación de su estándar —la CUOC del DANE u O*NET—, contra lo que la ley de datos del país y la política no permiten pedir y entre sí; cada hoja de vida contra sus soportes, cada candidato contra el perfil, la autorización y la conservación de sus datos, y cada vacante contra su plazo |
| **Objetivo** | Que cada perfil se apoye en un estándar y en sus tareas, y que cada candidato se mire contra el perfil con la evidencia que trae, sin que su nombre, su fotografía o su edad entren al análisis |
| **Compuesta por** | [Norma](../../plugins/criterio-roles/README.es.md) · [Cándido](../../plugins/criterio-talent/README.es.md) · [Rostrum](../../plugins/criterio-server/README.es.md) |
| **El soporte** | Los estándares de ocupaciones, la regulación de la inteligencia artificial en el empleo, la ley de datos de cada país y lo que cuesta hoy a una organización, con su fuente, su año y su muestra: [`FUENTES.es.md`](FUENTES.es.md) |
| **Estado** | Estable, lanzada en su versión 1.0.0: el motor probado sobre todo el material, con su clave, sus entidades de control y la prueba de sesgo con pares de candidatos, y las rondas 3 y 4 con los dos agentes en Colombia, México, Chile y Perú: 73 señales y 1.738 datos, con un piso del 95,0 % en las señales y del 99,7 % en los datos. **No se ha probado todavía sobre la documentación de una organización concreta** |
| **Enfoque** | Documentos y exportaciones, nunca sistemas ni redes: ningún agente se conecta a un ATS ni busca personas fuera de lo que la organización entrega |
| **Compromiso** | Generar, difundir y conservar el conocimiento es una obligación profesional |
| **Qué no es** | No reemplaza a quien selecciona ni decide por nadie: no aprueba perfiles, no rechaza, no descarta, no da puntajes y no ordena candidatos |
| **Licencia** | [Apache 2.0](../../LICENSE) |
| **Qué viene** | La ronda con los dos agentes sobre el resto del material: [la hoja de ruta](#hoja-de-ruta) |

---

## Qué hace la familia

Esta familia es distinta de las demás en un punto que manda sobre todo el diseño: **procesa datos de
personas para decidir sobre personas**. En la Unión Europea, un sistema de inteligencia artificial que
filtra solicitudes o evalúa candidatos es de alto riesgo (Reglamento (UE) 2024/1689, anexo III, punto 4,
F-04), y la ley de datos personales de cada país protege los datos sensibles y, en varios, el derecho a no
quedar sujeto a una decisión solo automatizada (F-10 a F-17). Por eso **ninguna decisión sobre una persona
la toma un agente**, y eso se prueba: dos candidatos iguales salvo en un dato protegido tienen que dar
exactamente lo mismo.

- **Norma** pone cada perfil de cargo al lado de la ocupación de su estándar y de sus tareas, y dice qué
  pide que no se puede pedir.
- **Cándido** pone cada afirmación de la hoja de vida al lado de su soporte y cada candidato al lado del
  perfil, requisito por requisito, en el orden de su identificador.

## Lo que sigue siendo de las personas

Aprobar un perfil, decidir quién sigue en un proceso, contactar a alguien, conservar o suprimir los datos de
un candidato y responderle. Los agentes dicen qué falta y dónde; la decisión es siempre de una persona.

## La estructura de carpetas recomendada

<!-- chro:carpetas · generado por scripts/familias.py; no se edita a mano -->
Una carpeta por entidad, con su identificación fiscal al inicio del nombre. Dentro, la política de selección y el estándar de ocupaciones, los perfiles de cargo, el registro de vacantes, una carpeta por candidato con su hoja de vida y sus soportes, las autorizaciones de tratamiento de datos las exportaciones del ATS, y la nómina con su planilla de la seguridad social y sus provisiones. Nunca la fotografía, la edad ni la salud de un candidato como requisito: el motor las excluye.

```
talento/
└── <entidad>/
    ├── 00-referencia/
    ├── 10-perfiles/
    ├── 20-vacantes/
    ├── 30-candidatos/
    ├── 40-autorizaciones/
    ├── 50-ats/
    ├── 60-evaluacion/
    ├── 70-compensacion/
    ├── 80-nomina/
    └── 90-aportes/
estado-talento/
```

**`<entidad>/`** · Lo que la organización lleva para su selección y sus perfiles de cargo

| Carpeta | Qué va | Agente |
|---|---|---|
| `00-referencia/` | La política de selección —el plazo de cobertura de una vacante, la conservación de los datos, quién aprueba— y la descarga oficial del estándar de ocupaciones: el Excel de los perfiles ocupacionales de la CUOC del DANE o la carpeta de O*NET; y la política de horas extra, si la organización tiene topes más bajos que la ley | Norma, Cándido, Mercedes |
| `10-perfiles/` | Los perfiles de cargo y el manual de funciones, uno por cargo, con su código o su nombre en el archivo | Norma |
| `20-vacantes/` | El registro de vacantes: cada una con su perfil, su fecha de apertura y la de su cierre | Cándido |
| `30-candidatos/` | Una carpeta por vacante y, dentro, una por candidato con su identificador: la hoja de vida y sus soportes —diplomas, actas de grado, certificaciones y certificados laborales— | Cándido |
| `40-autorizaciones/` | El registro de autorizaciones de tratamiento de datos de los candidatos, con su fecha | Cándido |
| `50-ats/` | La exportación del sistema de selección (ATS) —cada candidato con su vacante, su postulación y su etapa— y la base de talento interna | Cándido |
| `60-evaluacion/` | Lo que registra la organización al evaluar: dónde publicó cada vacante, la guía de entrevista y lo que se registró de cada candidato, las pruebas, las verificaciones de títulos, las referencias las decisiones y las ofertas | Cándido |
| `70-compensacion/` | Las bandas salariales de cada perfil y los salarios de cada persona, por su código | Norma, Cándido |
| `80-nomina/` | El maestro de empleados —salario, jornada, ingreso, retiro y sistema de pensión—, la nómina de cada periodo con sus conceptos, las novedades de tiempo y las provisiones de las prestaciones al cierre, en Excel o CSV | Mercedes |
| `90-aportes/` | La planilla de la seguridad social de cada periodo —PILA en Colombia, IESS en Ecuador, PLAME en Perú— con los días y la base de cada empleado | Mercedes |

**`estado-talento/`** · Lo que escriben Norma, Cándido y Mercedes: la configuración, la ficha de cada periodo, los informes y los índices. Ninguna persona lo edita, y ningún agente escribe fuera de aquí.
<!-- /chro:carpetas -->

Un archivo sin el formato esperado no se adivina: se reporta con lo que le falta.

## Instalación de la familia

Necesita Claude Code 2.1.110 o posterior; si algo falla, [la instalación paso a paso](../../docs/instalacion.es.md).

**La familia se instala de una vez.** El plugin `criterio-chro` trae a sus agentes y a Rostrum, y
`/criterio-chro:chro-setup` los configura en orden, en una sola conversación: lo que ya se respondió
no se vuelve a preguntar.

```
/plugin marketplace add josenanez/criterio
/plugin install criterio-chro@criterio
/criterio-chro:chro-setup
```

Después, a cada agente se le pide en tus palabras, sin saber cómo se llama cada comando: `/criterio-roles:norma`
y `/criterio-talent:candido` ([decisión 0027](../../docs/decisions/0027-cada-agente-se-pide-en-palabras.md)).

## De qué responde cada agente, y dónde está su detalle

<!-- chro:familia-agentes · generado por scripts/familias.py; no se edita a mano -->
| | De qué responde | Lo que nunca hace | Su página | Sus pruebas |
|---|---|---|---|---|
| **Norma** · los perfiles de cargo | Cada perfil de cargo contra la ocupación de su estándar —la CUOC del DANE u O*NET—: las destrezas y los conocimientos que no recoge, los requisitos sin tarea, lo que la ley del país y la política no permiten pedir, el nivel de estudios contra el nivel de competencia, los perfiles que se solapan y los que pasaron su revisión | No aprueba un perfil, no fija un salario ni un cargo, no evalúa a una persona y no copia el texto de una norma de pago | [criterio-roles](../../plugins/criterio-roles/README.es.md) · 10 comandos, 4 skills | [resultados](../../tests/criterio-roles/RESULTADOS.md) |
| **Cándido** · la selección | Cada hoja de vida contra sus soportes y cada candidato contra el perfil, requisito por requisito y con la cita; la autorización y la conservación de sus datos; cada vacante contra su plazo, y la búsqueda que corre quien recluta | No rechaza, no descarta, no da un puntaje ni ordena candidatos por un número; no usa la fotografía, la edad, el sexo, el origen ni la salud de nadie; no entra a redes ni busca personas fuera de lo que la organización entrega | [criterio-talent](../../plugins/criterio-talent/README.es.md) · 12 comandos, 10 skills | [resultados](../../tests/criterio-talent/RESULTADOS.md) |
| **Mercedes** · la nómina | La nómina del periodo contra la ley del país: el salario contra el mínimo, cada aporte contra su tasa y su base, la planilla de la seguridad social contra la nómina, las horas extra contra su tope y su recargo, y las prestaciones contra lo causado y su fecha | No liquida ni paga la nómina, no corrige un valor ni presenta una planilla; no calcula con una regla que no esté verificada en su fuente oficial; no adivina qué es un concepto de la nómina: lo pregunta | [criterio-payroll](../../plugins/criterio-payroll/README.es.md) · 9 comandos, 6 skills | [resultados](../../tests/criterio-payroll/RESULTADOS.md) |
| **Rostrum** · el portal | Publicar lo que escriben los agentes donde el equipo lo vea, y recibir la pregunta de quien no abre una carpeta | **No escribe en el estado ni recalcula nada**, y no decide nada | [criterio-server](../../plugins/criterio-server/README.es.md) · 3 comandos, uno para todas las familias | [resultados](../../tests/criterio-server/RESULTADOS.md) |
<!-- /chro:familia-agentes -->

## Cómo se configura y cada cuánto corre cada uno

<!-- chro:configuracion · generado por scripts/familias.py; no se edita a mano -->
| | Norma | Cándido | Mercedes |
|---|---|---|---|
| **Se instala** | `criterio-roles` | `criterio-talent` | `criterio-payroll` |
| **Instancias** | Una por entidad | Una por entidad | Una por entidad |
| **Se configura con** | `/criterio-roles:roles-setup` | `/criterio-talent:talent-setup` | `/criterio-payroll:payroll-setup` |
| **Cuánto tarda eso** | Quince minutos | Quince minutos | Quince minutos |
| **Qué le tienes que decir** | Entidad y su identificación fiscal, país, el periodo, el estándar de ocupaciones —la CUOC o O*NET— y dónde está su descarga oficial en `00-referencia/`, con O*NET el umbral de importancia, la equivalencia de los niveles de estudio de la organización con la CINE, cada cuántos meses se revisa un perfil y lo que la política prohíbe pedir | Entidad y su identificación fiscal, país, el periodo, el plazo de cobertura de una vacante y los días de conservación de los datos de la política de selección, el registro de vacantes de `20-vacantes/`, el de autorizaciones de `40-autorizaciones/` y la exportación del ATS de `50-ats/` con sus columnas | Entidad y su identificación fiscal, país, el periodo, el maestro de empleados y la nómina de `80-nomina/` con sus columnas, la equivalencia de cada concepto de la nómina, la planilla de `90-aportes/`, las provisiones de `80-nomina/` y los topes de horas extra de la política |
| **Dónde queda** | `.criterio/perfiles/<entidad>/config.json`, escrito por el comando | `.criterio/seleccion/<entidad>/config.json`, escrito por el comando | `.criterio/nomina/<entidad>/config.json`, escrito por el comando |
| **El que se le pone a un reloj** | `/criterio-roles:roles-wake` | `/criterio-talent:talent-wake` | `/criterio-payroll:payroll-wake` |
| **Qué toca cada día** | Decide si toca procesar perfiles nuevos o un reporte con señales abiertas; si no toca nada, se calla | Decide si tocan hojas de vida nuevas, una vacante que vence o un reporte con señales abiertas; si no toca nada, se calla | Decide si toca la revisión de la nómina, por documentos nuevos o por la revisión semanal, o un reporte con señales abiertas; si no toca nada, se calla |
| **Qué lo despierta además del reloj** | Una pregunta que alguien dejó en Rostrum | Una pregunta que alguien dejó en Rostrum | Una pregunta que alguien dejó en Rostrum |
<!-- /chro:configuracion -->

**Nadie edita un archivo de configuración a mano.** Se dice en la conversación y el comando lo reescribe.
El plazo de cobertura, la conservación de los datos y lo que no se puede pedir salen de la política de
selección de la organización; el estándar es el que ella elige.

## Las pruebas de la familia

**Una sola puerta corre todo lo que este repositorio comprueba**, de todas las familias a la vez:

```
python3 scripts/verificar.py
```

Lo propio de la CHRO está en [`tests/criterio-chro/`](../../tests/criterio-chro/): material sintético con
una clave que el motor no ve, dos entidades de control, donde cualquier señal es una falla, y los pares de
la prueba de sesgo. **Una señal de más cuenta igual que una de menos**, y un par que no da lo mismo bloquea
la versión. Qué se siembra y qué no prueba el material, en [`EVIDENCIA.md`](../../tests/criterio-chro/EVIDENCIA.md).

## Hoja de ruta

<!-- hoja de ruta: generado por scripts/hoja.py desde hoja-de-ruta.json; no se edita a mano -->

La familia crece por incrementos. Cada uno es una versión con su prueba completa y su análisis estadístico publicados, con las mismas métricas, para que la evolución se pueda comparar.

| Versión | Estado | Qué entra | Prueba |
|---|---|---|---|
| 0.1.0 | Liberada | **Norma y Cándido, construidos, con el motor probado, la prueba de sesgo y la primera ronda con los agentes**<br>· Los comandos, sus skills y el motor, con las quince señales: los perfiles contra su ocupación, lo que no se puede pedir y el mapa de Norma; las hojas de vida contra sus soportes, cada candidato contra el perfil, los datos de los candidatos y las vacantes de Cándido<br>· La CUOC 2026 del DANE (F-03) y O*NET 31.0 (F-02), procesadas desde su descarga oficial<br>· Los datos sensibles de la ley de ocho países, cada uno con su artículo (F-10 a F-17)<br>· La prueba de sesgo: pares de candidatos iguales salvo en un dato protegido tienen que dar exactamente lo mismo<br>· Material de banca, retail y tecnología, con dos entidades de control<br>· Las rondas 1 y 2 con los dos agentes sobre la banca de Colombia y su control, con los pares de la prueba de sesgo: los siete defectos que encontraron, corregidos | El motor contra la clave de todo el material; con los agentes, la banca de Colombia y su control, sin una alarma falsa en el control y cada par de la prueba de sesgo sin una sola diferencia |
| 0.2.0 | Liberada | **La ronda con Norma y Cándido sobre el resto del material**<br>· La ronda 3 con los dos agentes sobre el retail de México, la tecnología de Chile y el control de Perú, con su clave y los pares de la prueba de sesgo<br>· La política de selección dice desde qué importancia de O*NET una destreza es exigible (CHRO-8), y al calificar, la cita de una sección de la página vale como la de la página (CHRO-9) | La ronda 3 en México, Chile y Perú, cada par de la prueba de sesgo sin una sola diferencia, y la verificación de Perú sin una alarma falsa |
| 1.0.0 | Liberada | **Estable, y el lanzamiento**<br>· La ronda 4 con los dos agentes sobre la banca de Colombia y su control: CHRO-7 verificado<br>· La extracción, calificada registro por registro: cada perfil, cada requisito, cada candidato y cada afirmación, como cuenta cada campo en las fichas de las otras familias<br>· El lanzamiento: estable con las rondas 3 y 4, abre su 1.0.0 (decisión 0021) | Las rondas 3 y 4 en Colombia, México, Chile y Perú: 73 de 73 señales, 1.738 datos y ningún control con una señal |
| 1.1.0 | Liberada | **Ecuador**<br>· Una entidad del retail en Ecuador, con todas las señales sembradas, corrida por Norma y Cándido | La ronda 5 en Ecuador: 22 de 22 señales y 305 de 305 datos |
| 1.2.0 | Liberada | **Panamá**<br>· Una entidad del retail en Panamá, con todas las señales sembradas, corrida por Norma y Cándido | La ronda 6 en Panamá: 22 de 22 señales y 305 de 305 datos |
| 1.3.0 | Liberada | **La manufactura**<br>· Una entidad de la manufactura en Perú, con todas las señales sembradas, corrida por Norma y Cándido | La ronda 7 en Perú: 22 de 22 señales y 305 de 305 datos |
| 1.4.0 | Liberada | **La CUOC del DANE y las exportaciones del ATS**<br>· La CUOC 2026 del DANE, la descarga oficial, como estándar de los perfiles en Colombia<br>· Las vacantes, las postulaciones y las ofertas que exporta el ATS, sin datos personales | Norma y Cándido: dos perfiles con códigos que no existen en la CUOC (25291 y 24331), los conocimientos y destrezas que la CUOC exige y los perfiles no traen, y las 7 vacantes abiertas dentro de su plazo; la prueba de José con exportaciones reales sintetizadas (2026-12-01) |
| 1.5.0 | Liberada | **Más industrias: petróleo y gas, salud y servicios profesionales**<br>· Material de prueba de petróleo y gas en Ecuador, salud en Colombia y servicios profesionales en Colombia, con sus documentos, sus cifras y sus situaciones<br>· Los perfiles de salud y de servicios contra CUOC, y el de petróleo y gas contra O*NET | Cándido y Norma en las 3 entidades: todas las señales esperadas en cada una (22, 29, 29), ninguna de más; los dos defectos del material, corregidos y verificados (CHRO-10 y CHRO-11) |
| 1.6.0 | Liberada | **Brasil: la CBO, las aprobaciones de una vacante y la que se cubrió tarde**<br>· La CBO 2002 como estándar de ocupaciones, desde la exportación que trae la organización, con su código de seis dígitos (F-06)<br>· La vacante cubierta en el periodo después de su plazo y la que se abrió sin las aprobaciones que pide la política<br>· Las tablas de Gupy y los términos de la política en portugués; la lista de datos sensibles de la LGPD espera su texto verificado (F-18)<br>· Material de prueba de un banco brasileño, en portugués | Norma y Cándido en el banco brasileño: 26 de 26 señales, ninguna de más, y 435 de 435 campos tras corregir la clave (CHRO-13); el paquete de Brasil de la fase 3, 4 de 4 contra la clave del analista |
| 1.7.0 | Liberada | **Brasil: el trimestre, el perfil por su archivo y la evidencia que cumple el requisito**<br>· Las carpetas del requerimiento (10-perfis, 20-vagas, 30-candidatos) y la vacante cubierta tarde en los meses que entrega la organización<br>· El perfil de una vacante reconocido por su archivo<br>· La evidencia de un requisito tiene que cumplirlo (CHRO-14) | El paquete de Brasil de la fase 3, publicado como material: 10 de 10 señales contra la clave del analista, ninguna de más |
| 1.8.0 | Liberada | **La evaluación, igual para todos**<br>· Cándido comprueba que la evaluación fue la misma para todos: los canales de cada vacante, la guía de entrevista definida antes y cada entrevista contra ella, la misma prueba con el mismo umbral, los títulos contra su consulta en el registro público, las referencias con su autorización, y cada vacante cerrada con su decisión y su respuesta<br>· Una pregunta de la guía o de una entrevista sobre un dato protegido se señala con el artículo de la ley del país, igual que en los perfiles<br>· El comando selection-check, con sus skills sourcing-channels, structured-interview, assessment-record, credential-verification, reference-check y selection-decision | El motor contra la clave de las 12 entidades: 271 señales levantadas, ninguna sin levantar, y los 12 pares de la prueba de sesgo iguales; falta la ronda con el agente |
| 1.9.0 | Liberada | **La compensación: bandas, equidad entre pares y ofertas**<br>· Norma compara cada salario con la banda de su perfil y con sus pares del mismo perfil, cada persona por su código: un salario fuera de banda, un perfil sin banda y una diferencia mayor que la de la política sin justificación<br>· Cándido compara cada oferta con la banda del perfil de su vacante: fuera de banda sin la aprobación de la excepción, o sin banda contra la cual compararse<br>· Los comandos salary-check y offer-check, con sus skills salary-bands y offer-record; roles-setup pide la diferencia que tolera la política de compensación | El motor contra la clave de las 12 entidades, con la política de compensación en los documentos; ronda enfocada con los agentes |
| 2.0.0 | Liberada | **El informe en inglés**<br>· Con report.language en en, el motor escribe el reporte en inglés: los textos, las tablas, los nombres de las señales y los estados. Las señales, los montos y las claves no cambian de idioma<br>· El setup toma el idioma de la conversación y lo dice en el resumen; no es una pregunta más | Las evaluaciones del material en inglés, iguales que en español (tests/idioma.py), y una ronda con la sesión en inglés |
| 2.1.0 | Liberada | **La nómina: Mercedes**<br>· Mercedes, tercera agente de la familia (plugin criterio-payroll): la nómina del periodo contra la ley de Colombia, Ecuador y Perú, con 11 señales<br>· El salario contra el mínimo, cada aporte contra su tasa y su base, los pagos a retirados y los repetidos; la planilla de la seguridad social contra la nómina; las prestaciones contra lo causado y su fecha; las horas extra contra su tope y su recargo<br>· Solo calcula con reglas verificadas en su fuente oficial; las demás se dicen como no procesadas, con su norma. La exoneración del E.T. art. 114-1 la confirma la persona en el setup<br>· Lo que la nómina no trae o no tiene equivalencia no se compara, y el reporte lo dice | Ronda 15: banca de Colombia, retail de Ecuador, manufactura de Perú y un control, con su clave: 19 de 19 señales y ninguna de más |
| 2.2.0 | En curso | **La eficiencia en cada comando**<br>· El reloj escribe y deja registrados todos los reportes que tocan en una sola llamada al motor, y del barrido procesa solo lo nuevo<br>· Los barridos y las instalaciones piden el reporte en una sola llamada al motor (reporte --revisar), en lugar de calcular y después reportar<br>· Ninguna prueba corre sin la familia optimizada (decisión 0041), y cada prueba abre un país o una industria (decisión 0040) | El motor, contra el material de la familia (evaluar.py); el costo nuevo se mide en la próxima ronda publicada, contra la línea base |
| Incremento 16 | Siguiente | **ESCO**<br>· ESCO como tercer estándar, cuando se verifiquen su descarga en español y portugués y sus términos de reutilización | Una entidad con ESCO, con su clave |

<!-- /hoja de ruta -->

## Los skills de la familia

<!-- chro:skills-familia · generado por scripts/familias.py; no se edita a mano -->
Diecinueve skills distintos entre los tres agentes. **Los que comparten son copias literales, no un módulo importado**: un plugin instalado tiene que correr solo. `scripts/sincronizar.py` las copia y `scripts/sincronizar.py --check` falla si se separan.

| Skill | Norma | Cándido | Mercedes |
|---|:--:|:--:|:--:|
| `assessment-record` | · | ● | · |
| `benefits-provisions` | · | · | ● |
| `credential-verification` | · | ● | · |
| `cv-record` | · | ● | · |
| `employee-master` | · | · | ● |
| `occupation-standard` | ● | · | · |
| `offer-record` | · | ● | · |
| `payroll-concepts` | · | · | ● |
| `payroll-intake` | · | · | ● |
| `profile-record` | ● | · | · |
| `reference-check` | · | ● | · |
| `salary-bands` | ● | · | · |
| `selection-decision` | · | ● | · |
| `selection-policy` | · | ● | · |
| `social-security-filing` | · | · | ● |
| `sourcing-channels` | · | ● | · |
| `structured-interview` | · | ● | · |
| `talent-intake` | ● | ● | · |
| `working-time` | · | · | ● |
<!-- /chro:skills-familia -->

## Estado

<!-- chro:estado · generado por scripts/familias.py; no se edita a mano -->
| Agente | Se instala | Su prueba |
|---|---|---|
| **Norma** · Los perfiles de cargo | `criterio-roles` · 10 comandos, 4 skills | El motor, probado; con el agente, todas las entidades del material, hasta la ronda 11 · [resultados](../../tests/criterio-roles/RESULTADOS.md) |
| **Cándido** · La selección | `criterio-talent` · 12 comandos, 10 skills | El motor, probado; con el agente, todas las entidades del material, hasta la ronda 11 · [resultados](../../tests/criterio-talent/RESULTADOS.md) |
| **Mercedes** · La nómina | `criterio-payroll` · 9 comandos, 6 skills | El motor, probado; con el agente, todas las entidades del material, hasta la ronda 11 · [resultados](../../tests/criterio-payroll/RESULTADOS.md) |
| **Rostrum** · el portal | `criterio-server` · 3 comandos, para todas las familias | — |

Las pruebas usan material sintético construido sobre información real de empresas, anonimizada antes de procesarse: ningún nombre, identificación, cifra ni dato personal que permita reconocer a una empresa o a una persona se conserva ni se publica. Lo que se publica de cada prueba son sus resultados, sin datos.
<!-- /chro:estado -->
