# Análisis estadístico de las pruebas · familia CRO

Generado por `scripts/analisis_familias.py` desde `tests/evidencias/familias/cro/` · ronda más reciente: 12 · [English](ANALISIS.md)

No se edita a mano: cada cifra sale de la evidencia y el análisis se regenera con cada ronda.

## En una mirada

La ronda más reciente, la 12, parcial, sobre 1 de las 17 entidades del material: 18 de 18 señales sembradas encontradas (margen del 95 %: 82,4–100 %) y 0 de más; 0 de 0 datos extraídos bien (—, margen del 95 %: —); y 0 de 0 entidades de control sin ninguna señal.

Sumando las rondas 1–12, 326 de 326 señales encontradas, 0 de más y 245 de 245 datos bien. Las rondas repiten el mismo material: no son muestras independientes, y el margen se calcula sobre los casos de cada una.

## Qué se probó y cómo

En cada entidad corren el setup y el procesamiento de Severo y Casandra —los comandos que procesan los documentos y escriben las fichas—, con un tope de tokens fijado antes de empezar, sobre un material que trae su clave aparte, que nadie ve. Los demás comandos calculan sobre esas fichas con el motor, que se prueba con cada cambio del repositorio. Las señales se comparan por su nombre y su clave; la extracción, campo por campo, contra lo que traen los documentos escritos. Las entidades de control no tienen ningún defecto sembrado: cualquier señal en ellas es una falla.

Cobertura: de las señales sembradas, cuántas encontró. Precisión: de las que levantó, cuántas eran correctas. Margen del 95 %: intervalo de confianza de Wilson sobre los casos.

|   |   |
|---|---|
| Rondas | 12; la más reciente, la 12, es parcial |
| Material | Banca · Colombia |
| Entidades de control |  |
| Corridas de una entidad | 28 |
| Señales sembradas | 326 |
| Datos calificados | 245 |

## Resultados acumulados · rondas 1–12

| Métrica | Casos | Resultado | Margen del 95 % |
|---|---|---|---|
| Señales · cobertura | 326 de 326 | 100 % | 98,8–100 % |
| Señales · precisión | 326 de 326 | 100 % | 98,8–100 % |
| Extracción · datos correctos | 245 de 245 | 100 % | 98,4–100 % |
| Control · sin ninguna señal | 6 de 6 | 100 % | 60,9–100 % |

## Evolución por ronda

![Evolución por ronda](evolucion-es.svg)

Una ronda que no corre todas las entidades es parcial: la primera, pequeña, antes de la completa, o una de verificación, que repite las corridas que un defecto corregido dejó pendientes.

| Ronda | Entidades | Señales · cobertura | Señales · precisión | Extracción | Control sin señales | Tokens | Defectos |
|---|---|---|---|---|---|---|---|
| 1 | 5 | 100 % | 100 % | 100 % | 2 de 2 | 32,7 M | 0 |
| 2 | 5 | 100 % | 100 % | 100 % | 2 de 2 | 33,3 M | 0 |
| 3 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 6,8 M | 0 |
| 4 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 6,8 M | 0 |
| 5 | 2 | 100 % | 100 % | 100 % | 0 de 0 | 13,8 M | 0 |
| 6 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 6,9 M | 0 |
| 7 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 6,9 M | 0 |
| 8 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 6,4 M | 0 |
| 9 | 5 | 100 % | 100 % | — | 0 de 0 | 35,1 M | 0 |
| 10 | 3 | 100 % | 100 % | — | 1 de 1 | 4,1 M | 1 |
| 11 | 2 | 100 % | 100 % | — | 1 de 1 | 2,4 M | 0 |
| 12 | 1 | 100 % | 100 % | — | 0 de 0 | 0,9 M | 0 |

## La ronda más reciente · ronda 12

| Métrica | Casos | Resultado | Margen del 95 % |
|---|---|---|---|
| Señales · cobertura | 18 de 18 | 100 % | 82,4–100 % |
| Señales · precisión | 18 de 18 | 100 % | 82,4–100 % |
| Extracción · datos correctos | 0 de 0 | — | — |
| Control · sin ninguna señal | 0 de 0 | — | — |

## Por industria y país · ronda 12

| Material | Agentes | Señales | De más | Extracción | Tokens |
|---|---|---|---|---|---|
| Banca · Colombia | Severo | 18 de 18 | 0 | 0 de 0 | 0,9 M |

## Lo que falló, uno por uno · rondas 1–12

Ninguna falla.

| Ronda | Material | Qué | Dónde | Defecto | Origen |
|---|---|---|---|---|---|

## Defectos

![Defectos](defectos-es.svg)

1 defectos registrados, cada uno con su origen, su corrección y la corrida que la verificó: 1 verificados y 0 por verificar. 1 vinieron del material, la clave o el arnés de pruebas, no de los agentes.

| Origen | Defectos |
|---|---|
| Material de prueba | 1 |

| Agente | Defectos |
|---|---|
| Severo | 1 |

## Consumo y próximo paso

Las 12 rondas usaron 157,3 millones de tokens: 156,1 millones en las corridas calificadas y 1,2 en las que se repitieron después de corregir un defecto. En promedio, 5,6 millones por entidad.

El material es sintético. Si una versión es estable o de laboratorio lo dice esta evidencia, no su número: estable, con el piso del margen del 95 % en 95 % o más en señales y en datos sobre la corrida más reciente de cada entidad, y ninguna señal en los controles (decisión 0020).

---

La evidencia completa de cada ronda: [`tests/evidencias/familias/cro/`](https://github.com/josenanez/criterio/tree/main/tests/evidencias/familias/cro).
