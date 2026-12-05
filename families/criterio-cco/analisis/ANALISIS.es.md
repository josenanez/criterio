# Análisis estadístico de las pruebas · familia CCO

Generado por `scripts/analisis_familias.py` desde `tests/evidencias/familias/cco/` · ronda más reciente: 9 · [English](ANALISIS.md)

No se edita a mano: cada cifra sale de la evidencia y el análisis se regenera con cada ronda.

## En una mirada

La ronda más reciente, la 9, parcial, sobre 2 de las 19 entidades del material: 2 de 2 señales sembradas encontradas (margen del 95 %: 34,2–100 %) y 0 de más; 0 de 0 datos extraídos bien (—, margen del 95 %: —); y 1 de 1 entidades de control sin ninguna señal.

Sumando las rondas 1–9, 329 de 337 señales encontradas, 3 de más y 632 de 632 datos bien. Las rondas repiten el mismo material: no son muestras independientes, y el margen se calcula sobre los casos de cada una.

## Qué se probó y cómo

En cada entidad corren el setup y el procesamiento de Augusto y Valeria —los comandos que procesan los documentos y escriben las fichas—, con un tope de tokens fijado antes de empezar, sobre un material que trae su clave aparte, que nadie ve. Los demás comandos calculan sobre esas fichas con el motor, que se prueba con cada cambio del repositorio. Las señales se comparan por su nombre y su clave; la extracción, campo por campo, contra lo que traen los documentos escritos. Las entidades de control no tienen ningún defecto sembrado: cualquier señal en ellas es una falla.

Cobertura: de las señales sembradas, cuántas encontró. Precisión: de las que levantó, cuántas eran correctas. Margen del 95 %: intervalo de confianza de Wilson sobre los casos.

|   |   |
|---|---|
| Rondas | 9; la más reciente, la 9, es parcial |
| Material | Manufactura · México |
| Entidades de control | Control · México |
| Corridas de una entidad | 29 |
| Señales sembradas | 337 |
| Datos calificados | 632 |

## Resultados acumulados · rondas 1–9

| Métrica | Casos | Resultado | Margen del 95 % |
|---|---|---|---|
| Señales · cobertura | 329 de 337 | 97,6 % | 95,3–98,8 % |
| Señales · precisión | 329 de 332 | 99,1 % | 97,3–99,7 % |
| Extracción · datos correctos | 632 de 632 | 100 % | 99,3–100 % |
| Control · sin ninguna señal | 8 de 10 | 80 % | 49–94,4 % |

## Evolución por ronda

![Evolución por ronda](evolucion-es.svg)

Una ronda que no corre todas las entidades es parcial: la primera, pequeña, antes de la completa, o una de verificación, que repite las corridas que un defecto corregido dejó pendientes.

| Ronda | Entidades | Señales · cobertura | Señales · precisión | Extracción | Control sin señales | Tokens | Defectos |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 93,3 % | 98,2 % | 100 % | 3 de 4 | 30,9 M | 3 |
| 2 | 10 | 100 % | 99,2 % | 100 % | 3 de 4 | 30,4 M | 1 |
| 3 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 7 M | 0 |
| 4 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 6,4 M | 0 |
| 5 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 6,2 M | 0 |
| 6 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 7,3 M | 0 |
| 7 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 7 M | 0 |
| 8 | 2 | 100 % | 100 % | — | 1 de 1 | 2,6 M | 0 |
| 9 | 2 | 100 % | 100 % | — | 1 de 1 | 2,7 M | 0 |

## La ronda más reciente · ronda 9

| Métrica | Casos | Resultado | Margen del 95 % |
|---|---|---|---|
| Señales · cobertura | 2 de 2 | 100 % | 34,2–100 % |
| Señales · precisión | 2 de 2 | 100 % | 34,2–100 % |
| Extracción · datos correctos | 0 de 0 | — | — |
| Control · sin ninguna señal | 1 de 1 | 100 % | 20,6–100 % |

## Por industria y país · ronda 9

| Material | Agentes | Señales | De más | Extracción | Tokens |
|---|---|---|---|---|---|
| Manufactura · México | Augusto | 2 de 2 | 0 | 0 de 0 | 1,4 M |
| Control · México | Augusto | 0 de 0 | 0 | 0 de 0 | 1,2 M |

## Lo que falló, uno por uno · rondas 1–9

11 fallas en 29 corridas, cada una con el defecto que la explica: su origen dice si falló el agente o la prueba. Las cifras son las de la calificación original: 0 de esas fallas vinieron de la prueba —el arnés o la clave—, no del agente, y con la prueba corregida se califican como correctas.

| Ronda | Material | Qué | Dónde | Defecto | Origen |
|---|---|---|---|---|---|
| 1 | Control · México | Señal de más | ["commission_differs_from_plan", "comision:2026-10:isabel_mendez"] | — | — |
| 1 | Control · México | Señal de más | ["commission_differs_from_plan", "comision:2026-10:oscar_delgado"] | — | — |
| 1 | Servicios · México | Señal no encontrada | ["close_date_slipped", "corre:OPP-1504"] | — | — |
| 1 | Servicios · México | Señal no encontrada | ["close_date_slipped", "corre:OPP-1526"] | — | — |
| 1 | Servicios · México | Señal no encontrada | ["close_date_slipped", "corre:OPP-1527"] | — | — |
| 1 | Servicios · México | Señal no encontrada | ["close_date_slipped", "corre:OPP-1528"] | — | — |
| 1 | Tecnología · Colombia | Señal no encontrada | ["close_date_slipped", "corre:OPP-1204"] | — | — |
| 1 | Tecnología · Colombia | Señal no encontrada | ["close_date_slipped", "corre:OPP-1226"] | — | — |
| 1 | Tecnología · Colombia | Señal no encontrada | ["close_date_slipped", "corre:OPP-1227"] | — | — |
| 1 | Tecnología · Colombia | Señal no encontrada | ["close_date_slipped", "corre:OPP-1228"] | — | — |
| 2 | Control · Perú | Señal de más | ["stalled_opportunity", "detenida:OPP-2205"] | CCO-4 | Instrucciones del agente |

## Defectos

![Defectos](defectos-es.svg)

4 defectos registrados, cada uno con su origen, su corrección y la corrida que la verificó: 4 verificados y 0 por verificar. 2 vinieron del material, la clave o el arnés de pruebas, no de los agentes.

| Origen | Defectos |
|---|---|
| Arnés de pruebas | 1 |
| Material de prueba | 1 |
| Código | 1 |
| Instrucciones del agente | 1 |

| Agente | Defectos |
|---|---|
| Augusto | 3 |
| Valeria | 1 |

## Consumo y próximo paso

Las 9 rondas usaron 100,5 millones de tokens: 100,5 millones en las corridas calificadas y 0 en las que se repitieron después de corregir un defecto. En promedio, 3,5 millones por entidad.

El material es sintético. Si una versión es estable o de laboratorio lo dice esta evidencia, no su número: estable, con el piso del margen del 95 % en 95 % o más en señales y en datos sobre la corrida más reciente de cada entidad, y ninguna señal en los controles (decisión 0020).

---

La evidencia completa de cada ronda: [`tests/evidencias/familias/cco/`](https://github.com/josenanez/criterio/tree/main/tests/evidencias/familias/cco).
