# /criterio-data-quality:figure-check 

Seis señales: dos cifras no coinciden con su fuente, dos no tienen fuente y dos son de otro corte. Los términos estaban vigentes (versión 1.6, aceptados por José Francisco Ñáñez el 2026-11-25), así que corrí todo con `--today 2026-11-25`.

El informe es `20-informes/informe_junta_2026-10.pdf`, con corte 2026-10-31. La tolerancia de la política de datos es 0.5 %.

| Cifra | En el informe | En la fuente | Estado |
|---|---|---|---|
| Honorarios netos | 9,520,000,000 | 9,400,000,000 | distinta, 120,000,000 de diferencia |
| Anticipos | 5,100,000,000 | 5,000,000,000 | distinta, 100,000,000 de diferencia |
| Índice de satisfacción | 8.1 | — | sin fuente |
| Índice de rotación de consultores | 4.2 | — | sin fuente |
| Horas facturables | 7,600,000,000 | 7,800,000,000 | es la cifra de la fuente al 2026-09-30, no la del corte declarado |
| Cartera vencida de clientes | 1,180,000,000 | 1,250,000,000 | es la cifra de la fuente al 2026-09-30, no la del corte declarado |

Otras tres cifras coinciden con su fuente: Clientes con proyectos, Margen de proyectos y Costo por propuesta ganada. Cuál cifra es la correcta lo decide quien firma el informe.

No hubo preguntas y todo lo que llegó se procesó. El reporte completo está en `estado-datos/901888789-consultores-del-eje-cafetero-sinteticos/calidad/2026-11/reporte-figure-check.md`. Lo mostrado quedó en `estado-datos/901888789-consultores-del-eje-cafetero-sinteticos/corridas/salida-figure-check.md`. La corrida quedó registrada como `2026-11-25-figure-check-1`, con 14 hallazgos.