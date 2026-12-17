<picture><source media="(prefers-color-scheme: dark)" srcset="../../docs/img/marca/es/criterio-cmo-oscuro.svg"><img src="../../docs/img/marca/es/criterio-cmo-claro.svg" alt="Criterio CMO · El mercadeo" height="48"></picture>

# criterio-cmo · la familia del mercadeo

**Dos agentes y un portal, alrededor de sus fichas.** Cada uno extiende a una persona distinta del área de
mercadeo —quien responde por lo que la marca anuncia y quien responde por lo que se invierte en las campañas— y
comparten la carpeta y la política de publicidad de la entidad: cada uno escribe solo su ficha.

[English](README.md) · [← Criterio](../../README.es.md) · Apache 2.0

![Criterio CMO](../../docs/img/es/cmo.png)

---

## Qué hace la familia

Una pieza llega a la calle después de pasar por la agencia, el área de mercadeo y legal. Lo que dice obliga
a quien la anuncia, y lo que se paga por ponerla en un medio se factura aparte, contra una campaña. Cuando
una afirmación no tiene con qué sostenerse o una campaña se pasa de su presupuesto, casi nunca es por mala fe:
es un soporte que nadie archivó, una aprobación que llegó tarde o una factura que nadie cruzó con su orden.
Ese cruce hoy se hace a mano, pieza por pieza y factura por factura. La familia lo calcula, sobre el Código de
Publicidad y Comunicaciones de Mercadeo de la ICC (F-01) y los estándares de resultados del MRC (F-02)
([decisión 0036](../../docs/decisions/0036-la-familia-cmo.md)).

- **Lucía** pone cada afirmación de una pieza al lado de su soporte y cada promoción al lado de sus
  condiciones, y dice qué pieza salió sin aprobación o sin identificarse como publicidad y qué base de
  contactos se usó sin autorización.
- **Próspero** pone cada campaña al lado de su presupuesto, su meta, su fecha de fin y sus facturas de
  pauta, y cada resultado del informe al lado de la plataforma.

## Lo que sigue siendo de las personas

Aprobar una pieza, juzgar la creatividad, decir si una afirmación es verdadera, aprobar o ampliar un
presupuesto y decidir cuál de dos cifras es la correcta. Los agentes dicen qué falta y dónde; la decisión es
siempre de legal, del área de mercadeo y de quien firma el informe.

## La estructura de carpetas recomendada

<!-- cmo:carpetas · generado por scripts/familias.py; no se edita a mano -->
Una carpeta por entidad, con su identificación fiscal al inicio del nombre. Dentro, la política de publicidad; las piezas aprobadas con su registro; los soportes de las afirmaciones; las bases de cada promoción; el registro de bases de contactos, y el plan de mercadeo con las facturas de pauta, la exportación de la plataforma y el informe de resultados.

```
mercadeo/
└── <entidad>/
    ├── 00-politica/
    ├── 10-piezas/
    ├── 20-soportes/
    ├── 30-promociones/
    ├── 40-bases/
    └── 50-campanas/
estado-mercadeo/
```

**`<entidad>/`** · Lo que el área de mercadeo lleva de la entidad

| Carpeta | Qué va | Agente |
|---|---|---|
| `00-politica/` | La política de publicidad y de aprobación de piezas, con sus tolerancias; `tarifario` con las tasas, costos y tarifas vigentes | Lucía, Próspero |
| `10-piezas/` | Cada pieza aprobada con su texto y el registro de piezas: su canal, su fecha de publicación, su aprobación y si es pagada a un influenciador; `precios-publicados` con lo que publica cada pieza | Lucía |
| `20-soportes/` | Los soportes de cada afirmación: estudios, mediciones, certificados y comparativos | Lucía |
| `30-promociones/` | Las bases de cada promoción, con su vigencia y sus condiciones de modo y lugar | Lucía |
| `40-bases/` | El registro de bases de contactos: cada base con sus registros, su autorización para mercadeo y su fecha. Nunca los datos de una persona | Lucía |
| `50-campanas/` | El plan de mercadeo con el presupuesto, la meta y la base de cada campaña; las facturas de pauta; la exportación de la plataforma y el informe de resultados, y las conversiones con su campaña | Próspero, Lucía |

**`estado-mercadeo/`** · Lo que escriben Lucía y Próspero: la configuración, la ficha de cada periodo, los informes y los índices. Ninguna persona lo edita, y ningún agente escribe fuera de aquí.
<!-- /cmo:carpetas -->

