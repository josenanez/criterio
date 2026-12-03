# Análisis estadístico de las pruebas · familia CHRO

Generado por `scripts/analisis_familias.py` desde `tests/evidencias/familias/chro/` · ronda más reciente: 9 · [English](ANALISIS.md)

No se edita a mano: cada cifra sale de la evidencia y el análisis se regenera con cada ronda.

## En una mirada

La ronda más reciente, la 9, parcial, sobre 1 de las 11 entidades del material: 22 de 22 señales sembradas encontradas (margen del 95 %: 85,1–100 %) y 0 de más; 305 de 305 datos extraídos bien (100 %, margen del 95 %: 98,7–100 %); y 0 de 0 entidades de control sin ninguna señal.

Sumando las rondas 1–9, 366 de 367 señales encontradas, 7 de más y 5566 de 5636 datos bien. Las rondas repiten el mismo material: no son muestras independientes, y el margen se calcula sobre los casos de cada una.

## Qué se probó y cómo

En cada entidad corren el setup y el procesamiento de Norma y Cándido —los comandos que procesan los documentos y escriben las fichas—, con un tope de tokens fijado antes de empezar, sobre un material que trae su clave aparte, que nadie ve. Los demás comandos calculan sobre esas fichas con el motor, que se prueba con cada cambio del repositorio. Las señales se comparan por su nombre y su clave; la extracción, campo por campo, contra lo que traen los documentos escritos. Las entidades de control no tienen ningún defecto sembrado: cualquier señal en ellas es una falla.

Cobertura: de las señales sembradas, cuántas encontró. Precisión: de las que levantó, cuántas eran correctas. Margen del 95 %: intervalo de confianza de Wilson sobre los casos.

|   |   |
|---|---|
| Rondas | 9; la más reciente, la 9, es parcial |
| Material | oil-gas · Ecuador |
| Entidades de control |  |
| Corridas de una entidad | 19 |
| Señales sembradas | 367 |
| Datos calificados | 5636 |

## Resultados acumulados · rondas 1–9

| Métrica | Casos | Resultado | Margen del 95 % |
|---|---|---|---|
| Señales · cobertura | 366 de 367 | 99,7 % | 98,4–100 % |
| Señales · precisión | 366 de 373 | 98,1 % | 96,1–99,1 % |
| Extracción · datos correctos | 5566 de 5636 | 98,8 % | 98,4–99,1 % |
| Control · sin ninguna señal | 4 de 5 | 80 % | 37,5–96,4 % |

## Evolución por ronda

![Evolución por ronda](evolucion-es.svg)

Una ronda que no corre todas las entidades es parcial: la primera, pequeña, antes de la completa, o una de verificación, que repite las corridas que un defecto corregido dejó pendientes.

| Ronda | Entidades | Señales · cobertura | Señales · precisión | Extracción | Control sin señales | Tokens | Defectos |
|---|---|---|---|---|---|---|---|
| 1 | 2 | 96,7 % | 93,5 % | 0 % | 0 de 1 | 16,5 M | 5 |
| 2 | 2 | 100 % | 100 % | 100 % | 1 de 1 | 16,7 M | 2 |
| 3 | 4 | 100 % | 91,7 % | 95,3 % | 2 de 2 | 20,5 M | 2 |
| 4 | 2 | 100 % | 100 % | 100 % | 1 de 1 | 11,4 M | 0 |
| 5 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 9 M | 0 |
| 6 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 8,2 M | 0 |
| 7 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 9,1 M | 0 |
| 8 | 5 | 100 % | 99,3 % | 99,5 % | 0 de 0 | 44,1 M | 3 |
| 9 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 9 M | 0 |

## La ronda más reciente · ronda 9

| Métrica | Casos | Resultado | Margen del 95 % |
|---|---|---|---|
| Señales · cobertura | 22 de 22 | 100 % | 85,1–100 % |
| Señales · precisión | 22 de 22 | 100 % | 85,1–100 % |
| Extracción · datos correctos | 305 de 305 | 100 % | 98,7–100 % |
| Control · sin ninguna señal | 0 de 0 | — | — |

## Por industria y país · ronda 9

| Material | Agentes | Señales | De más | Extracción | Tokens |
|---|---|---|---|---|---|
| oil-gas · Ecuador | Cándido, Norma | 22 de 22 | 0 | 305 de 305 | 9 M |

## Lo que falló, uno por uno · rondas 1–9

78 fallas en 19 corridas, cada una con el defecto que la explica: su origen dice si falló el agente o la prueba. Las cifras son las de la calificación original: 16 de esas fallas vinieron de la prueba —el arnés o la clave—, no del agente, y con la prueba corregida se califican como correctas.

