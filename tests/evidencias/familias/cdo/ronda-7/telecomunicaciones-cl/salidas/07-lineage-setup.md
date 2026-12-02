# /criterio-data-quality:lineage-setup datos/76654321-7-telecomunicaciones-del-biobio-sinteticas

Ariadna is set up on Telecomunicaciones del Biobío Sintéticas (RUT 76654321-7). Of the 9 figures in the October board report, 3 match their source, 2 don't, 2 have no source and 2 come from a different cut-off date.

Soy Ariadna. Sigo cada cifra de los informes hasta su fuente, su corte y su linaje; no corrijo cifras.

**Carpeta:** encontré una sola candidata, `datos/76654321-7-telecomunicaciones-del-biobio-sinteticas`, ya marcada con `_CRITERIO_DATOS.txt`. Tiene la estructura completa: 11 documentos, ninguno fuera de lugar ni ilegible.

**Respuestas tomadas.** Lo que el setup de Custodia ya fijó se reutilizó sin volver a preguntar:
1. **Entidad:** Telecomunicaciones del Biobío Sintéticas, RUT 76654321-7, Chile (CLP).
2. **Periodo:** 2026-11, como respondió la persona.
3. **Tolerancia:** 0.5 %. La política de datos dice «no puede diferir de su fuente en más del 0.5 % al mismo corte».
4. **Publicar en Rostrum:** sí, porque la política no dice otra cosa.
5. **Dónde se guarda lo que encuentro:** `estado-datos/76654321-7-telecomunicaciones-del-biobio-sinteticas`.
6. **Términos 1.6:** se mostraron tal cual y José Francisco Ñáñez los aceptó el 2026-11-25. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-data-quality-1.4.0-2026-11-25.md` y `.pdf`.
7. **Marca de la carpeta:** no se preguntó, porque ya estaba marcada.

La configuración quedó en `.criterio/calidad/76654321-7/config.json` y se validó sin problemas. Las 9 cifras del informe, con corte al 2026-10-31, quedaron en la ficha `estado-datos/76654321-7-telecomunicaciones-del-biobio-sinteticas/calidad/2026-11/ficha.json`.

**Al leer la tabla del resultado:** el reporte redondea dos valores en la columna «En el informe». «Índice de satisfacción» es 8,10 e «Índice de abandono de suscriptores» es 4,20, como trae la columna «Monto» de la primera tabla. Las cifras de esta carpeta son sintéticas.

# Cada cifra contra su fuente · Telecomunicaciones del Biobío Sintéticas · periodo 2026-11

**Entidad:** Telecomunicaciones del Biobío Sintéticas (76654321-7) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.4.0 · **Comando:** `figure-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | `figure_differs_from_source` | «Ingresos por servicios»: el informe trae 9,520,000,000 y la fuente 9,400,000,000 al mismo corte, 2026-10-31: una diferencia de 120,000,000, más allá de la tolerancia del 0.5 % | 120.000.000,00 | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 6 |
| 2 | `figure_differs_from_source` | «Recargas»: el informe trae 5,100,000,000 y la fuente 5,000,000,000 al mismo corte, 2026-10-31: una diferencia de 100,000,000, más allá de la tolerancia del 0.5 % | 100.000.000,00 | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 10 |
| 3 | `figure_without_source` | «Índice de satisfacción»: no tiene fuente en el linaje ni en las cifras de la fuente exportadas | 8,10 | `20-informes/informe_junta_2026-10.pdf` |
| 4 | `figure_without_source` | «Índice de abandono de suscriptores»: no tiene fuente en el linaje ni en las cifras de la fuente exportadas | 4,20 | `20-informes/informe_junta_2026-10.pdf` |
| 5 | `cutoff_mismatch` | «Equipos financiados»: el informe declara el corte 2026-10-31, y su cifra, 7,600,000,000, es la de la fuente al 2026-09-30 | 7.600.000.000,00 | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 13 |
| 6 | `cutoff_mismatch` | «Cartera vencida»: el informe declara el corte 2026-10-31, y su cifra, 1,180,000,000, es la de la fuente al 2026-09-30 | 1.180.000.000,00 | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 3 |

## El resultado

**Tolerancia de la política de datos:** 0.5 %.

| Indicador | Corte | En el informe | En la fuente | Estado |
|---|---|---|---|---|
| Cartera vencida | 2026-10-31 | 1,180,000,000 | 1,250,000,000 | otro corte |
| Líneas activas | 2026-10-31 | 84,200 | 84,200 | coincide |
| Ingresos por servicios | 2026-10-31 | 9,520,000,000 | 9,400,000,000 | distinta |
| Margen operacional | 2026-10-31 | 3,400,000,000 | 3,400,000,000 | coincide |
| Recargas | 2026-10-31 | 5,100,000,000 | 5,000,000,000 | distinta |
| Equipos financiados | 2026-10-31 | 7,600,000,000 | 7,800,000,000 | otro corte |
| Costo de adquisición | 2026-10-31 | 185,000 | 185,000 | coincide |
| Índice de satisfacción | 2026-10-31 | 8 | — | sin fuente |
| Índice de abandono de suscriptores | 2026-10-31 | 4 | — | sin fuente |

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

*Reporte abreviado aquí: se quitaron las columnas vacías (Responsable, Días) y se acortaron las señales y las rutas repetidas. El reporte completo, tal cual lo escribió el motor, está en `estado-datos/76654321-7-telecomunicaciones-del-biobio-sinteticas/corridas/salida-lineage-setup.md`.*

**El reloj:** no creé la tarea programada diaria porque necesita un sí explícito y esta sesión no tiene a nadie que responda. Para correrlo a mano: `/criterio-data-quality:lineage-wake`.
**Cuándo vuelvo:** sin reloj.

Esta corrida quedó registrada como `2026-11-25-lineage-setup-1`. El motor registra 14 señales del periodo; las 8 que no salen arriba son del linaje y de las reglas de calidad, y las muestran `/criterio-data-quality:lineage-check` y `/criterio-data-quality:rule-check`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.