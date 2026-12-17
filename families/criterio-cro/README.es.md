<picture><source media="(prefers-color-scheme: dark)" srcset="../../docs/img/marca/es/criterio-cro-oscuro.svg"><img src="../../docs/img/marca/es/criterio-cro-claro.svg" alt="Criterio CRO · Los riesgos" height="48"></picture>

# criterio-cro · la familia de los riesgos

**Dos agentes y un portal, alrededor de sus fichas.** Cada uno extiende a una persona distinta del área de
riesgos —quien responde por el apetito y sus límites y quien responde por los indicadores y los eventos de
pérdida— y comparten la carpeta y el marco de apetito de la entidad: cada uno escribe solo su ficha.

[English](README.md) · [← Criterio](../../README.es.md) · Apache 2.0

![Criterio CRO](../../docs/img/es/cro.png)

---

## Qué hace la familia

El marco de apetito dice cuánto riesgo acepta la junta, y los límites lo vuelven cifras. Entre la
declaración y el comité de riesgos pasan muchos reportes: la exposición de cada área, los indicadores que
avisan antes y la base de eventos de pérdida. Cuando un límite se excede sin que nadie lo trate, casi nunca
es porque faltara el dato: es un reporte que llegó tarde, un aviso sin acción o un evento que se repite y no
está en la matriz. Ese cruce hoy se revisa a mano, reporte por reporte. La familia lo calcula, sobre el
proceso de ISO 31000 (F-01) y, en una entidad vigilada, la norma de su país
([decisión 0035](../../docs/decisions/0035-la-familia-cro.md)).

- **Severo** pone cada exposición que reportan las áreas al lado de su límite y su plan, y dice qué límite
  no tiene dueño o pasó su revisión, qué riesgo alto de la matriz no tiene con qué medirse y si la junta
  revisó la declaración de apetito a tiempo.
- **Casandra** sigue cada indicador clave hasta su umbral y cada evento de pérdida hasta su registro: el
  aviso sin acción, el indicador sin reportar, el evento incompleto o tardío, el que se repite y el que la
  matriz no ve.

## Lo que sigue siendo de las personas

Fijar el apetito, un límite o un umbral, aprobar un exceso, aceptar o calificar un riesgo, cerrar un evento
y calcular el capital o la pérdida esperada. Los agentes dicen qué está fuera y dónde; la decisión es siempre
de la junta, del comité de riesgos y de las áreas.

## La estructura de carpetas recomendada

<!-- cro:carpetas · generado por scripts/familias.py; no se edita a mano -->
Una carpeta por entidad, con su identificación fiscal al inicio del nombre. Dentro, el marco de apetito con la matriz de riesgos, los límites y los indicadores clave; la exposición que reportan las áreas con sus planes de acción; los valores y las acciones de los indicadores; la base de eventos de pérdida, y las actas del comité de riesgos y de la junta.

```
riesgos/
└── <entidad>/
    ├── 00-marco/
    ├── 10-exposicion/
    ├── 20-indicadores/
    ├── 30-eventos/
    ├── 40-actas/
    ├── 50-modelos/
    └── 60-autoevaluacion/
estado-riesgos/
```

**`<entidad>/`** · Lo que el área de riesgos lleva de la entidad

| Carpeta | Qué va | Agente |
|---|---|---|
| `00-marco/` | La declaración de apetito, la política de riesgo operacional con sus plazos, la matriz de riesgos de la segunda línea, los límites del marco y los indicadores clave con sus umbrales | Severo, Casandra |
| `10-exposicion/` | La exposición que reporta cada área contra cada límite, por periodo, con su fecha de reporte, y los planes de acción de los excesos | Severo |
| `20-indicadores/` | El valor de cada indicador clave por periodo y las acciones acordadas sobre los que están en alerta | Casandra |
| `30-eventos/` | La exportación de la base de eventos de pérdida: cada evento con sus fechas, su proceso, su tipo, su causa, su monto y su riesgo | Casandra |
| `40-actas/` | Las actas del comité de riesgos y de la junta, con los excesos aprobados, la revisión de la declaración y las acciones sobre los indicadores | Severo, Casandra |
| `50-modelos/` | El inventario de modelos —de crédito, de fraude, de IA generativa—, con su dueño, su riesgo y su última validación | Severo |
| `60-autoevaluacion/` | La autoevaluación de riesgos y controles: cada control con su riesgo, su calificación y su fecha | Casandra |