Un archivo sin el formato esperado no se adivina: se reporta con lo que le falta.

## Instalación de la familia

Necesita Claude Code 2.1.110 o posterior; si algo falla, [la instalación paso a paso](../../docs/instalacion.es.md).

**La familia se instala de una vez.** El plugin `criterio-cmo` trae a sus agentes y a Rostrum, y
`/criterio-cmo:cmo-setup` los configura en orden, en una sola conversación: lo que ya se respondió
no se vuelve a preguntar.

```
/plugin marketplace add josenanez/criterio
/plugin install criterio-cmo@criterio
/criterio-cmo:cmo-setup
```

Después, a cada agente se le pide en tus palabras, sin saber cómo se llama cada comando:
`/criterio-claims:lucia` y `/criterio-campaigns:prospero`
([decisión 0027](../../docs/decisions/0027-cada-agente-se-pide-en-palabras.md)).

## De qué responde cada agente, y dónde está su detalle

<!-- cmo:familia-agentes · generado por scripts/familias.py; no se edita a mano -->
| | De qué responde | Lo que nunca hace | Su página | Sus pruebas |
|---|---|---|---|---|
| **Lucía** · lo que se anuncia | Cada pieza aprobada contra su soporte, cada promoción contra sus condiciones publicadas y cada base de contactos contra su autorización: la afirmación sin soporte, la comparativa sin fuente, la promoción sin vigencia o sin condiciones, la pieza pagada a un influenciador sin identificarse como publicidad, la pieza publicada sin la aprobación de legal y la base usada sin autorización para mercadeo | No aprueba una pieza, no juzga la creatividad, no dice si una afirmación es verdadera, no procesa los datos de una persona y no se conecta a una plataforma | [criterio-claims](../../plugins/criterio-claims/README.es.md) · 9 comandos, 4 skills | [resultados](../../tests/criterio-claims/RESULTADOS.md) |
| **Próspero** · lo que se invierte | El presupuesto de cada campaña contra la pauta facturada y contra su resultado medido: la campaña que pasó su presupuesto, la factura de pauta sin campaña ni orden, la campaña sin meta ni indicador, el resultado reportado que no coincide con la plataforma y la pauta facturada después de la fecha de fin | No aprueba un presupuesto, no juzga una campaña, no decide cuál cifra es la correcta y no se conecta a una plataforma de pauta ni de analítica | [criterio-campaigns](../../plugins/criterio-campaigns/README.es.md) · 9 comandos, 4 skills | [resultados](../../tests/criterio-campaigns/RESULTADOS.md) |
| **Rostrum** · el portal | Publicar lo que escriben los agentes donde el equipo lo vea, y recibir la pregunta de quien no abre una carpeta | **No escribe en el estado ni recalcula nada**, y no decide nada | [criterio-server](../../plugins/criterio-server/README.es.md) · 3 comandos, uno para todas las familias | [resultados](../../tests/criterio-server/RESULTADOS.md) |
<!-- /cmo:familia-agentes -->

## Cómo se configura y cada cuánto corre cada uno

<!-- cmo:configuracion · generado por scripts/familias.py; no se edita a mano -->
| | Lucía | Próspero |
|---|---|---|
| **Se instala** | `criterio-claims` | `criterio-campaigns` |
| **Instancias** | Una por entidad | Una por entidad |
| **Se configura con** | `/criterio-claims:claims-setup` | `/criterio-campaigns:campaigns-setup` |
| **Cuánto tarda eso** | Quince minutos | Quince minutos |
| **Qué le tienes que decir** | Entidad y su identificación fiscal, país y el periodo | Entidad y su identificación fiscal, país, el periodo y las dos tolerancias de la política: sobre el presupuesto y entre un resultado y la plataforma |
| **Dónde queda** | `.criterio/piezas/<entidad>/config.json`, escrito por el comando | `.criterio/campanas/<entidad>/config.json`, escrito por el comando |
| **El que se le pone a un reloj** | `/criterio-claims:claims-wake` | `/criterio-campaigns:campaigns-wake` |
| **Qué toca cada día** | Decide si toca procesar las piezas —documentos nuevos o la revisión semanal— o un reporte con señales abiertas, y lo corre; si no toca nada, se calla | Decide si toca procesar las campañas —documentos nuevos o la revisión semanal— o un reporte con señales abiertas, y lo corre; si no toca nada, se calla |
| **Qué lo despierta además del reloj** | Una pregunta que alguien dejó en Rostrum | Una pregunta que alguien dejó en Rostrum |
<!-- /cmo:configuracion -->

