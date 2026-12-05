# Análisis estadístico de las pruebas · familia CDO

Generado por `scripts/analisis_familias.py` desde `tests/evidencias/familias/cdo/` · ronda más reciente: 12 · [English](ANALISIS.md)

No se edita a mano: cada cifra sale de la evidencia y el análisis se regenera con cada ronda.

## En una mirada

La ronda más reciente, la 12, parcial, sobre 3 de las 17 entidades del material: 4 de 4 señales sembradas encontradas (margen del 95 %: 51–100 %) y 0 de más; 0 de 0 datos extraídos bien (—, margen del 95 %: —); y 1 de 1 entidades de control sin ninguna señal.

Sumando las rondas 1–12, 458 de 471 señales encontradas, 0 de más y 1216 de 1290 datos bien. Las rondas repiten el mismo material: no son muestras independientes, y el margen se calcula sobre los casos de cada una.

## Qué se probó y cómo

En cada entidad corren el setup y el procesamiento de Custodia y Ariadna —los comandos que procesan los documentos y escriben las fichas—, con un tope de tokens fijado antes de empezar, sobre un material que trae su clave aparte, que nadie ve. Los demás comandos calculan sobre esas fichas con el motor, que se prueba con cada cambio del repositorio. Las señales se comparan por su nombre y su clave; la extracción, campo por campo, contra lo que traen los documentos escritos. Las entidades de control no tienen ningún defecto sembrado: cualquier señal en ellas es una falla.

Cobertura: de las señales sembradas, cuántas encontró. Precisión: de las que levantó, cuántas eran correctas. Margen del 95 %: intervalo de confianza de Wilson sobre los casos.

|   |   |
|---|---|
| Rondas | 12; la más reciente, la 12, es parcial |
| Material | Banca · Chile, Banca · Colombia |
| Entidades de control | Control · México |
| Corridas de una entidad | 29 |
| Señales sembradas | 471 |
| Datos calificados | 1290 |

## Resultados acumulados · rondas 1–12

| Métrica | Casos | Resultado | Margen del 95 % |
|---|---|---|---|
| Señales · cobertura | 458 de 471 | 97,2 % | 95,3–98,4 % |
| Señales · precisión | 458 de 458 | 100 % | 99,1–100 % |
| Extracción · datos correctos | 1216 de 1290 | 94,3 % | 92,8–95,5 % |
| Control · sin ninguna señal | 6 de 6 | 100 % | 60,9–100 % |

## Evolución por ronda

![Evolución por ronda](evolucion-es.svg)

Una ronda que no corre todas las entidades es parcial: la primera, pequeña, antes de la completa, o una de verificación, que repite las corridas que un defecto corregido dejó pendientes.

| Ronda | Entidades | Señales · cobertura | Señales · precisión | Extracción | Control sin señales | Tokens | Defectos |
|---|---|---|---|---|---|---|---|
| 1 | 5 | 100 % | 100 % | 100 % | 2 de 2 | 31,5 M | 0 |
| 2 | 5 | 100 % | 100 % | 100 % | 2 de 2 | 33,5 M | 0 |
| 3 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 6,5 M | 0 |
| 4 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 6,9 M | 0 |
| 5 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 6,5 M | 0 |
| 6 | 3 | 84 % | 100 % | 67,5 % | 0 de 0 | 19,8 M | 1 |
| 7 | 2 | 100 % | 100 % | 100 % | 0 de 0 | 13 M | 0 |
| 8 | 1 | 100 % | 100 % | 100 % | 0 de 0 | 6,7 M | 0 |
| 9 | 3 | 100 % | 100 % | 100 % | 0 de 0 | 19,9 M | 0 |
| 10 | 1 | 100 % | 100 % | — | 0 de 0 | 6,9 M | 0 |
| 11 | 3 | 100 % | 100 % | — | 1 de 1 | 3,3 M | 0 |
| 12 | 3 | 100 % | 100 % | — | 1 de 1 | 4 M | 0 |

## La ronda más reciente · ronda 12

| Métrica | Casos | Resultado | Margen del 95 % |
|---|---|---|---|
| Señales · cobertura | 4 de 4 | 100 % | 51–100 % |
| Señales · precisión | 4 de 4 | 100 % | 51–100 % |
| Extracción · datos correctos | 0 de 0 | — | — |
| Control · sin ninguna señal | 1 de 1 | 100 % | 20,6–100 % |

## Por industria y país · ronda 12

| Material | Agentes | Señales | De más | Extracción | Tokens |
|---|---|---|---|---|---|
| Banca · Chile | Custodia | 2 de 2 | 0 | 0 de 0 | 1,2 M |
| Banca · Colombia | Custodia | 2 de 2 | 0 | 0 de 0 | 1,6 M |
| Control · México | Custodia | 0 de 0 | 0 | 0 de 0 | 1,2 M |

## Lo que falló, uno por uno · rondas 1–12

87 fallas en 29 corridas, cada una con el defecto que la explica: su origen dice si falló el agente o la prueba. Las cifras son las de la calificación original: 74 de esas fallas vinieron de la prueba —el arnés o la clave—, no del agente, y con la prueba corregida se califican como correctas.

