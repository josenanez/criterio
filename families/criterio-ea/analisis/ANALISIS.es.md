# Análisis estadístico de las pruebas · familia EA

Generado por `scripts/analisis_familias.py` desde `tests/evidencias/familias/ea/` · ronda más reciente: 9 · [English](ANALISIS.md)

No se edita a mano: cada cifra sale de la evidencia y el análisis se regenera con cada ronda.

## En una mirada

La ronda más reciente, la 9, parcial, sobre 2 de las 10 entidades del material: 52 de 52 señales sembradas encontradas (margen del 95 %: 93,1–100 %) y 0 de más; 76 de 76 datos extraídos bien (100 %, margen del 95 %: 95,1–100 %); y 1 de 1 entidades de control sin ninguna señal.

Sumando las rondas 1–9, 603 de 645 señales encontradas, 3 de más y 784 de 789 datos bien. Las rondas repiten el mismo material: no son muestras independientes, y el margen se calcula sobre los casos de cada una.

## Qué se probó y cómo

En cada entidad corren el setup y el procesamiento de Ofelia —los comandos que procesan los documentos y escriben las fichas—, con un tope de tokens fijado antes de empezar, sobre un material que trae su clave aparte, que nadie ve. Los demás comandos calculan sobre esas fichas con el motor, que se prueba con cada cambio del repositorio. Las señales se comparan por su nombre y su clave; la extracción, campo por campo, contra lo que traen los documentos escritos. Las entidades de control no tienen ningún defecto sembrado: cualquier señal en ellas es una falla.

Cobertura: de las señales sembradas, cuántas encontró. Precisión: de las que levantó, cuántas eran correctas. Margen del 95 %: intervalo de confianza de Wilson sobre los casos.

|   |   |
|---|---|
| Rondas | 9; la más reciente, la 9, es parcial |
| Material | Banca · Colombia |
| Entidades de control | Control · Colombia |
| Corridas de una entidad | 27 |
| Señales sembradas | 645 |
| Datos calificados | 789 |

## Resultados acumulados · rondas 1–9

| Métrica | Casos | Resultado | Margen del 95 % |
|---|---|---|---|
| Señales · cobertura | 603 de 645 | 93,5 % | 91,3–95,2 % |
| Señales · precisión | 603 de 606 | 99,5 % | 98,5–99,9 % |
| Extracción · datos correctos | 784 de 789 | 99,4 % | 98,5–99,8 % |
| Control · sin ninguna señal | 8 de 9 | 88,9 % | 56,4–98,1 % |

## Evolución por ronda

![Evolución por ronda](evolucion-es.svg)

Una ronda que no corre todas las entidades es parcial: la primera, pequeña, antes de la completa, o una de verificación, que repite las corridas que un defecto corregido dejó pendientes.

| Ronda | Entidades | Señales · cobertura | Señales · precisión | Extracción | Control sin señales | Tokens | Defectos |
|---|---|---|---|---|---|---|---|
| 1 | 7 | 100 % | 94,7 % | 97,8 % | 3 de 4 | 11,3 M | 8 |
| 2 | 6 | 100 % | 100 % | 99,2 % | 2 de 2 | 9,9 M | 1 |
| 3 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 5,6 M | 0 |
| 4 | 4 | 100 % | 100 % | 100 % | 1 de 1 | 22,4 M | 0 |
| 5 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 5,6 M | 0 |
| 6 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 5,5 M | 0 |
| 7 | 2 | 100 % | 100 % | — | 1 de 1 | 1,9 M | 0 |
| 8 | 2 | 59,6 % | 96,9 % | — | 0 de 0 | 2,4 M | 0 |
| 9 | 3 | 100 % | 100 % | 100 % | 1 de 1 | 6,1 M | 0 |

## La ronda más reciente · ronda 9

| Métrica | Casos | Resultado | Margen del 95 % |
|---|---|---|---|
| Señales · cobertura | 52 de 52 | 100 % | 93,1–100 % |
| Señales · precisión | 52 de 52 | 100 % | 93,1–100 % |
| Extracción · datos correctos | 76 de 76 | 100 % | 95,1–100 % |
| Control · sin ninguna señal | 1 de 1 | 100 % | 20,6–100 % |

## Por industria y país · ronda 9

| Material | Agentes | Señales | De más | Extracción | Tokens |
|---|---|---|---|---|---|
| Banca · Colombia | Ofelia | 52 de 52 | 0 | 51 de 51 | 3,6 M |
| Banca · Colombia | Ofelia | 52 de 52 | 0 | 51 de 51 | 1,3 M |
| Control · Colombia | Ofelia | 0 de 0 | 0 | 25 de 25 | 1,2 M |

## Lo que falló, uno por uno · rondas 1–9

50 fallas en 27 corridas, cada una con el defecto que la explica: su origen dice si falló el agente o la prueba. Las cifras son las de la calificación original: 2 de esas fallas vinieron de la prueba —el arnés o la clave—, no del agente, y con la prueba corregida se califican como correctas.

