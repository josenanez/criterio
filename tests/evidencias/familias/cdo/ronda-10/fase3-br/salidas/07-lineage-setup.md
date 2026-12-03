# /criterio-data-quality:lineage-setup datos/00000000000272-banco-do-brasil-sul-sintetizado

Ariadna está lista para Banco do Brasil Sul (sintetizado), en el periodo 2026-09. La primera revisión encontró que una de las tres cifras del balancete, C-02, no coincide con su fuente.

- **Configuración:** quedó en `.criterio/calidad/00000000000272/config.json`, con una tolerancia de 0,5 % y publicación en Rostrum. El motor la validó sin problemas.
- **Términos:** José Francisco Ñáñez aceptó la versión 1.6. El comprobante está en `.criterio/terminos/aceptacion-criterio-data-quality-1.6.0-2026-10-15.md` y su copia `.pdf`.
- **Carpeta:** ya tenía la marca `_CRITERIO_DATOS.txt`, así que no volví a marcarla. Usa la estructura de la fase 3 (`00-marco/`, `30-linhagem/`, `40-qualidade/`), que el motor reconoce. No moví nada.
- **Ficha 2026-09:** registré las cifras C-01, C-02 y C-03 de `20-informes/balancete_2026-09-30.xlsx`, todas con corte al 2026-09-30.

Este es el reporte del motor:

| Indicador | Corte | En el informe | En la fuente | Estado |
|---|---|---|---|---|
| C-01 | 2026-09-30 | 1,450,000 | 1,450,000 | coincide |
| C-02 | 2026-09-30 | 3,890,000,000 | 3,820,000,000 | **distinta** |
| C-03 | 2026-09-30 | 215,000,000 | 214,500,000 | coincide |

**Lo que hay que atender:** la cifra C-02 del informe es 3,890,000,000, y la de la fuente, 3,820,000,000, al mismo corte. La diferencia es de 70,000,000, más de lo que permite la tolerancia del 0,5 %. Sale de `30-linhagem/cifras-fonte_2026-09-30.xlsx`, fila 3. Cuál de las dos es la correcta lo decide quien firma el informe. Todo lo que llegó se procesó y no quedaron preguntas abiertas.

La misma corrida encontró tres problemas más, que muestran `/criterio-data-quality:lineage-check` y `/criterio-data-quality:rule-check`:
- un dato crítico no tiene ninguna regla de calidad;
- el linaje de una cifra se corta;
- una regla de calidad quedó por debajo de su umbral.

**Cuándo vuelvo:** sin tarea programada, porque necesita un sí explícito y en esta prueba no lo hubo. Se corre a mano con `/criterio-data-quality:lineage-wake`.

La corrida quedó registrada como `2026-10-15-lineage-setup-1`. Lo que mostré está en `estado-datos/00000000000272-banco-do-brasil-sul-sintetizado/corridas/salida-lineage-setup.md`, y el reporte en `estado-datos/00000000000272-banco-do-brasil-sul-sintetizado/calidad/2026-09/reporte-figure-check.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.