**`estado-riesgos/`** · Lo que escriben Severo y Casandra: la configuración, la ficha de cada periodo, los informes y los índices. Ninguna persona lo edita, y ningún agente escribe fuera de aquí.
<!-- /cro:carpetas -->

Un archivo sin el formato esperado no se adivina: se reporta con lo que le falta.

## Instalación de la familia

Necesita Claude Code 2.1.110 o posterior; si algo falla, [la instalación paso a paso](../../docs/instalacion.es.md).

**La familia se instala de una vez.** El plugin `criterio-cro` trae a sus agentes y a Rostrum, y
`/criterio-cro:cro-setup` los configura en orden, en una sola conversación: lo que ya se respondió
no se vuelve a preguntar.

```
/plugin marketplace add josenanez/criterio
/plugin install criterio-cro@criterio
/criterio-cro:cro-setup
```

Después, a cada agente se le pide en tus palabras, sin saber cómo se llama cada comando:
`/criterio-risk-appetite:severo` y `/criterio-risk-events:casandra`
([decisión 0027](../../docs/decisions/0027-cada-agente-se-pide-en-palabras.md)).

## De qué responde cada agente, y dónde está su detalle

<!-- cro:familia-agentes · generado por scripts/familias.py; no se edita a mano -->
| | De qué responde | Lo que nunca hace | Su página | Sus pruebas |
|---|---|---|---|---|
| **Severo** · el apetito por riesgo | La declaración de apetito contra sus límites y cada límite contra la exposición que reportan las áreas: el límite excedido sin plan ni aprobación, el reporte fuera de plazo, el límite sin dueño o con la revisión vencida, el riesgo alto de la matriz sin límite ni indicador y la declaración que la junta no ha revisado en el plazo del marco | No fija ni cambia un límite, no aprueba un exceso, no acepta un riesgo, no calcula capital ni valor en riesgo y no se conecta a un sistema | [criterio-risk-appetite](../../plugins/criterio-risk-appetite/README.es.md) · 9 comandos, 4 skills | [resultados](../../tests/criterio-risk-appetite/RESULTADOS.md) |
| **Casandra** · los indicadores y los eventos | Los indicadores clave de riesgo contra sus umbrales y la base de eventos de pérdida contra sus registros: el indicador en alerta sin acción, el que no se reportó, el evento sin causa, sin monto o sin proceso, el que se registró fuera de plazo, el que se repite en el mismo proceso y el que no está en la matriz de riesgos | No fija un umbral, no califica un riesgo, no calcula una pérdida esperada ni capital, no cierra un evento y no se conecta a un sistema | [criterio-risk-events](../../plugins/criterio-risk-events/README.es.md) · 9 comandos, 4 skills | [resultados](../../tests/criterio-risk-events/RESULTADOS.md) |
| **Rostrum** · el portal | Publicar lo que escriben los agentes donde el equipo lo vea, y recibir la pregunta de quien no abre una carpeta | **No escribe en el estado ni recalcula nada**, y no decide nada | [criterio-server](../../plugins/criterio-server/README.es.md) · 3 comandos, uno para todas las familias | [resultados](../../tests/criterio-server/RESULTADOS.md) |
<!-- /cro:familia-agentes -->

## Cómo se configura y cada cuánto corre cada uno

