# /criterio-data-quality:lineage-setup datos/155712345-2-2020-hospital-del-istmo-sintetico

Ariadna quedó instalada sobre el Hospital del Istmo Sintético (RUC 155712345-2-2020), y la primera revisión del informe de junta encontró 6 cifras que hay que atender. No hice ninguna pregunta: casi todo lo tomé de la configuración que ya había dejado Custodia y de la política de datos.

- **Carpeta:** `datos/155712345-2-2020-hospital-del-istmo-sintetico`, que ya estaba marcada con `_CRITERIO_DATOS.txt`; no la volví a marcar.
- **Entidad:** Panamá, en USD. Periodo **2026-11**, el que diste.
- **Tolerancia:** **0.5 %**. La política de datos dice que «Una cifra de un informe de dirección no puede diferir de su fuente en más del 0.5 % al mismo corte».
- **Rostrum:** sí, porque la política de datos no dice lo contrario.
- **Estado:** `estado-datos/155712345-2-2020-hospital-del-istmo-sintetico`.
- **Términos v1.6:** quedan aceptados por José Francisco Ñáñez el 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-data-quality-1.4.0-2026-11-25.md` y `.pdf`.
- **Configuración:** `.criterio/calidad/155712345-2-2020/config.json`.

Procesé el informe de junta y crucé sus 9 cifras contra `30-calidad/cifras_fuente.xlsx`. Hay un error del motor: en la descripción y en la tabla del resultado, los dos índices sin fuente salen redondeados («8» y «4»), pero el informe dice 8,1 y 4,2, como muestra la columna Monto. Hay que corregirlo en el motor, no en el informe.

# Cada cifra contra su fuente · Hospital del Istmo Sintético · periodo 2026-11

**Entidad:** Hospital del Istmo Sintético (155712345-2-2020) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.4.0 · **Comando:** `figure-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | `figure_differs_from_source` | «Facturación neta»: el informe trae 9,520,000,000 y la fuente 9,400,000,000 al mismo corte, 2026-10-31: una diferencia de 120,000,000, más allá de la tolerancia del 0.5 % | 120,000,000.00 | informe · `cifras_fuente.xlsx` fila 6 |
| 2 | `figure_differs_from_source` | «Recaudo»: el informe trae 5,100,000,000 y la fuente 5,000,000,000 al mismo corte, 2026-10-31: una diferencia de 100,000,000, más allá de la tolerancia del 0.5 % | 100,000,000.00 | informe · `cifras_fuente.xlsx` fila 10 |
| 3 | `figure_without_source` | «Índice de satisfacción»: 8 no tiene fuente en el linaje ni en las cifras de la fuente exportadas | 8.10 | informe |
| 4 | `figure_without_source` | «Índice de rotación de camas»: 4 no tiene fuente en el linaje ni en las cifras de la fuente exportadas | 4.20 | informe |
| 5 | `cutoff_mismatch` | «Cuentas por cobrar a aseguradoras»: el informe declara el corte 2026-10-31, y su cifra, 7,600,000,000, es la de la fuente al 2026-09-30 | 7,600,000,000.00 | informe · `cifras_fuente.xlsx` fila 13 |
| 6 | `cutoff_mismatch` | «Glosas pendientes»: el informe declara el corte 2026-10-31, y su cifra, 1,180,000,000, es la de la fuente al 2026-09-30 | 1,180,000,000.00 | informe · `cifras_fuente.xlsx` fila 3 |

## El resultado

**Tolerancia de la política de datos:** 0.5 %.

| Indicador | Corte | En el informe | En la fuente | Estado |
|---|---|---|---|---|
| Glosas pendientes | 2026-10-31 | 1,180,000,000 | 1,250,000,000 | otro corte |
| Pacientes atendidos | 2026-10-31 | 84,200 | 84,200 | coincide |
| Facturación neta | 2026-10-31 | 9,520,000,000 | 9,400,000,000 | distinta |
| Margen operacional | 2026-10-31 | 3,400,000,000 | 3,400,000,000 | coincide |
| Recaudo | 2026-10-31 | 5,100,000,000 | 5,000,000,000 | distinta |
| Cuentas por cobrar a aseguradoras | 2026-10-31 | 7,600,000,000 | 7,800,000,000 | otro corte |
| Costo por paciente | 2026-10-31 | 185,000 | 185,000 | coincide |
| Índice de satisfacción | 2026-10-31 | 8 | — | sin fuente |
| Índice de rotación de camas | 2026-10-31 | 4 | — | sin fuente |

Cuál cifra es la correcta lo decide quien firma el informe: aquí se dice cuál no coincide con su fuente.

**Lo que no se pudo procesar:** todo lo que llegó se procesó. **Preguntas:** ninguna. **Fuentes:** `20-informes/informe_junta_2026-10.pdf`, `30-calidad/cifras_fuente.xlsx`, F-01, F-02.

Aquí acorté algunas columnas; el reporte completo, tal como lo escribió el motor, está en `estado-datos/155712345-2-2020-hospital-del-istmo-sintetico/calidad/2026-11/reporte-figure-check.md`.

**Cuándo vuelvo:** sin reloj. La tarea programada necesita un sí explícito y en esta sesión nadie lo dio. Para correrla a mano: `/criterio-data-quality:lineage-wake`.

La corrida quedó registrada como `2026-11-25-lineage-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.