**Nadie edita un archivo de configuración a mano.** Se dice en la conversación y el comando lo reescribe.
Las tolerancias, las metas y quién aprueba cada pieza salen de la política de publicidad de la organización.

## Las pruebas de la familia

**Una sola puerta corre todo lo que este repositorio comprueba**, de todas las familias a la vez:

```
python3 scripts/verificar.py
```

Lo propio de la CMO está en [`tests/criterio-cmo/`](../../tests/criterio-cmo/): material sintético con
una clave que el motor no ve y dos entidades de control, donde cualquier señal es una falla. **Una señal
de más cuenta igual que una de menos.** Qué se siembra y qué no prueba el material, en
[`EVIDENCIA.md`](../../tests/criterio-cmo/EVIDENCIA.md).

## Hoja de ruta

<!-- hoja de ruta: generado por scripts/hoja.py desde hoja-de-ruta.json; no se edita a mano -->

La familia crece por incrementos. Cada uno es una versión con su prueba completa y su análisis estadístico publicados, con las mismas métricas, para que la evolución se pueda comparar.

| Versión | Estado | Qué entra | Prueba |
|---|---|---|---|
| 0.1.0 | Liberada | **Lucía y Próspero, construidos, con el motor probado**<br>· Los comandos, sus cuatro skills y el motor, con las once señales: cada afirmación contra su soporte, cada promoción contra sus condiciones y cada pieza y cada base contra su aprobación, de Lucía; cada campaña contra su presupuesto, su factura, su meta y su resultado en la plataforma, de Próspero<br>· El Código ICC (F-01), los estándares del MRC (F-02) y el Estatuto del Consumidor de Colombia (F-10)<br>· Material de retail en Colombia, banca en el Perú y consumo masivo en México, con dos entidades de control | El motor contra la clave de todo el material, sin una alarma en los controles |
| 0.2.0 | Liberada | **La ronda con los dos agentes**<br>· Las rondas con Lucía y Próspero sobre todo el material, con una clave que no ven | Cada agente contra la clave, con el piso de Wilson de la decisión 0020 |
| 1.0.0 | Liberada | **Estable, y el lanzamiento**<br>· La ronda 2 con los dos agentes sobre material ampliado: cada defecto sembrado más de una vez<br>· La extracción, calificada registro por registro<br>· El lanzamiento: estable con la ronda 2, abre su 1.0.0 (decisión 0021) | La ronda 2 en Colombia, Perú y México: 88 de 88 señales, 380 de 380 datos y ningún control con una señal |
| 1.1.0 | Liberada | **Chile**<br>· Una entidad de los seguros en Chile, con todas las señales sembradas, corrida por Lucía y Próspero | La ronda 3 en Chile: 22 de 22 señales y 76 de 76 datos |
| 1.2.0 | Liberada | **Panamá**<br>· Una entidad del retail en Panamá, con todas las señales sembradas, corrida por Lucía y Próspero | La ronda 4 en Panamá: 22 de 22 señales y 76 de 76 datos |
| 1.3.0 | Liberada | **Brasil, en portugués**<br>· Una entidad del retail en Brasil, en portugués —el registro de piezas, el plano de marketing, las notas fiscais de mídia, las piezas y los regulamentos—, con todas las señales sembradas, corrida por Lucía y Próspero | La ronda 5 en Brasil, en portugués: 22 de 22 señales y 76 de 76 datos |
| 1.4.0 | Liberada | **Ecuador**<br>· Una entidad de la banca en Ecuador, con todas las señales sembradas, corrida por Lucía y Próspero | La ronda 6 en Ecuador: 22 de 22 señales y 76 de 76 datos |
| 1.5.0 | Liberada | **Google Ads, Meta y LinkedIn**<br>· Las exportaciones de rendimiento de Google Ads, Meta y LinkedIn Campaign Manager, las órdenes de compra de la pauta y las audiencias cargadas, desde exportaciones reales<br>· El gasto de la plataforma contra el presupuesto aprobado y contra lo facturado; una audiencia cargada se revisa contra su autorización aunque ninguna campaña la nombre | Lucía y Próspero: las tres plataformas por encima de su orden de compra, lo facturado distinto de lo que registra cada una y 1 audiencia sin consentimiento; exacto contra la clave del analista; la prueba de José con exportaciones reales sintetizadas (2026-12-01) |
| 1.6.0 | Liberada | **Más industrias: telecomunicaciones**<br>· Material de prueba de telecomunicaciones en Colombia, con sus documentos, sus cifras y sus situaciones<br>· El vocabulario de un operador en las tablas, los documentos y los nombres de archivo | Lucía y Próspero: 22 de 22 señales, ninguna de más |
| 1.7.0 | Liberada | **Los precios publicados**<br>· Lucía compara cada tasa, costo o tarifa que publica una pieza con el tarifario vigente el día de la publicación<br>· El comando price-check, con su skill pricing-disclosure | El motor contra la clave de las entidades: 205 señales levantadas, ninguna sin levantar; falta la ronda con el agente |
| 1.8.0 | Liberada | **La atribución de las conversiones**<br>· Próspero atribuye cada conversión a una sola campaña con la regla de la política —la última o la primera interacción— y señala la conversión que dos campañas cuentan como suya y la que no tiene campaña del plan<br>· El comando attribution-check, con su skill attribution-record; campaigns-setup pide la regla | El motor contra la clave de las entidades del material, con las conversiones sembradas; ronda enfocada con los agentes |
| 1.9.0 | Liberada | **El informe en inglés**<br>· Con report.language en en, el motor escribe el reporte en inglés: los textos, las tablas, los nombres de las señales y los estados. Las señales, los montos y las claves no cambian de idioma<br>· El setup toma el idioma de la conversación y lo dice en el resumen; no es una pregunta más | Las evaluaciones del material en inglés, iguales que en español (tests/idioma.py), y una ronda con la sesión en inglés |
| 2.0.0 | Liberada | **Canadá y los primeros paquetes reales**<br>· Canadá y Estados Unidos entran al registro de países<br>· La familia procesa paquetes reales de 12 empresas en 12 países, generados por ellas desde sus sistemas y anonimizados | Paquetes reales de 12 empresas: 360 de 360 situaciones declaradas. Detalle en tests/evidencias/reales |
| 2.1.0 | En curso | **La eficiencia en cada comando**<br>· El reloj escribe y deja registrados todos los reportes que tocan en una sola llamada al motor, y del barrido procesa solo lo nuevo<br>· Los barridos y las instalaciones piden el reporte en una sola llamada al motor (reporte --revisar), en lugar de calcular y después reportar<br>· Ninguna prueba corre sin la familia optimizada (decisión 0041), y cada prueba abre un país o una industria (decisión 0040) | El motor, contra el material de la familia (evaluar.py); el costo nuevo se mide en la próxima ronda publicada, contra la línea base |
| Incremento 15 | Siguiente | **La ley de cada país**<br>· La Ley 2300 de 2023, lo que pide la Ley 1581 para el mercadeo, y la ley de publicidad de México, el Perú y Brasil, verificadas | Su material y su ronda |