<!-- cro:configuracion · generado por scripts/familias.py; no se edita a mano -->
| | Severo | Casandra |
|---|---|---|
| **Se instala** | `criterio-risk-appetite` | `criterio-risk-events` |
| **Instancias** | Una por entidad | Una por entidad |
| **Se configura con** | `/criterio-risk-appetite:appetite-setup` | `/criterio-risk-events:events-setup` |
| **Cuánto tarda eso** | Quince minutos | Quince minutos |
| **Qué le tienes que decir** | Entidad y su identificación fiscal, país, el último periodo cerrado y los plazos del marco: los días para reportar la exposición y cada cuántos meses revisa la junta la declaración | Entidad y su identificación fiscal, país, el último periodo cerrado y los plazos de la política: los días para registrar un evento y la ventana en que dos eventos cuentan como repetidos |
| **Dónde queda** | `.criterio/apetito/<entidad>/config.json`, escrito por el comando | `.criterio/eventos/<entidad>/config.json`, escrito por el comando |
| **El que se le pone a un reloj** | `/criterio-risk-appetite:appetite-wake` | `/criterio-risk-events:events-wake` |
| **Qué toca cada día** | Decide si toca procesar el apetito —documentos nuevos o la revisión semanal— o un reporte con señales abiertas, y lo corre; si no toca nada, se calla | Decide si toca procesar los eventos —documentos nuevos o la revisión semanal— o un reporte con señales abiertas, y lo corre; si no toca nada, se calla |
| **Qué lo despierta además del reloj** | Una pregunta que alguien dejó en Rostrum | Una pregunta que alguien dejó en Rostrum |
<!-- /cro:configuracion -->

**Nadie edita un archivo de configuración a mano.** Se dice en la conversación y el comando lo reescribe.
El apetito, los límites, los umbrales y los plazos salen del marco de apetito de la organización.

## Las pruebas de la familia

**Una sola puerta corre todo lo que este repositorio comprueba**, de todas las familias a la vez:

```
python3 scripts/verificar.py
```

Lo propio de la CRO está en [`tests/criterio-cro/`](../../tests/criterio-cro/): material sintético con
una clave que el motor no ve y dos entidades de control, donde cualquier señal es una falla. **Una señal
de más cuenta igual que una de menos.** Qué se siembra y qué no prueba el material, en
[`EVIDENCIA.md`](../../tests/criterio-cro/EVIDENCIA.md).

## Hoja de ruta

<!-- hoja de ruta: generado por scripts/hoja.py desde hoja-de-ruta.json; no se edita a mano -->

La familia crece por incrementos. Cada uno es una versión con su prueba completa y su análisis estadístico publicados, con las mismas métricas, para que la evolución se pueda comparar.

