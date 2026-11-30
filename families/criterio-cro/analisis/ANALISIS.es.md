# Análisis estadístico de las pruebas · familia CRO

Generado por `scripts/analisis_familias.py` desde `tests/evidencias/familias/cro/` · ronda más reciente: 5 · [English](ANALISIS.md)

No se edita a mano: cada cifra sale de la evidencia y el análisis se regenera con cada ronda.

## En una mirada

La ronda más reciente, la 5, parcial, sobre 2 de las 10 entidades del material: 46 de 46 señales sembradas encontradas (margen del 95 %: 92,2–100 %) y 0 de más; 34 de 34 datos extraídos bien (100 %, margen del 95 %: 89,8–100 %); y 0 de 0 entidades de control sin ninguna señal.

Sumando las rondas 1–5, 196 de 196 señales encontradas, 0 de más y 194 de 194 datos bien. Las rondas repiten el mismo material: no son muestras independientes, y el margen se calcula sobre los casos de cada una.

## Qué se probó y cómo

En cada entidad corren el setup y el procesamiento de Severo y Casandra —los comandos que procesan los documentos y escriben las fichas—, con un tope de tokens fijado antes de empezar, sobre un material que trae su clave aparte, que nadie ve. Los demás comandos calculan sobre esas fichas con el motor, que se prueba con cada cambio del repositorio. Las señales se comparan por su nombre y su clave; la extracción, campo por campo, contra lo que traen los documentos escritos. Las entidades de control no tienen ningún defecto sembrado: cualquier señal en ellas es una falla.

Cobertura: de las señales sembradas, cuántas encontró. Precisión: de las que levantó, cuántas eran correctas. Margen del 95 %: intervalo de confianza de Wilson sobre los casos.

|   |   |
|---|---|
| Rondas | 5; la más reciente, la 5, es parcial |
| Material | Banca · Panamá, Seguros · Chile |
| Entidades de control |  |
| Corridas de una entidad | 14 |
| Señales sembradas | 196 |
| Datos calificados | 194 |

## Resultados acumulados · rondas 1–5

| Métrica | Casos | Resultado | Margen del 95 % |
|---|---|---|---|
| Señales · cobertura | 196 de 196 | 100 % | 98–100 % |
| Señales · precisión | 196 de 196 | 100 % | 98–100 % |
| Extracción · datos correctos | 194 de 194 | 100 % | 98–100 % |
| Control · sin ninguna señal | 4 de 4 | 100 % | 51–100 % |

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

## La ronda más reciente · ronda 5

| Métrica | Casos | Resultado | Margen del 95 % |
|---|---|---|---|
| Señales · cobertura | 46 de 46 | 100 % | 92,2–100 % |
| Señales · precisión | 46 de 46 | 100 % | 92,2–100 % |
| Extracción · datos correctos | 34 de 34 | 100 % | 89,8–100 % |
| Control · sin ninguna señal | 0 de 0 | — | — |

## Por industria y país · ronda 5

| Material | Agentes | Señales | De más | Extracción | Tokens |
|---|---|---|---|---|---|
| Banca · Panamá | Casandra, Severo | 23 de 23 | 0 | 17 de 17 | 7,2 M |
| Seguros · Chile | Casandra, Severo | 23 de 23 | 0 | 17 de 17 | 6,6 M |

## Lo que falló, uno por uno · rondas 1–5

Ninguna falla.

| Ronda | Material | Qué | Dónde | Defecto | Origen |
|---|---|---|---|---|---|

## Defectos

![Defectos](defectos-es.svg)

0 defectos registrados, cada uno con su origen, su corrección y la corrida que la verificó: 0 verificados y 0 por verificar. 0 vinieron del material, la clave o el arnés de pruebas, no de los agentes.

| Origen | Defectos |
|---|---|

| Agente | Defectos |
|---|---|

## Consumo y próximo paso

Las 5 rondas usaron 93,4 millones de tokens: 93,4 millones en las corridas calificadas y 0 en las que se repitieron después de corregir un defecto. En promedio, 6,7 millones por entidad.

El material es sintético. Si una versión es estable o de laboratorio lo dice esta evidencia, no su número: estable, con el piso del margen del 95 % en 95 % o más en señales y en datos sobre la corrida más reciente de cada entidad, y ninguna señal en los controles (decisión 0020).

---

La evidencia completa de cada ronda: [`tests/evidencias/familias/cro/`](https://github.com/josenanez/criterio/tree/main/tests/evidencias/familias/cro).
