# /criterio-data-quality:lineage-setup datos/155799876-2-2022-autoridad-de-tramites-del-istmo-sintetica

Soy Ariadna. Sigo cada cifra de los informes hasta su fuente, su corte y su linaje; no corrijo cifras.

Ariadna ya está lista para esta entidad. Custodia había fijado casi todas las respuestas, así que las tomé de ahí y de la política de datos, sin preguntas abiertas.

- **Carpeta:** `datos/155799876-2-2022-autoridad-de-tramites-del-istmo-sintetica`, la única que encontré. Tiene 11 documentos, ninguno fuera de lugar ni ilegible.
- **Entidad:** Autoridad de Trámites del Istmo Sintética, identificación fiscal 155799876-2-2022, Panamá (PA), USD.
- **Periodo:** 2026-11.
- **Tolerancia:** 0.5 %, tomada de `00-referencia/politica_de_datos.pdf`.
- **Rostrum:** lo que encuentro se publica allí; la política no dice otra cosa.
- **Lo que encuentro se guarda en:** `estado-datos/155799876-2-2022-autoridad-de-tramites-del-istmo-sintetica`.
- **Términos v1.6:** los acepta José Francisco Ñáñez, con fecha 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-data-quality-1.4.0-2026-11-25.md` y `.pdf`.
- **Marca:** `_CRITERIO_DATOS.txt` quedó en la carpeta de la entidad.
- **Configuración:** `.criterio/calidad/155799876-2-2022/config.json`.

Se procesaron las 9 cifras del informe a la junta. 3 coinciden con su fuente; las otras 6 aparecen abajo, en «Lo que hay que atender». En las columnas «Qué» y «En el informe», el reporte muestra los dos índices sin fuente sin decimales; en la columna «Monto» salen como 8.10 y 4.20.

# Cada cifra contra su fuente · Autoridad de Trámites del Istmo Sintética · periodo 2026-11

**Entidad:** Autoridad de Trámites del Istmo Sintética (155799876-2-2022) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.4.0 · **Comando:** `figure-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La cifra del informe no coincide con la de su fuente al mismo corte, más allá de la tolerancia que fija la organización (`figure_differs_from_source`) | «Ingresos por tasas y derechos» del informe 20-informes/informe_junta_2026-10.pdf: el informe trae 9,520,000,000 y la fuente 9,400,000,000 al mismo corte, 2026-10-31: una diferencia de 120,000,000, más allá de la tolerancia del 0.5 % | 120,000,000.00 | — | — | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 6 |
| 2 | La cifra del informe no coincide con la de su fuente al mismo corte, más allá de la tolerancia que fija la organización (`figure_differs_from_source`) | «Recaudo» del informe 20-informes/informe_junta_2026-10.pdf: el informe trae 5,100,000,000 y la fuente 5,000,000,000 al mismo corte, 2026-10-31: una diferencia de 100,000,000, más allá de la tolerancia del 0.5 % | 100,000,000.00 | — | — | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 10 |
| 3 | Una cifra de un informe de dirección no tiene fuente en el linaje ni en las cifras de la fuente exportadas (`figure_without_source`) | «Índice de satisfacción» del informe 20-informes/informe_junta_2026-10.pdf: 8 no tiene fuente en el linaje ni en las cifras de la fuente exportadas | 8.10 | — | — | `20-informes/informe_junta_2026-10.pdf` |
| 4 | Una cifra de un informe de dirección no tiene fuente en el linaje ni en las cifras de la fuente exportadas (`figure_without_source`) | «Índice de rotación de personal» del informe 20-informes/informe_junta_2026-10.pdf: 4 no tiene fuente en el linaje ni en las cifras de la fuente exportadas | 4.20 | — | — | `20-informes/informe_junta_2026-10.pdf` |
| 5 | La cifra del informe es la de la fuente en un corte distinto al que el informe declara (`cutoff_mismatch`) | «Transferencias recibidas» del informe 20-informes/informe_junta_2026-10.pdf: el informe declara el corte 2026-10-31, y su cifra, 7,600,000,000, es la de la fuente al 2026-09-30 | 7,600,000,000.00 | — | — | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 13 |
| 6 | La cifra del informe es la de la fuente en un corte distinto al que el informe declara (`cutoff_mismatch`) | «Tasas por cobrar vencidas» del informe 20-informes/informe_junta_2026-10.pdf: el informe declara el corte 2026-10-31, y su cifra, 1,180,000,000, es la de la fuente al 2026-09-30 | 1,180,000,000.00 | — | — | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 3 |

## El resultado

**Tolerancia de la política de datos:** 0.5 %.

| Informe | Indicador | Corte | En el informe | En la fuente | Estado |
|---|---|---|---|---|---|
| `20-informes/informe_junta_2026-10.pdf` | Tasas por cobrar vencidas | 2026-10-31 | 1,180,000,000 | 1,250,000,000 | otro corte |
| `20-informes/informe_junta_2026-10.pdf` | Ciudadanos atendidos | 2026-10-31 | 84,200 | 84,200 | coincide |
| `20-informes/informe_junta_2026-10.pdf` | Ingresos por tasas y derechos | 2026-10-31 | 9,520,000,000 | 9,400,000,000 | distinta |
| `20-informes/informe_junta_2026-10.pdf` | Superávit operacional | 2026-10-31 | 3,400,000,000 | 3,400,000,000 | coincide |
| `20-informes/informe_junta_2026-10.pdf` | Recaudo | 2026-10-31 | 5,100,000,000 | 5,000,000,000 | distinta |
| `20-informes/informe_junta_2026-10.pdf` | Transferencias recibidas | 2026-10-31 | 7,600,000,000 | 7,800,000,000 | otro corte |
| `20-informes/informe_junta_2026-10.pdf` | Costo por trámite | 2026-10-31 | 185,000 | 185,000 | coincide |
| `20-informes/informe_junta_2026-10.pdf` | Índice de satisfacción | 2026-10-31 | 8 | — | sin fuente |
| `20-informes/informe_junta_2026-10.pdf` | Índice de rotación de personal | 2026-10-31 | 4 | — | sin fuente |

Cuál cifra es la correcta lo decide quien firma el informe: aquí se dice cuál no coincide con su fuente.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-informes/informe_junta_2026-10.pdf`
- `30-calidad/cifras_fuente.xlsx`
- Fuentes técnicas: F-01, F-02 (families/criterio-cdo/FUENTES.es.md)

---

**Reloj:** propuse una revisión diaria los días hábiles a las 7:00. Como en esta prueba nadie dio un sí explícito, no la creé. Se corre a mano con `/criterio-data-quality:lineage-wake`.

**Cuándo vuelvo:** sin reloj.

La salida completa quedó en `estado-datos/155799876-2-2022-autoridad-de-tramites-del-istmo-sintetica/corridas/salida-lineage-setup.md`, y la corrida quedó registrada como `2026-11-25-lineage-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.