| Ronda | Material | Qué | Dónde | Defecto | Origen |
|---|---|---|---|---|---|
| 1 | Banca · Colombia | Señal no encontrada | ["profile_review_overdue", "revision:PC-01"] | CHRO-3 | Material de prueba |
| 1 | Banca · Colombia | Dato calificado como mal | perfiles · profiles | CHRO-1 | Clave de calificación |
| 1 | Banca · Colombia | Dato calificado como mal | seleccion · candidates | CHRO-2 | Clave de calificación |
| 1 | Control · Colombia | Señal de más | ["claim_without_support", "soporte:CAN-406:K1"] | CHRO-4 | Instrucciones del agente |
| 1 | Control · Colombia | Señal de más | ["protected_data_received", "protegido:CAN-406:fotografia"] | CHRO-4 | Instrucciones del agente |
| 1 | Control · Colombia | Dato calificado como mal | perfiles · profiles | — | — |
| 1 | Control · Colombia | Dato calificado como mal | seleccion · candidates | CHRO-5 | Instrucciones del agente |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].id | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].title | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].source | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].occupation.standard | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].occupation.code | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].education.label | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].education.source | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].experience_alternative | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].tasks[T1].id | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].tasks[T1].text | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].requirements[R1].id | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].requirements[R1].text | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].requirements[R1].tasks | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].requirements[R1].element | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].requirements[R1].source | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].requirements[R1].type | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].requirements[R2].id | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].requirements[R2].text | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].requirements[R2].tasks | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].requirements[R2].element | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].requirements[R2].essential | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].requirements[R2].source | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].requirements[R2].type | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].requirements[R3].id | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].requirements[R3].text | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].requirements[R3].tasks | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].requirements[R3].element | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].requirements[R3].source | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].requirements[R3].type | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-01].next_review | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-02].id | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-02].title | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-02].source | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-02].occupation.standard | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-02].occupation.code | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-02].education.label | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-02].education.source | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-02].experience_alternative | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-02].tasks[T1].id | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-02].tasks[T1].text | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-02].requirements[R1].id | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-02].requirements[R1].text | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-02].requirements[R1].tasks | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-02].requirements[R1].element | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-02].requirements[R1].source | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-02].requirements[R1].type | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-02].requirements[R2].id | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-02].requirements[R2].text | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-02].requirements[R2].tasks | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-02].requirements[R2].element | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-02].requirements[R2].essential | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-02].requirements[R2].source | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-02].requirements[R2].type | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-02].not_applicable | — | — |
| 3 | Control · Perú | Dato calificado como mal | perfiles · profiles[SA-02].next_review | — | — |
| 3 | Retail · México | Señal de más | ["essential_skill_missing", "elemento:PT-01:2_a_1_d"] | CHRO-8 | Material de prueba |
| 3 | Retail · México | Señal de más | ["essential_skill_missing", "elemento:PT-01:2_c_4_a"] | CHRO-8 | Material de prueba |
| 3 | Retail · México | Señal de más | ["essential_skill_missing", "elemento:PT-02:2_a_1_d"] | CHRO-8 | Material de prueba |
| 3 | Retail · México | Señal de más | ["essential_skill_missing", "elemento:PT-02:2_c_4_a"] | CHRO-8 | Material de prueba |
| 8 | salud · Colombia | Señal de más | ["essential_skill_missing", "elemento:PS-04:d28"] | — | — |
| 8 | salud · Colombia | Dato calificado como mal | perfiles · profiles[PS-04].requirements[R1].element | CHRO-10 | Material de prueba |
| 8 | Servicios · Colombia | Dato calificado como mal | seleccion · candidates[CAN-A01].evidence | CHRO-11 | Material de prueba |
| 8 | Servicios · Colombia | Dato calificado como mal | seleccion · candidates[CAN-A02].evidence | CHRO-11 | Material de prueba |
| 8 | Servicios · Colombia | Dato calificado como mal | seleccion · candidates[CAN-A03].evidence | CHRO-11 | Material de prueba |
| 8 | Servicios · Colombia | Dato calificado como mal | seleccion · candidates[CAN-A04].evidence | CHRO-11 | Material de prueba |
| 8 | Servicios · Colombia | Dato calificado como mal | seleccion · candidates[CAN-A05].evidence | CHRO-11 | Material de prueba |
| 8 | Servicios · Colombia | Dato calificado como mal | seleccion · candidates[CAN-A06].evidence | CHRO-11 | Material de prueba |
| 8 | Servicios · Colombia | Dato calificado como mal | seleccion · candidates[CAN-A10].evidence | CHRO-11 | Material de prueba |
| 8 | Servicios · Colombia | Dato calificado como mal | seleccion · candidates[CAN-A11].evidence | CHRO-11 | Material de prueba |
| 8 | Servicios · Colombia | Dato calificado como mal | seleccion · candidates[CAN-A11].claims[K3].support | CHRO-12 | Comportamiento del modelo |
| 8 | Servicios · Colombia | Dato calificado como mal | seleccion · candidates[CAN-A11].evidence | CHRO-12 | Comportamiento del modelo |

## Defectos

![Defectos](defectos-es.svg)

12 defectos registrados, cada uno con su origen, su corrección y la corrida que la verificó: 12 verificados y 0 por verificar. 8 vinieron del material, la clave o el arnés de pruebas, no de los agentes.

| Origen | Defectos |
|---|---|
| Material de prueba | 4 |
| Instrucciones del agente | 3 |
| Clave de calificación | 2 |
| Arnés de pruebas | 2 |
| Comportamiento del modelo | 1 |

| Agente | Defectos |
|---|---|
| Cándido | 7 |
| Norma | 5 |

## Consumo y próximo paso

Las 9 rondas usaron 144,4 millones de tokens: 144,4 millones en las corridas calificadas y 0 en las que se repitieron después de corregir un defecto. En promedio, 7,6 millones por entidad.

El material es sintético. Si una versión es estable o de laboratorio lo dice esta evidencia, no su número: estable, con el piso del margen del 95 % en 95 % o más en señales y en datos sobre la corrida más reciente de cada entidad, y ninguna señal en los controles (decisión 0020).

---

La evidencia completa de cada ronda: [`tests/evidencias/familias/chro/`](https://github.com/josenanez/criterio/tree/main/tests/evidencias/familias/chro).
