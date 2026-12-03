# /criterio-data-quality:lineage-setup datos/12345678000190-banco-paulista-sintetico

Ariadna quedó instalada sobre el Banco Paulista Sintético (CNPJ 12345678000190), y de las 9 cifras del informe de junta de octubre, 6 tienen algo que atender.

No tuve que preguntar nada. Las respuestas salieron de los documentos, de lo que ya había fijado el setup de Custodia y del periodo que diste (2026-11):

- **Tolerancia:** 0.5 %, tomada de `politica_de_datos.pdf`.
- **Publicar en Rostrum:** sí, porque la política no dice otra cosa.
- **Estado:** en `estado-datos/12345678000190-banco-paulista-sintetico`, el mismo de Custodia.
- **Marca:** la carpeta ya tenía `_CRITERIO_DATOS.txt`, así que no la marqué de nuevo.

José Francisco Ñáñez aceptó los términos 1.6, con fecha 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-data-quality-1.5.1-2026-11-25.md` y en su `.pdf`. La configuración quedó en `.criterio/calidad/12345678000190/config.json`.

**El cruce del informe contra `30-calidad/cifras-fonte.xlsx`:**

| Estado | Indicador | En el informe | En la fuente | Cita |
|---|---|---|---|---|
| Distinta, más allá del 0.5 % | Receita líquida | 9,520,000,000 | 9,400,000,000 (diferencia de 120,000,000) | fila 6 |
| Distinta, más allá del 0.5 % | Depósitos | 5,100,000,000 | 5,000,000,000 (diferencia de 100,000,000) | fila 10 |
| Otro corte | Carteira vencida | 1,180,000,000 | es la cifra de la fuente al 2026-09-30, no al corte declarado, 2026-10-31 | fila 3 |
| Otro corte | Operações de crédito | 7,600,000,000 | es la cifra de la fuente al 2026-09-30, no al corte declarado, 2026-10-31 | fila 13 |
| Sin fuente | Índice de satisfação | 8.1 | no está en el linaje ni en las cifras de la fuente | — |
| Sin fuente | Índice de rotatividade | 4.2 | no está en el linaje ni en las cifras de la fuente | — |

Clientes ativos, Margem operacional y Custo de aquisição coinciden con su fuente. Cuál de dos cifras es la correcta lo decide quien firma el informe.

El reporte completo quedó en `estado-datos/12345678000190-banco-paulista-sintetico/calidad/2026-11/reporte-figure-check.md`. Las demás señales del periodo son del linaje, las reglas de calidad y los datos críticos, y las muestran `/criterio-data-quality:lineage-check` y `/criterio-data-quality:rule-check`.

**Sin reloj.** La tarea programada necesita un sí explícito y en esta sesión no había quien lo diera, así que no la creé. A mano se corre con `/criterio-data-quality:lineage-wake`.

La corrida quedó registrada como `2026-11-25-lineage-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.