| Versión | Estado | Qué entra | Prueba |
|---|---|---|---|
| 0.1.0 | Liberada | **Severo y Casandra, construidos, con el motor probado**<br>· Los comandos, sus cuatro skills y el motor, con las doce señales: cada exposición contra su límite, el marco y la cobertura de la matriz, de Severo; cada indicador clave contra su umbral y cada evento de pérdida contra su registro, de Casandra<br>· ISO 31000 (F-01) y la regulación de Colombia (F-10), el Perú (F-11) y Brasil (F-12)<br>· Material de banca, seguros y una cooperativa en Colombia, el Perú y Brasil, con dos entidades de control | El motor contra la clave de todo el material, sin una alarma en los controles |
| 0.2.0 | Liberada | **La ronda con los dos agentes**<br>· Las rondas con Severo y Casandra sobre todo el material, con una clave que no ven | Cada agente contra la clave, con el piso de Wilson de la decisión 0020 |
| 1.0.0 | Liberada | **Estable, y el lanzamiento**<br>· La ronda 2 con los dos agentes sobre material ampliado: cada defecto sembrado más de una vez<br>· La extracción, calificada registro por registro<br>· El lanzamiento: estable con la ronda 2, abre su 1.0.0 (decisión 0021) | La ronda 2 en Colombia, Perú y Brasil: 80 de 80 señales, 91 de 91 datos y ningún control con una señal |
| 1.1.0 | Liberada | **México**<br>· Una entidad de la banca en México, con todas las señales sembradas, corrida por Severo y Casandra | La ronda 3 en México: 23 de 23 señales y 17 de 17 datos |
| 1.2.0 | Liberada | **Ecuador**<br>· Una entidad de la banca en Ecuador, con todas las señales sembradas, corrida por Severo y Casandra | La ronda 4 en Ecuador: 23 de 23 señales y 17 de 17 datos |
| 1.3.0 | Liberada | **Chile y Panamá**<br>· Una entidad de los seguros en Chile, con todas las señales sembradas, corrida por Severo y Casandra<br>· Una entidad de la banca en Panamá, con todas las señales sembradas, corrida por Severo y Casandra | La ronda 5 en Chile y Panamá: 46 de 46 señales y 34 de 34 datos |
| 1.4.0 | Liberada | **La energía**<br>· Una entidad de la energía en Chile, con todas las señales sembradas, corrida por Severo y Casandra | La ronda 6 en Chile: 23 de 23 señales y 17 de 17 datos |
| 1.5.0 | Liberada | **La exportación de una herramienta GRC**<br>· La matriz de riesgos, los límites del marco, la exposición de dos cortes, los planes de acción, el tablero de indicadores clave y la base de eventos de una herramienta GRC, leídos sin preguntar desde los encabezados de una exportación real, con sus filas de título<br>· Severo levanta el exceso cuyo plan de acción venció sin cerrarse (breach_plan_overdue), vence la revisión de un límite desde la fecha de la última y cuenta la cobertura que la matriz nombra<br>· Casandra cuenta el plazo de registro en días hábiles con los feriados del país, y la repetición en días, en el mismo proceso, por la misma causa y la misma categoría de Basilea, como lo pide la política<br>· Un solo tablero de indicadores sirve de umbrales, valores y acciones; «sin acción requerida» no cuenta como acción, y un umbral de alerta igual al límite no es una franja de alerta | Severo y Casandra sobre la exportación de una entidad financiera en Colombia: la posición en divisas excedida sin plan, el plan de las vulnerabilidades vencido, el límite sin revisar, el riesgo de los modelos de IA sin límite ni indicador, el indicador sin acción, los dos eventos registrados tarde y el fraude repetido por la misma causa; lo mismo que el analista escribió antes de correr; la prueba de José con exportaciones reales sintetizadas (2026-12-03) |
| 1.6.0 | Liberada | **Más industrias: petróleo y gas, y minería**<br>· Material de prueba de petróleo y gas en Colombia y minería en Colombia, con sus documentos, sus cifras y sus situaciones<br>· La política de riesgos con el vocabulario de una petrolera y de una minera | Severo y Casandra en las 2 entidades: 24 de 24 señales en cada una, ninguna de más |
| 1.7.0 | Liberada | **Los trimestres y la moneda de una exportación GRC**<br>· Los indicadores y la exposición por trimestre («2026-Q3» es septiembre); un indicador no falta en un periodo que no ha cerrado<br>· La moneda en el encabezado («Monto pérdida (ARS)») y el tipo de evento de Basilea<br>· Los límites y los indicadores en un solo catálogo, y la exposición con sus planes: una fila sin plan no es un plan | Severo y Casandra sobre las exportaciones sintetizadas de un banco de Argentina (RSA Archer): 8 de 8 señales, ninguna de más, lo mismo que la clave de la entidad; la prueba de José, fase 3 |
| 1.8.0 | Liberada | **Guatemala, Costa Rica, Paraguay y Honduras: el plan atado a su exceso**<br>· Cada plan atado al exceso que atiende por su fecha de corte; las columnas del requerimiento: riesgo_id, limite_id, kri_id, fecha_corte y monto_perdida_bruta | Los paquetes de la fase 3 de los cuatro países, regenerados: 7 de 7 señales en cada uno contra la clave del analista, ninguna de más, con punto y con coma decimal |
| 1.8.1 | Liberada | **Los paquetes de la fase 3 de cinco países, publicados**<br>· Los paquetes de Argentina, Guatemala, Costa Rica, Paraguay y Honduras como material de prueba, con la configuración y las fichas de cada agente y la clave del analista | 7 de 7 señales en cada uno de los cinco países contra la clave del analista escrita antes de correr, ninguna de más |
| 1.9.0 | Liberada | **El inventario de modelos, incluidos los de IA**<br>· Severo revisa el inventario de modelos —de crédito, de fraude, de IA generativa—: cada modelo en producción con su dueño, su validación dentro del plazo que la política da a su riesgo y una validación independiente de quien lo desarrolló<br>· El comando model-check, con su skill model-inventory | El motor contra la clave de las entidades: 289 señales levantadas, ninguna sin levantar; falta la ronda con el agente |
| 2.0.0 | Liberada | **La autoevaluación contra los eventos**<br>· Casandra cruza la autoevaluación de riesgos y controles con los eventos de pérdida: un control calificado efectivo con pérdidas después de la calificación, y un riesgo de la matriz con eventos que nadie evaluó<br>· El comando rcsa-check, con su skill rcsa-record, y la carpeta 60-autoevaluacion | El motor contra la clave de las entidades del material, con la autoevaluación sembrada; ronda enfocada con los agentes |
| 2.1.0 | Liberada | **El informe en inglés**<br>· Con report.language en en, el motor escribe el reporte en inglés: los textos, las tablas, los nombres de las señales y los estados. Las señales, los montos y las claves no cambian de idioma<br>· El setup toma el idioma de la conversación y lo dice en el resumen; no es una pregunta más | Las evaluaciones del material en inglés, iguales que en español (tests/idioma.py), y una ronda con la sesión en inglés |
| 2.2.0 | Liberada | **La eficiencia en cada comando**<br>· El reloj escribe y deja registrados todos los reportes que tocan en una sola llamada al motor, y del barrido procesa solo lo nuevo<br>· Los barridos y las instalaciones piden el reporte en una sola llamada al motor (reporte --revisar), en lugar de calcular y después reportar<br>· Ninguna prueba corre sin la familia optimizada (decisión 0041), y cada prueba abre un país o una industria (decisión 0040) | El motor, contra el material de la familia (evaluar.py); el costo nuevo se mide en la próxima ronda publicada, contra la línea base |
| Incremento 17 | Siguiente | **COSO y las exportaciones de los sistemas de riesgo**<br>· COSO ERM 2017 y el Capítulo XXXI de la Superintendencia Financiera, verificados en su texto<br>· Las exportaciones de otras herramientas de gestión de riesgos, como Archer o SAP GRC, con los encabezados de una exportación real | Cada exportación procesada contra su clave |