<!-- /hoja de ruta -->

## Los skills de la familia

<!-- cmo:skills-familia · generado por scripts/familias.py; no se edita a mano -->
Seis skills distintos entre los dos agentes. **Los que comparten son copias literales, no un módulo importado**: un plugin instalado tiene que correr solo. `scripts/sincronizar.py` las copia y `scripts/sincronizar.py --check` falla si se separan.

| Skill | Lucía | Próspero |
|---|:--:|:--:|
| `attribution-record` | · | ● |
| `claim-record` | ● | · |
| `marketing-intake` | ● | ● |
| `marketing-policy` | ● | ● |
| `pricing-disclosure` | ● | · |
| `result-record` | · | ● |
<!-- /cmo:skills-familia -->

## Estado

<!-- cmo:estado · generado por scripts/familias.py; no se edita a mano -->
| Agente | Se instala | Su prueba |
|---|---|---|
| **Lucía** · Lo que se anuncia | `criterio-claims` · 9 comandos, 4 skills | El motor, probado; con el agente, todas las entidades del material, hasta la ronda 7 · [resultados](../../tests/criterio-claims/RESULTADOS.md) |
| **Próspero** · Lo que se invierte | `criterio-campaigns` · 9 comandos, 4 skills | El motor, probado; con el agente, todas las entidades del material, hasta la ronda 7 · [resultados](../../tests/criterio-campaigns/RESULTADOS.md) |
| **Rostrum** · el portal | `criterio-server` · 3 comandos, para todas las familias | — |

Las pruebas usan material sintético construido sobre información real de empresas, anonimizada antes de procesarse: ningún nombre, identificación, cifra ni dato personal que permita reconocer a una empresa o a una persona se conserva ni se publica. Lo que se publica de cada prueba son sus resultados, sin datos.
<!-- /cmo:estado -->