| Ronda | Material | Qué | Dónde | Defecto | Origen |
|---|---|---|---|---|---|
| 6 | salud · Panamá | Señal no encontrada | ["cutoff_mismatch", "corte:informe_junta_2026_10:cuentas_por_cobrar_a_asegurador | — | — |
| 6 | salud · Panamá | Señal no encontrada | ["cutoff_mismatch", "corte:informe_junta_2026_10:glosas_pendientes"] | — | — |
| 6 | salud · Panamá | Señal no encontrada | ["figure_differs_from_source", "cifra:informe_junta_2026_10:facturacion_neta"] | — | — |
| 6 | salud · Panamá | Señal no encontrada | ["figure_differs_from_source", "cifra:informe_junta_2026_10:recaudo"] | — | — |
| 6 | salud · Panamá | Señal no encontrada | ["figure_without_source", "fuente:informe_junta_2026_10:indice_de_rotacion_de_ca | — | — |
| 6 | salud · Panamá | Señal no encontrada | ["figure_without_source", "fuente:informe_junta_2026_10:indice_de_satisfaccion"] | — | — |
| 6 | salud · Panamá | Señal no encontrada | ["policy_review_overdue", "politica:politica_de_conservacion"] | — | — |
| 6 | salud · Panamá | Señal no encontrada | ["policy_review_overdue", "politica:politica_de_datos"] | — | — |
| 6 | salud · Panamá | Señal no encontrada | ["retention_exceeded", "conservacion:DS-04"] | — | — |
| 6 | salud · Panamá | Señal no encontrada | ["retention_exceeded", "conservacion:DS-42"] | — | — |
| 6 | salud · Panamá | Señal no encontrada | ["term_not_in_glossary", "termino:costo_por_paciente"] | — | — |
| 6 | salud · Panamá | Señal no encontrada | ["term_not_in_glossary", "termino:indice_de_rotacion_de_camas"] | — | — |
| 6 | salud · Panamá | Señal no encontrada | ["term_not_in_glossary", "termino:margen_operacional"] | — | — |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · policies[Política de datos].name | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · policies[Política de datos].approved | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · policies[Política de datos].next_review | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · policies[Política de datos].source | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · policies[Política de conservación].name | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · policies[Política de conservación].approved | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · policies[Política de conservación].next_review | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · policies[Política de conservación].source | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · retention[Pacientes].type | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · retention[Pacientes].months | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · retention[Pacientes].source | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · retention[Transaccional].type | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · retention[Transaccional].months | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · retention[Transaccional].source | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · retention[Candidatos].type | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · retention[Candidatos].months | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · retention[Candidatos].source | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · retention[Proveedores].type | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · retention[Proveedores].months | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · retention[Proveedores].source | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · report_terms[Glosas pendientes].term | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · report_terms[Glosas pendientes].source | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · report_terms[Pacientes atendidos].term | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · report_terms[Pacientes atendidos].source | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · report_terms[Facturación neta].term | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · report_terms[Facturación neta].source | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · report_terms[Margen operacional].term | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · report_terms[Margen operacional].source | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · report_terms[Recaudo].term | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · report_terms[Recaudo].source | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · report_terms[Cuentas por cobrar a aseguradoras].term | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · report_terms[Cuentas por cobrar a aseguradoras].source | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · report_terms[Costo por paciente].term | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · report_terms[Costo por paciente].source | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · report_terms[Índice de satisfacción].term | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · report_terms[Índice de satisfacción].source | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · report_terms[Índice de rotación de camas].term | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | gobierno · report_terms[Índice de rotación de camas].source | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Glosas pendientes].indicator | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Glosas pendientes].value | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Glosas pendientes].cutoff | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Glosas pendientes].source | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Pacientes atendidos].indicator | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Pacientes atendidos].value | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Pacientes atendidos].cutoff | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Pacientes atendidos].source | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Facturación neta].indicator | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Facturación neta].value | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Facturación neta].cutoff | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Facturación neta].source | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Margen operacional].indicator | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Margen operacional].value | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Margen operacional].cutoff | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Margen operacional].source | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Recaudo].indicator | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Recaudo].value | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Recaudo].cutoff | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Recaudo].source | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Cuentas por cobrar a aseguradoras].indicator | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Cuentas por cobrar a aseguradoras].value | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Cuentas por cobrar a aseguradoras].cutoff | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Cuentas por cobrar a aseguradoras].source | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Costo por paciente].indicator | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Costo por paciente].value | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Costo por paciente].cutoff | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Costo por paciente].source | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Índice de satisfacción].indicator | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Índice de satisfacción].value | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Índice de satisfacción].cutoff | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Índice de satisfacción].source | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Índice de rotación de camas].indicator | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Índice de rotación de camas].value | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Índice de rotación de camas].cutoff | CDO-1 | Clave de calificación |
| 6 | salud · Panamá | Dato calificado como mal | calidad · figures[Índice de rotación de camas].source | CDO-1 | Clave de calificación |

## Defectos

![Defectos](defectos-es.svg)

1 defectos registrados, cada uno con su origen, su corrección y la corrida que la verificó: 1 verificados y 0 por verificar. 1 vinieron del material, la clave o el arnés de pruebas, no de los agentes.

| Origen | Defectos |
|---|---|
| Clave de calificación | 1 |

| Agente | Defectos |
|---|---|
| Custodia | 1 |

## Consumo y próximo paso

Las 12 rondas usaron 158,6 millones de tokens: 158,6 millones en las corridas calificadas y 0 en las que se repitieron después de corregir un defecto. En promedio, 5,5 millones por entidad.

El material es sintético. Si una versión es estable o de laboratorio lo dice esta evidencia, no su número: estable, con el piso del margen del 95 % en 95 % o más en señales y en datos sobre la corrida más reciente de cada entidad, y ninguna señal en los controles (decisión 0020).

---

La evidencia completa de cada ronda: [`tests/evidencias/familias/cdo/`](https://github.com/josenanez/criterio/tree/main/tests/evidencias/familias/cdo).
