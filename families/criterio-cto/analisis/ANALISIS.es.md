# Análisis estadístico de las pruebas · familia CTO

Generado por `scripts/analisis_familias.py` desde `tests/evidencias/familias/cto/` · ronda más reciente: 10 · [English](ANALISIS.md)

No se edita a mano: cada cifra sale de la evidencia y el análisis se regenera con cada ronda.

## En una mirada

La ronda más reciente, la 10, parcial, sobre 1 de las 18 entidades del material: 19 de 19 señales sembradas encontradas (margen del 95 %: 83,1–100 %) y 0 de más; 0 de 0 datos extraídos bien (—, margen del 95 %: —); y 0 de 0 entidades de control sin ninguna señal.

Sumando las rondas 1–10, 429 de 429 señales encontradas, 0 de más y 1060 de 1060 datos bien. Las rondas repiten el mismo material: no son muestras independientes, y el margen se calcula sobre los casos de cada una.

## Qué se probó y cómo

En cada entidad corren el setup y el procesamiento de Fausto y Domingo —los comandos que procesan los documentos y escriben las fichas—, con un tope de tokens fijado antes de empezar, sobre un material que trae su clave aparte, que nadie ve. Los demás comandos calculan sobre esas fichas con el motor, que se prueba con cada cambio del repositorio. Las señales se comparan por su nombre y su clave; la extracción, campo por campo, contra lo que traen los documentos escritos. Las entidades de control no tienen ningún defecto sembrado: cualquier señal en ellas es una falla.

Cobertura: de las señales sembradas, cuántas encontró. Precisión: de las que levantó, cuántas eran correctas. Margen del 95 %: intervalo de confianza de Wilson sobre los casos.

|   |   |
|---|---|
| Rondas | 10; la más reciente, la 10, es parcial |
| Material | Banca · Colombia |
| Entidades de control |  |
| Corridas de una entidad | 21 |
| Señales sembradas | 429 |
| Datos calificados | 1060 |

## Resultados acumulados · rondas 1–10

| Métrica | Casos | Resultado | Margen del 95 % |
|---|---|---|---|
| Señales · cobertura | 429 de 429 | 100 % | 99,1–100 % |
| Señales · precisión | 429 de 429 | 100 % | 99,1–100 % |
| Extracción · datos correctos | 1060 de 1060 | 100 % | 99,6–100 % |
| Control · sin ninguna señal | 3 de 3 | 100 % | 43,8–100 % |

## Evolución por ronda

![Evolución por ronda](evolucion-es.svg)

Una ronda que no corre todas las entidades es parcial: la primera, pequeña, antes de la completa, o una de verificación, que repite las corridas que un defecto corregido dejó pendientes.

| Ronda | Entidades | Señales · cobertura | Señales · precisión | Extracción | Control sin señales | Tokens | Defectos |
|---|---|---|---|---|---|---|---|
| 1 | 5 | 100 % | 100 % | 100 % | 2 de 2 | 34,5 M | 1 |
| 2 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 6,6 M | 0 |
| 3 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 6,9 M | 0 |
| 4 | 2 | 100 % | 100 % | 100 % | 0 de 0 | 14,1 M | 0 |
| 5 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 7 M | 0 |
| 6 | 3 | 100 % | 100 % | 100 % | 0 de 0 | 20,7 M | 0 |
| 7 | 3 | 100 % | 100 % | 100 % | 0 de 0 | 20,7 M | 0 |
| 8 | 2 | 100 % | 100 % | 100 % | 0 de 0 | 14,5 M | 0 |
| 9 | 2 | 100 % | 100 % | — | 1 de 1 | 4,5 M | 2 |
| 10 | 1 | 100 % | 100 % | — | 0 de 0 | 1 M | 0 |

## La ronda más reciente · ronda 10

| Métrica | Casos | Resultado | Margen del 95 % |
|---|---|---|---|
| Señales · cobertura | 19 de 19 | 100 % | 83,1–100 % |
| Señales · precisión | 19 de 19 | 100 % | 83,1–100 % |
| Extracción · datos correctos | 0 de 0 | — | — |
| Control · sin ninguna señal | 0 de 0 | — | — |

## Por industria y país · ronda 10

| Material | Agentes | Señales | De más | Extracción | Tokens |
|---|---|---|---|---|---|
| Banca · Colombia | Fausto | 19 de 19 | 0 | 0 de 0 | 1 M |

## Lo que falló, uno por uno · rondas 1–10

Ninguna falla.

| Ronda | Material | Qué | Dónde | Defecto | Origen |
|---|---|---|---|---|---|

## Defectos

![Defectos](defectos-es.svg)

3 defectos registrados, cada uno con su origen, su corrección y la corrida que la verificó: 3 verificados y 0 por verificar. 1 vinieron del material, la clave o el arnés de pruebas, no de los agentes.

| Origen | Defectos |
|---|---|
| Instrucciones del agente | 2 |
| Material de prueba | 1 |

| Agente | Defectos |
|---|---|
| Fausto | 3 |

## Consumo y próximo paso

Las 10 rondas usaron 138,3 millones de tokens: 130,5 millones en las corridas calificadas y 7,7 en las que se repitieron después de corregir un defecto. En promedio, 6,2 millones por entidad.

El material es sintético. Si una versión es estable o de laboratorio lo dice esta evidencia, no su número: estable, con el piso del margen del 95 % en 95 % o más en señales y en datos sobre la corrida más reciente de cada entidad, y ninguna señal en los controles (decisión 0020).

---

La evidencia completa de cada ronda: [`tests/evidencias/familias/cto/`](https://github.com/josenanez/criterio/tree/main/tests/evidencias/familias/cto).