<!-- /hoja de ruta -->

## Los skills de la familia

<!-- cro:skills-familia · generado por scripts/familias.py; no se edita a mano -->
Seis skills distintos entre los dos agentes. **Los que comparten son copias literales, no un módulo importado**: un plugin instalado tiene que correr solo. `scripts/sincronizar.py` las copia y `scripts/sincronizar.py --check` falla si se separan.

| Skill | Severo | Casandra |
|---|:--:|:--:|
| `appetite-record` | ● | · |
| `kri-record` | · | ● |
| `model-inventory` | ● | · |
| `rcsa-record` | · | ● |
| `risk-intake` | ● | ● |
| `risk-policy` | ● | ● |
<!-- /cro:skills-familia -->

## Estado

<!-- cro:estado · generado por scripts/familias.py; no se edita a mano -->
| Agente | Se instala | Su prueba |
|---|---|---|
| **Severo** · El apetito por riesgo | `criterio-risk-appetite` · 9 comandos, 4 skills | El motor, probado; con el agente, todas las entidades del material, hasta la ronda 9 · [resultados](../../tests/criterio-risk-appetite/RESULTADOS.md) |
| **Casandra** · Los indicadores y los eventos | `criterio-risk-events` · 9 comandos, 4 skills | El motor, probado; con el agente, todas las entidades del material, hasta la ronda 9 · [resultados](../../tests/criterio-risk-events/RESULTADOS.md) |
| **Rostrum** · el portal | `criterio-server` · 3 comandos, para todas las familias | — |

Las pruebas usan material sintético construido sobre información real de empresas, anonimizada antes de procesarse: ningún nombre, identificación, cifra ni dato personal que permita reconocer a una empresa o a una persona se conserva ni se publica. Lo que se publica de cada prueba son sus resultados, sin datos.
<!-- /cro:estado -->
