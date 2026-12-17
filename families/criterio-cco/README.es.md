<picture><source media="(prefers-color-scheme: dark)" srcset="../../docs/img/marca/es/criterio-cco-oscuro.svg"><img src="../../docs/img/marca/es/criterio-cco-claro.svg" alt="Criterio CCO · El área comercial" height="48"></picture>

# criterio-cco · la familia del área comercial

**Dos agentes y un portal, alrededor de sus fichas.** Cada uno extiende a una persona distinta de
el área comercial —quien responde por el pronóstico y quien responde por lo vendido hasta la
factura—, y cada uno deja su resultado en su ficha, de donde parten el otro, Fidel y Clara.

[English](README.md) · [← Criterio](../../README.es.md) · Apache 2.0

![Criterio CCO](../../docs/img/es/cco.png)

| | |
|---|---|
| **Alcance** | El área comercial de una entidad: el embudo del CRM contra su evidencia, el pronóstico contra lo que lo sostiene, la meta contra lo cerrado, el descuento contra su política, lo ganado contra lo firmado y lo facturado, y la comisión contra el plan |
| **Objetivo** | Que lo que se compromete en el comité comercial tenga detrás los documentos que lo sostienen, y que ninguna venta se quede entre el cierre y la factura |
| **Compuesta por** | [Augusto](../../plugins/criterio-sales/README.es.md) · [Valeria](../../plugins/criterio-revenue/README.es.md) · [Rostrum](../../plugins/criterio-server/README.es.md) |
| **El soporte** | El marco de trabajo que define el rol, el formato de cada exportación del CRM y lo que cuesta hoy a una organización, con su fuente, su año y su muestra: [`FUENTES.es.md`](FUENTES.es.md) |
| **Estado** | Estable, lanzada en su versión 1.0.0: el motor probado sobre material sintético de Colombia, México, Ecuador, Perú y Chile, y los dos agentes, con sus dos rondas. **No se ha probado todavía sobre la documentación de una organización concreta** |
| **Enfoque** | Exportaciones, nunca sistemas: ningún agente se conecta al CRM ni escribe en él |
| **Compromiso** | Generar, difundir y conservar el conocimiento es una obligación profesional |
| **Qué no es** | No reemplaza al responsable comercial ni a su equipo, y no decide por ellos: no fija metas, no aprueba descuentos, no liquida comisiones, no contacta clientes y no califica a quien vende |
| **Licencia** | [Apache 2.0](../../LICENSE) |
| **Qué viene** | Su lanzamiento, que abre la 1.0.0: [la hoja de ruta](#hoja-de-ruta) |

---

## Qué hace la familia

El área comercial tiene dos roles que trabajan sobre las mismas exportaciones del CRM y
responden por cosas distintas, y por eso la familia tiene dos agentes. Llevan nombre de persona
porque **son capacidades extendidas de personas**, y el significado de cada nombre apunta a lo que
hace: **Augusto** —de *augur*, el que lee las señales antes de que pasen— pone el pronóstico al
lado de lo que lo sostiene; **Valeria** —de *valere*, valer— dice lo que vale lo vendido cuando está
firmado y facturado.

**Augusto**, el del pronóstico, pone el embudo al lado de su evidencia: cada oportunidad contra el
documento que exige su etapa —la propuesta enviada, la orden de compra—, las que llevan semanas sin
actividad, las fechas de cierre que se corren una y otra vez, lo comprometido en el comité contra lo
cerrado y lo ponderado con evidencia, y la meta contra lo cerrado al corte. Lo que hoy no hace nadie
y él sí: **revisar todas las oportunidades, no una muestra, contra la evidencia de su etapa**, y
separar lo comprometido que tiene documentos de lo que no.

**Valeria**, la de la venta a la factura, pone cada venta al lado de su política, su contrato y su
factura: el descuento contra el nivel de la matriz que lo aprueba, lo ganado contra el contrato que
firmó Fidel, lo firmado contra la factura que emitió Clara, y la comisión contra lo que da el plan
sobre lo ganado y facturado.

**Cuatro de cada cinco** líderes de ventas y de finanzas no acertaron al menos un pronóstico
trimestral en el último año, y **el 84 %** de los líderes de ventas dice que la analítica comercial
influyó menos de lo esperado; casi la mitad de ellos señala la calidad de los datos. Las cifras, con
su fuente, su año y su muestra, en [`FUENTES.es.md`](FUENTES.es.md).

Países: Colombia y México. **No califica personas**: dice qué oportunidad no tiene evidencia y qué
comisión no es la del plan, nunca quién vende mejor.

---

## Cómo operan los dos

El modelo de lenguaje (LLM) extrae; el código calcula; la decisión —el pronóstico que se compromete,
el descuento que se aprueba, la meta— la toma siempre una persona. **El motor procesa las tablas
directamente** —las exportaciones del CRM con su fecha, el historial de la fecha de cierre, la tabla
de etapas, las metas, la matriz de descuentos, la tabla de cuentas, el plan y la liquidación de
comisiones—, y el agente lleva a la ficha lo que solo trae un documento escrito: cada documento de
evidencia de una oportunidad, el pronóstico comprometido del acta del comité y cada cotización con
su descuento y su aprobación.

**Las exportaciones, desde su fuente.** Salesforce por el nombre de cada campo o su etiqueta;
HubSpot por la etiqueta de cada propiedad; cualquier otro CRM en CSV o Excel con el mapeo de
columnas que deja el setup. Cada campo que se procesa está verificado en su fuente, en
[`FUENTES.es.md`](FUENTES.es.md).

**Automatizados**: procesan los documentos, calculan las señales y preparan cada entregable sin
intervención. **Semiautomatizados** cuando falta un dato que ningún documento trae —de qué CRM sale
la exportación, qué columna trae cada dato, en cuántos días se factura—: entonces le preguntan a la
persona, dicen qué preguntaron y siguen con la respuesta.

## Los dos agentes y sus fichas

Nada se habla con nada directamente. **Cada agente escribe sus fichas, y la ficha es el contrato.**

| Ficha | Una por | Qué lleva | Quién la escribe |
|---|---|---|---|
| Ficha del pronóstico | Entidad y periodo | Cada documento de evidencia de una oportunidad con su tipo, su monto y su fecha, y el pronóstico comprometido del acta del comité | Augusto; el pronóstico, el comité que lo compromete |
| Ficha de lo vendido | Entidad y periodo | Cada cotización o pedido con su precio de lista, su descuento y su aprobación | Valeria; la aprobación, quien la da |

Valeria lee, además, dos fichas que no escribe: **la de cada contrato de Fidel** y **la de cada
cierre de Clara**, con sus facturas emitidas. No vuelve a procesar un contrato ni una factura
electrónica.

Cada dato cita el documento del que sale y su fecha. «No encontrado» es una respuesta válida.

### Las siete invariantes

1. **Cada agente deja su resultado en su ficha, y los demás parten de ella.** También las de Fidel
   y Clara.
2. **Rostrum, el portal, no escribe.** Sirve lo que el motor ya escribió y lo dice con su fecha; no
   recalcula nada. Las comisiones no salen ahí salvo que la configuración lo diga.
3. **Exportaciones, nunca sistemas.** Ningún agente se conecta al CRM, y ninguno escribe en él.
4. **Comprometido y respaldado nunca se fusionan.** Lo que el comité compromete va en la ficha; lo
   que lo sostiene lo calcula el motor, y la diferencia es la señal.
5. **El modelo extrae, el código calcula.** Todo monto, porcentaje, día o conteo de un reporte sale
   de `ventas.py`; si el motor no lo da, no se escribe.
6. **Ningún agente decide.** El pronóstico, el descuento, la meta y la comisión son de una persona.
7. **No califica personas, y no guarda datos de contacto.** La señal es de la oportunidad, no de
   quien la lleva, y la ficha guarda la cuenta, no el correo ni el teléfono de nadie.

## Lo que sigue siendo de las personas

Los dos roles siguen existiendo completos. Esto extiende capacidad; no sustituye función.

> **El insumo de cada agente lo produce el trabajo no delegable de su persona.**

Augusto necesita que el equipo deje la propuesta y la orden de compra de cada oportunidad, y que el
comité comprometa un pronóstico por escrito: sin evidencia no hay contra qué revisar una etapa, y sin
compromiso no hay contra qué comparar el respaldo. Valeria necesita que alguien apruebe cada
descuento por escrito, que la organización lleve su matriz y su plan, y que Fidel y Clara lleven sus
fichas.

**Y ninguno de los dos contacta a un cliente, negocia, aprueba un descuento, fija una meta ni
liquida una comisión.**

## La estructura de carpetas recomendada

Recomendada, no obligatoria ([ADR 0007](../../docs/decisions/0007-estructura-recomendada.md)): los
agentes procesan la carpeta como esté. `sales-setup` y `revenue-setup` comparan lo que encuentran con
esta estructura y, en cada corrida, dicen qué archivo está fuera de su lugar y dónde iría; no crean,
mueven ni renombran nada en los documentos de la organización. La numeración va de diez en diez,
como en las demás familias.

<!-- cco:carpetas · generado por scripts/familias.py; no se edita a mano -->
Una carpeta por entidad, con el NIT o el RFC al inicio del nombre. Dentro, la referencia del área comercial, las exportaciones del CRM con su fecha, el comité, la evidencia de cada oportunidad, las cotizaciones y las liquidaciones de comisiones.

```
comercial/
└── <entidad>/
    ├── 00-referencia/
    ├── 10-crm/
    ├── 20-comite/
    ├── 30-evidencia/
    ├── 40-cotizaciones/
    ├── 50-comisiones/
    ├── 60-facturacion/
    └── 70-clientes/
estado-comercial/
```

**`<entidad>/`** · Lo que la organización lleva para todal área comercial

| Carpeta | Qué va | Agente |
|---|---|---|
| `00-referencia/` | La tabla de etapas —el documento que exige cada una y su probabilidad—, las metas del año, la matriz de descuentos, el plan de comisiones y la tabla de cuentas con la identificación de cada cliente; `lista-precios` con el precio vigente de cada producto | Augusto, Valeria |
| `10-crm/` | Las exportaciones de oportunidades del CRM, en CSV o Excel, con la fecha de la exportación en el nombre, y el historial de la fecha de cierre si el CRM lo exporta | Augusto, Valeria |
| `20-comite/` | Las actas y los paquetes del comité comercial, con el pronóstico que se compromete para el periodo | Augusto |
| `30-evidencia/` | Las propuestas enviadas, las órdenes de compra y las actas de aceptación, con el id de la oportunidad al inicio del nombre | Augusto |
| `40-cotizaciones/` | Las cotizaciones y los pedidos con su precio, su descuento y su aprobación, con el id de la cotización al inicio del nombre | Valeria |
| `50-comisiones/` | La liquidación de comisiones de cada periodo, con el periodo en el nombre | Valeria |
| `60-facturacion/` | Las líneas facturadas del periodo, con producto, cantidad, precio unitario y descuento | Valeria |
| `70-clientes/` | Los clientes perdidos: cada cuenta con la fecha en que se perdió y su motivo | Augusto |

**`estado-comercial/`** · Lo que escriben Augusto y Valeria: la configuración, la ficha de cada periodo, los informes y los índices. Ninguna persona lo edita, y ningún agente escribe fuera de aquí.
<!-- /cco:carpetas -->

Un archivo sin el formato esperado no se adivina: se reporta con lo que le falta.

## Instalación de la familia

Necesita Claude Code 2.1.110 o posterior; si algo falla, [la instalación paso a paso](../../docs/instalacion.es.md).

**La familia se instala de una vez.** El plugin `criterio-cco` trae a sus agentes y a Rostrum, y
`/criterio-cco:cco-setup` los configura en orden, en una sola conversación: lo que ya se respondió
no se vuelve a preguntar.

```
/plugin marketplace add josenanez/criterio
/plugin install criterio-cco@criterio
/criterio-cco:cco-setup
```

Después, a cada agente se le pide en tus palabras, sin saber cómo se llama cada comando: `/criterio-sales:augusto`, `/criterio-revenue:valeria`
([decisión 0027](../../docs/decisions/0027-cada-agente-se-pide-en-palabras.md)).

**Si solo necesitas un agente**, se instala solo y basta su propio setup:

```
/plugin install criterio-sales@criterio           si respondes por el pronóstico
/plugin install criterio-revenue@criterio         si respondes por la venta hasta la factura
```

Después de instalar, cada agente tiene su propio comando de instalación que mira la carpeta, reconoce
cada exportación del CRM, hace las preguntas que ningún documento responde y produce un primer
resultado. **Nadie edita un archivo de configuración a mano.** Y si instalas los dos, se encuentran
solos: comparten el estado de la entidad, y cada uno escribe solo lo suyo.

## De qué responde cada agente, y dónde está su detalle

Lo mismo para cada pieza: de qué responde, qué no hace, y dónde está todo su detalle. **Cada página
de agente se lee sola.**

<!-- cco:familia-agentes · generado por scripts/familias.py; no se edita a mano -->
| | De qué responde | Lo que nunca hace | Su página | Sus pruebas |
|---|---|---|---|---|
| **Augusto** · el pronóstico | El embudo contra su evidencia y el pronóstico contra lo que lo sostiene: cada oportunidad contra el documento que exige su etapa, las detenidas, los cierres que se corren, lo comprometido contra lo ponderado con evidencia y la meta contra lo cerrado | No escribe en el CRM, no contacta a un cliente, no fija ni cambia una meta y no califica a las personas del equipo: dice qué oportunidad no tiene evidencia, no quién vende mejor | [criterio-sales](../../plugins/criterio-sales/README.es.md) · 9 comandos, 5 skills | [resultados](../../tests/criterio-sales/RESULTADOS.md) |
| **Valeria** · de la venta a la factura | El precio y el descuento contra su política, y lo ganado contra lo firmado y lo facturado: cada descuento contra el nivel que lo aprueba, cada venta ganada contra su contrato en las fichas de Fidel, cada contrato firmado contra su factura en las de Clara, y cada comisión contra el plan | No escribe en el CRM, no aprueba un descuento ni una excepción de precio y no liquida ni corrige una comisión: dice dónde la liquidación no es la del plan | [criterio-revenue](../../plugins/criterio-revenue/README.es.md) · 9 comandos, 7 skills | [resultados](../../tests/criterio-revenue/RESULTADOS.md) |
| **Rostrum** · el portal | Publicar lo que escriben los agentes donde el equipo lo vea, y recibir la pregunta de quien no abre una carpeta | **No escribe en el estado ni recalcula nada**, y no decide nada | [criterio-server](../../plugins/criterio-server/README.es.md) · 3 comandos, uno para todas las familias | [resultados](../../tests/criterio-server/RESULTADOS.md) |
<!-- /cco:familia-agentes -->

Su entrada, su proceso y su reporte, con las señales que calcula el motor, en el
[diseño de la familia](DISENO.es.md); y las respuestas a lo que más se pregunta, en las
[preguntas frecuentes](PREGUNTAS.es.md).

## En Rostrum, el portal de todas las familias

**Un director comercial no abre una carpeta de archivos**: abre un enlace. Para eso está
**Rostrum**, `criterio-server`, que sirve a la CCO junto con las demás familias, sin que el servidor
sepa nada de ventas ([ADR 0010](../../docs/decisions/0010-rostrum-plugin-propio.md)).
`/criterio-sales:sales-setup` y `/criterio-revenue:revenue-setup` dejan su configuración en
`.criterio/comercial/<entidad>/` y `.criterio/ingresos/<entidad>/`, con la carpeta comercial marcada
con `_CRITERIO_COMERCIAL.txt`, y `/criterio-server:server-setup` las suma al mapa. **El reporte de
comisiones no se publica** salvo que la configuración de Valeria lo diga: es la remuneración de
personas identificables (ADR 0019).

## Cómo se configura y cada cuánto corre cada uno

<!-- cco:configuracion · generado por scripts/familias.py; no se edita a mano -->
| | Augusto | Valeria |
|---|---|---|
| **Se instala** | `criterio-sales` | `criterio-revenue` |
| **Instancias** | Una por entidad | Una por entidad |
| **Se configura con** | `/criterio-sales:sales-setup` | `/criterio-revenue:revenue-setup` |
| **Cuánto tarda eso** | Quince minutos | Quince minutos |
| **Qué le tienes que decir** | Entidad y su identificación fiscal, país, el periodo, de qué CRM sale la exportación de `10-crm/` —Salesforce, HubSpot, Dynamics 365, Zoho u otro, en CSV o Excel— y, si es otro, qué columna trae cada dato, la tabla de etapas de `00-referencia/` con el documento que exige cada una y su probabilidad, cuántos días sin actividad detienen una oportunidad y cuántas veces puede correrse un cierre | Entidad y su identificación fiscal, país, el periodo, la matriz de descuentos, el plan de comisiones y la tabla de cuentas de `00-referencia/`, dónde están las fichas de los contratos de Fidel y las de la facturación de Clara, y en cuántos días se factura un contrato firmado |
| **Dónde queda** | `.criterio/comercial/<entidad>/config.json`, escrito por el comando | `.criterio/ingresos/<entidad>/config.json`, escrito por el comando |
| **El que se le pone a un reloj** | `/criterio-sales:sales-wake` | `/criterio-revenue:revenue-wake` |
| **Qué toca cada día** | Decide qué toca: una exportación nueva en `10-crm/`, un acta nueva del comité, el cierre del periodo que se acerca y una revisión semanal | Decide qué toca: cotizaciones nuevas, una oportunidad ganada sin contrato ni factura cuando vence su plazo, la liquidación del periodo cuando llega y una revisión semanal |
| **Qué lo despierta además del reloj** | Una pregunta que alguien dejó en Rostrum | Una pregunta que alguien dejó en Rostrum |
<!-- /cco:configuracion -->

**Nadie edita un archivo de configuración a mano.** Se dice en la conversación y el comando lo
reescribe. Cada plugin trae su `scripts/config.example.json` para ver la forma completa; los días
sin actividad, las veces que se puede correr un cierre, las tolerancias y el plazo de facturación son
configuración de cada organización, no norma.

### Los dos se callan cuando no hay nada

Los dos comandos de reloj no producen nada cuando no toca nada, y entonces la salida es una línea.
Con una pregunta abierta en Rostrum nunca se callan: la responden primero.

## Las pruebas de la familia

**Una sola puerta corre todo lo que este repositorio comprueba**, de todas las familias a la vez:

```
python3 scripts/verificar.py
```

Lo propio de la CCO está en [`tests/criterio-cco/`](../../tests/criterio-cco/): material sintético de
Colombia y México —una exportación de Salesforce, una de HubSpot y una de CSV con su mapeo— con una
clave que el motor no ve, y una entidad de control por país, donde cualquier señal es una falla.
Cada una de las nueve señales se siembra al menos una vez, y las fichas de Fidel y de Clara de cada
entidad vienen en el material. `evaluar.py` corre el motor de Augusto y el de Valeria y compara cada
señal por su nombre y su clave: **una de más cuenta igual que una de menos.** Qué se siembra y qué no
prueba el material, en [`EVIDENCIA.md`](../../tests/criterio-cco/EVIDENCIA.md).

## Hoja de ruta

<!-- hoja de ruta: generado por scripts/hoja.py desde hoja-de-ruta.json; no se edita a mano -->

La familia crece por incrementos. Cada uno es una versión con su prueba completa y su análisis estadístico publicados, con las mismas métricas, para que la evolución se pueda comparar.

| Versión | Estado | Qué entra | Prueba |
|---|---|---|---|
| 0.1.0 | Liberada | **Augusto y Valeria, construidos, con el motor probado**<br>· Los comandos, sus skills y el motor, con las nueve señales: el embudo, el pronóstico y la meta de Augusto; el descuento, el contrato, la factura y la comisión de Valeria<br>· Las exportaciones de Salesforce y de HubSpot, y cualquier CSV o Excel con su mapeo de columnas<br>· Lo ganado contra los contratos de Fidel y lo firmado contra las facturas de Clara, por sus fichas<br>· Colombia y México, con entidades de control | El motor contra la clave de todo el material: seis entidades de Colombia y México, con sus controles |
| 0.2.0 | Liberada | **La ronda completa con los agentes**<br>· Augusto y Valeria corren sus comandos sobre todas las entidades del material, con una clave que no ven<br>· El material siembra al menos 73 señales: lo que pide un piso del 95 % sin fallas (decisión 0020)<br>· Cada defecto que encuentre la ronda, con su corrección y su verificación | La ronda 1 con los dos agentes sobre las seis entidades del material: 72 de 80 señales sembradas y 30 de 30 datos en la primera corrida, con dos señales de más en un control, y 80 de 80 sin ninguna de más después de verificar las correcciones; los tres defectos que encontró, con su corrección y su verificación |
| 0.3.0 | Liberada | **Ecuador, Perú y Chile, y Microsoft Dynamics y Zoho**<br>· Los tres países que ya están en el registro de países, con su material y su ronda<br>· Las exportaciones de Microsoft Dynamics y de Zoho, cada una desde su fuente verificada | La ronda 2 con los dos agentes sobre las nueve entidades de Ecuador, Perú y Chile, tres con Dynamics y tres con Zoho: 117 de 117 señales sembradas y 45 de 45 datos en la primera corrida, con una señal de más en un control; el defecto que encontró, en las instrucciones, con su corrección y su verificación |
| 1.0.0 | Liberada | **El lanzamiento: la 1.0.0**<br>· La familia se lanza estable, con sus rondas 1 y 2: la semana de su lanzamiento su versión es la 1.0.0 (decisión 0021) | Las rondas 1 y 2 con los dos agentes: 197 señales y 75 datos, con un piso del 98,0 % en las señales y del 95,1 % en los datos |
| 1.1.0 | Liberada | **La familia de una vez, y cada agente en palabras**<br>· La familia se instala con un solo plugin, criterio-cco, que trae a sus agentes y a Rostrum (decisión 0026)<br>· Su setup configura a todos en una sola conversación, sin volver a preguntar lo que ya se respondió<br>· A cada agente se le pide en palabras, por su nombre, y corre el comando que lo resuelve (decisión 0027) | La verificación completa; la elección del comando, en la prueba de las entradas |
| 1.2.0 | Liberada | **El reloj, con un sí**<br>· Al final del setup de la familia, una sola tarea programada que corre lo que toca hoy a cada agente, los días hábiles a las 7:00 como propuesta (decisión 0028)<br>· En Cowork, una tarea de la app; en Claude Code, el programador del equipo; en los dos, solo con un sí explícito<br>· La tarea solo procesa y escribe en el estado; no envía nada<br>· El comando del reloj de cada agente, bien nombrado en la página de la familia: decía share-findings | La verificación completa; el reloj, en la prueba de la versión |
| 1.3.0 | Liberada | **Más rápida y más liviana**<br>· El reloj por el camino corto: si no toca nada, el motor deja la corrida registrada en una sola llamada (decisión 0032)<br>· Los reportes que presentan lo que el motor ya calculó corren con un modelo más pequeño<br>· Rostrum dice cuántos tokens usa cada agente, comando por comando: los de esta organización, solo con un sí, y los de las pruebas | La ronda 3 con Augusto y Valeria y todos sus comandos sobre manufactura de México: 20 de 20 señales y 5 de 5 datos, ninguna de más |
| 1.5.0 | Liberada | **Panamá**<br>· Una entidad del retail en Panamá, con todas las señales sembradas, corrida por Augusto y Valeria | La ronda 4 en Panamá: 18 de 18 señales y 5 de 5 datos |
| 1.6.0 | Liberada | **Brasil, en portugués**<br>· Una entidad de la tecnología en Brasil, en portugués —las tablas de referencia, las etapas del CRM, las propuestas, los pedidos de compra y las cotizaciones—, con todas las señales sembradas, corrida por Augusto y Valeria | La ronda 5 en Brasil, en portugués: 23 de 23 señales y 5 de 5 datos |
| 1.7.0 | Liberada | **Más industrias: logística y telecomunicaciones**<br>· Material de prueba de logística en Panamá y telecomunicaciones en Ecuador, con sus documentos, sus cifras y sus situaciones | Augusto y Valeria en las 2 entidades: 18 de 18 señales en cada una, ninguna de más |
| 1.8.0 | Liberada | **El precio contra la lista**<br>· Valeria compara cada línea facturada con la lista de precios vigente en la fecha de la factura, con el descuento de la línea<br>· El comando price-list-check, con su skill price-list | El motor contra la clave de las entidades: 282 señales levantadas, ninguna de más y ninguna sin levantar; falta la ronda con el agente |
| 1.9.0 | Liberada | **Los clientes perdidos**<br>· Augusto cruza los clientes perdidos con el embudo: el cliente perdido que sigue con oportunidades abiertas, que el pronóstico cuenta, y el que no tiene motivo registrado<br>· El comando churn-check, con su skill churn-record, y la carpeta 70-clientes | El motor contra la clave de las entidades del material, con los clientes perdidos sembrados; ronda enfocada con los agentes |
| 2.0.0 | Liberada | **El informe en inglés**<br>· Con report.language en en, el motor escribe el reporte en inglés: los textos, las tablas, los nombres de las señales y los estados. Las señales, los montos y las claves no cambian de idioma<br>· El setup toma el idioma de la conversación y lo dice en el resumen; no es una pregunta más | Las evaluaciones del material en inglés, iguales que en español (tests/idioma.py), y una ronda con la sesión en inglés |
| 2.1.0 | En curso | **La eficiencia en cada comando**<br>· El reloj escribe y deja registrados todos los reportes que tocan en una sola llamada al motor, y del barrido procesa solo lo nuevo<br>· Los barridos y las instalaciones piden el reporte en una sola llamada al motor (reporte --revisar), en lugar de calcular y después reportar<br>· Ninguna prueba corre sin la familia optimizada (decisión 0041), y cada prueba abre un país o una industria (decisión 0040) | El motor, contra el material de la familia (evaluar.py); el costo nuevo se mide en la próxima ronda publicada, contra la línea base |

<!-- /hoja de ruta -->

## Los diez skills de la familia

<!-- cco:skills-familia · generado por scripts/familias.py; no se edita a mano -->
Diez skills distintos entre los dos agentes. **Los que comparten son copias literales, no un módulo importado**: un plugin instalado tiene que correr solo. `scripts/sincronizar.py` las copia y `scripts/sincronizar.py --check` falla si se separan.

| Skill | Augusto | Valeria |
|---|:--:|:--:|
| `churn-record` | ● | · |
| `commission-plan` | · | ● |
| `crm-exports` | ● | ● |
| `deal-record` | · | ● |
| `discount-policy` | · | ● |
| `forecast-backing` | ● | · |
| `pipeline-record` | ● | · |
| `price-list` | · | ● |
| `sales-intake` | ● | ● |
| `won-to-cash` | · | ● |
<!-- /cco:skills-familia -->

## Estado

**Los dos son estables.** Su versión 1.0.0, la del lanzamiento (decisión 0021), trae el motor, que pasa
su prueba determinista sobre todo el material, y las dos rondas con los agentes sobre el mismo material,
con una clave que no ven: el piso del margen del 95 % es 98,0 % en señales y 95,1 % en datos.
Laboratorio o estable lo dice la evidencia (decisión 0020).

<!-- cco:estado · generado por scripts/familias.py; no se edita a mano -->
| Agente | Se instala | Su prueba |
|---|---|---|
| **Augusto** · El pronóstico | `criterio-sales` · 9 comandos, 5 skills | El motor, probado; con el agente, todas las entidades del material, hasta la ronda 7 · [resultados](../../tests/criterio-sales/RESULTADOS.md) |
| **Valeria** · De la venta a la factura | `criterio-revenue` · 9 comandos, 7 skills | El motor, probado; con la agente, todas las entidades del material, hasta la ronda 7 · [resultados](../../tests/criterio-revenue/RESULTADOS.md) |
| **Rostrum** · el portal | `criterio-server` · 3 comandos, para todas las familias | — |

Las pruebas usan material sintético construido sobre información real de empresas, anonimizada antes de procesarse: ningún nombre, identificación, cifra ni dato personal que permita reconocer a una empresa o a una persona se conserva ni se publica. Lo que se publica de cada prueba son sus resultados, sin datos.
<!-- /cco:estado -->

Las decisiones que siguen abiertas, en el [diseño](DISENO.es.md#decisiones-abiertas).
