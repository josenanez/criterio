# Análisis estadístico de las pruebas · familia CISO

Generado por `scripts/analisis_familias.py` desde `tests/evidencias/familias/ciso/` · ronda más reciente: 15 · [English](ANALISIS.md)

No se edita a mano: cada cifra sale de la evidencia y el análisis se regenera con cada ronda.

## En una mirada

La ronda más reciente, la 15, parcial, sobre 2 de las 26 entidades del material: 10 de 10 señales sembradas encontradas (margen del 95 %: 72,2–100 %) y 0 de más; 0 de 0 datos extraídos bien (—, margen del 95 %: —); y 1 de 1 entidades de control sin ninguna señal.

Sumando las rondas 1–15, 540 de 540 señales encontradas, 0 de más y 1365 de 1365 datos bien. Las rondas repiten el mismo material: no son muestras independientes, y el margen se calcula sobre los casos de cada una.

## Qué se probó y cómo

En cada entidad corren el setup y el procesamiento de Alexis, Guillermo y Amparo —los comandos que procesan los documentos y escriben las fichas—, con un tope de tokens fijado antes de empezar, sobre un material que trae su clave aparte, que nadie ve. Los demás comandos calculan sobre esas fichas con el motor, que se prueba con cada cambio del repositorio. Las señales se comparan por su nombre y su clave; la extracción, campo por campo, contra lo que traen los documentos escritos. Las entidades de control no tienen ningún defecto sembrado: cualquier señal en ellas es una falla.

Cobertura: de las señales sembradas, cuántas encontró. Precisión: de las que levantó, cuántas eran correctas. Margen del 95 %: intervalo de confianza de Wilson sobre los casos.

|   |   |
|---|---|
| Rondas | 15; la más reciente, la 15, es parcial |
| Material | Banca · Colombia |
| Entidades de control | Control · Colombia |
| Corridas de una entidad | 39 |
| Señales sembradas | 540 |
| Datos calificados | 1365 |

## Resultados acumulados · rondas 1–15

| Métrica | Casos | Resultado | Margen del 95 % |
|---|---|---|---|
| Señales · cobertura | 540 de 540 | 100 % | 99,2–100 % |
| Señales · precisión | 540 de 540 | 100 % | 99,2–100 % |
| Extracción · datos correctos | 1365 de 1365 | 100 % | 99,7–100 % |
| Control · sin ninguna señal | 8 de 8 | 100 % | 67,5–100 % |

## Evolución por ronda

![Evolución por ronda](evolucion-es.svg)

Una ronda que no corre todas las entidades es parcial: la primera, pequeña, antes de la completa, o una de verificación, que repite las corridas que un defecto corregido dejó pendientes.

| Ronda | Entidades | Señales · cobertura | Señales · precisión | Extracción | Control sin señales | Tokens | Defectos |
|---|---|---|---|---|---|---|---|
| 1 | 6 | 100 % | 100 % | 100 % | 2 de 2 | 31,9 M | 4 |
| 2 | 4 | 100 % | 100 % | 100 % | 2 de 2 | 20,1 M | 0 |
| 3 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 11,4 M | 0 |
| 4 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 11,2 M | 0 |
| 5 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 11,3 M | 0 |
| 6 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 11,6 M | 0 |
| 7 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 11,9 M | 0 |
| 8 | 2 | 100 % | 100 % | 100 % | 0 de 0 | 22,3 M | 0 |
| 9 | 4 | 100 % | 100 % | 100 % | 0 de 0 | 45,1 M | 0 |
| 10 | 5 | 100 % | 100 % | — | 0 de 0 | 59,8 M | 1 |
| 11 | 2 | 100 % | 100 % | — | 1 de 1 | 4,9 M | 0 |
| 12 | 3 | 100 % | 100 % | — | 1 de 1 | 4,8 M | 0 |
| 13 | 1 | 100 % | 100 % | — | 0 de 0 | 1,6 M | 0 |
| 14 | 4 | 100 % | 100 % | — | 1 de 1 | 16,1 M | 0 |
| 15 | 3 | 100 % | 100 % | — | 1 de 1 | 11,6 M | 0 |

## La ronda más reciente · ronda 15

| Métrica | Casos | Resultado | Margen del 95 % |
|---|---|---|---|
| Señales · cobertura | 10 de 10 | 100 % | 72,2–100 % |
| Señales · precisión | 10 de 10 | 100 % | 72,2–100 % |
| Extracción · datos correctos | 0 de 0 | — | — |
| Control · sin ninguna señal | 1 de 1 | 100 % | 20,6–100 % |

## Por industria y país · ronda 15

| Material | Agentes | Señales | De más | Extracción | Tokens |
|---|---|---|---|---|---|
| Banca · Colombia | Alexis, Amparo, Guillermo | 10 de 10 | 0 | 0 de 0 | 4,2 M |
| Banca · Colombia | Alexis, Amparo, Guillermo | 10 de 10 | 0 | 0 de 0 | 3,8 M |
| Control · Colombia | Alexis, Amparo, Guillermo | 0 de 0 | 0 | 0 de 0 | 3,7 M |

## Lo que falló, uno por uno · rondas 1–15

Ninguna falla.

| Ronda | Material | Qué | Dónde | Defecto | Origen |
|---|---|---|---|---|---|

## Defectos

![Defectos](defectos-es.svg)

5 defectos registrados, cada uno con su origen, su corrección y la corrida que la verificó: 5 verificados y 0 por verificar. 2 vinieron del material, la clave o el arnés de pruebas, no de los agentes.

| Origen | Defectos |
|---|---|
| Código | 2 |
| Arnés de pruebas | 1 |
| Instrucciones del agente | 1 |
| Clave de calificación | 1 |

| Agente | Defectos |
|---|---|
| Alexis | 3 |
| Amparo | 2 |
| Guillermo | 2 |

## Consumo y próximo paso

Las 15 rondas usaron 275,7 millones de tokens: 275,7 millones en las corridas calificadas y 0 en las que se repitieron después de corregir un defecto. En promedio, 7,1 millones por entidad.

El material es sintético. Si una versión es estable o de laboratorio lo dice esta evidencia, no su número: estable, con el piso del margen del 95 % en 95 % o más en señales y en datos sobre la corrida más reciente de cada entidad, y ninguna señal en los controles (decisión 0020).

---

La evidencia completa de cada ronda: [`tests/evidencias/familias/ciso/`](https://github.com/josenanez/criterio/tree/main/tests/evidencias/familias/ciso).