| Ronda | Material | Qué | Dónde | Defecto | Origen |
|---|---|---|---|---|---|
| 1 | Control · Colombia | Señal de más | ["commitment_overdue", "compromiso:junta-directiva:2026-09-24:C-1"] | — | — |
| 1 | Control · Colombia | Dato calificado como mal | reuniones/junta-directiva-2026-09-24 · commitments | EA-7 | Instrucciones del agente |
| 1 | Control · Colombia | Dato calificado como mal | reuniones/junta-directiva-2026-09-24 · decisions | EA-8 | Instrucciones del agente |
| 1 | Cooperativas · Ecuador | Dato calificado como mal | reuniones/consejo-de-administracion-2026-09-24 · agreements | EA-6 | Instrucciones del agente |
| 2 | Banca · Colombia | Dato calificado como mal | reuniones/comite-de-presidencia-2026-10-05 · decisions | EA-9 | Material de prueba |
| 2 | Cooperativas · Ecuador | Dato calificado como mal | reuniones/comite-de-gerencia-2026-10-05 · decisions | EA-9 | Material de prueba |
| 8 | Banca · Colombia | Señal no encontrada | ["agreement_without_date", "acuerdo-fecha:comite-de-presidencia:2026-10-05:A-10" | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["agreement_without_date", "acuerdo-fecha:comite-de-presidencia:2026-10-05:A-11" | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["agreement_without_date", "acuerdo-fecha:comite-de-presidencia:2026-10-05:A-7"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["agreement_without_date", "acuerdo-fecha:comite-de-presidencia:2026-10-05:A-8"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["agreement_without_date", "acuerdo-fecha:comite-de-presidencia:2026-10-05:A-9"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["agreement_without_date", "acuerdo-fecha:junta-directiva:2026-09-24:A-3"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["agreement_without_owner", "acuerdo-responsable:comite-de-presidencia:2026-10-0 | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["agreement_without_owner", "acuerdo-responsable:comite-de-presidencia:2026-10-0 | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["agreement_without_owner", "acuerdo-responsable:comite-de-presidencia:2026-10-0 | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["agreement_without_owner", "acuerdo-responsable:comite-de-presidencia:2026-10-0 | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["agreement_without_owner", "acuerdo-responsable:comite-de-presidencia:2026-10-0 | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["agreement_without_owner", "acuerdo-responsable:comite-de-presidencia:2026-10-0 | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["agreement_without_owner", "acuerdo-responsable:junta-directiva:2026-09-24:A-2" | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["commitment_overdue", "compromiso:comite-de-presidencia:2026-10-05:C-1"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["commitment_overdue", "compromiso:comite-de-presidencia:2026-10-05:C-2"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["commitment_overdue", "compromiso:comite-de-presidencia:2026-10-05:C-3"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["commitment_overdue", "compromiso:comite-de-presidencia:2026-10-05:C-4"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["commitment_overdue", "compromiso:comite-de-presidencia:2026-10-05:C-5"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["commitment_overdue", "compromiso:comite-de-presidencia:2026-10-05:C-6"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["commitment_overdue", "compromiso:junta-directiva:2026-09-24:C-1"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["commitment_rescheduled", "reprogramado:comite-de-presidencia:2026-10-05:C-7"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["commitment_rescheduled", "reprogramado:comite-de-presidencia:2026-10-05:C-8"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["commitment_rescheduled", "reprogramado:comite-de-presidencia:2026-10-05:C-9"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["commitment_rescheduled", "reprogramado:junta-directiva:2026-09-24:C-2"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["correspondence_unanswered", "correo:2026-10-08-supervisor"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["correspondence_unanswered", "correo:2026-10-14-solicitud-1"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["correspondence_unanswered", "correo:2026-10-15-solicitud-2"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["correspondence_unanswered", "correo:2026-10-16-solicitud-3"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["correspondence_unanswered", "correo:2026-10-17-solicitud-4"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["correspondence_unanswered", "correo:2026-10-18-solicitud-5"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["decision_deadline", "decision:comite-de-presidencia:2026-10-05:D-1"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["decision_deadline", "decision:comite-de-presidencia:2026-10-05:D-2"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["decision_deadline", "decision:junta-directiva:2026-09-24:D-1"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["meeting_during_flight", "vuelo:AV9217:calificadora-1"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["meeting_during_flight", "vuelo:AV9342:gremio-1"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["meeting_while_away", "fuera:2026-10-27:sindicato-1"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["meeting_while_away", "fuera:2026-10-28:principal-1"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["meeting_while_away", "fuera:2026-11-04:riesgos-1"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["trip_not_in_agenda", "viaje-agenda:AV9210:2026-10-27"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["trip_not_in_agenda", "viaje-agenda:AV9341:2026-11-03"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["trip_not_in_agenda", "viaje-agenda:AV9520:2026-10-28"] | — | — |
| 8 | Banca · Colombia | Señal no encontrada | ["trip_not_in_agenda", "viaje-agenda:AV9527:2026-10-28"] | — | — |
| 8 | Banca · Colombia | Señal de más | ["meeting_conflict", "cruce:2026-10-27:calificadora-1|vuelo-AV9217-1"] | — | — |
| 8 | Banca · Colombia | Señal de más | ["meeting_conflict", "cruce:2026-11-05:gremio-1|vuelo-AV9342-1"] | — | — |

## Defectos

![Defectos](defectos-es.svg)

9 defectos registrados, cada uno con su origen, su corrección y la corrida que la verificó: 9 verificados y 0 por verificar. 3 vinieron del material, la clave o el arnés de pruebas, no de los agentes.

| Origen | Defectos |
|---|---|
| Instrucciones del agente | 4 |
| Código | 2 |
| Clave de calificación | 1 |
| Arnés de pruebas | 1 |
| Material de prueba | 1 |

| Agente | Defectos |
|---|---|
| Ofelia | 9 |

## Consumo y próximo paso

Las 9 rondas usaron 71,8 millones de tokens: 70,6 millones en las corridas calificadas y 1,2 en las que se repitieron después de corregir un defecto. En promedio, 2,6 millones por entidad.

El material es sintético. Si una versión es estable o de laboratorio lo dice esta evidencia, no su número: estable, con el piso del margen del 95 % en 95 % o más en señales y en datos sobre la corrida más reciente de cada entidad, y ninguna señal en los controles (decisión 0020).

---

La evidencia completa de cada ronda: [`tests/evidencias/familias/ea/`](https://github.com/josenanez/criterio/tree/main/tests/evidencias/familias/ea).
