# /criterio-talent:privacy-check 

Los términos estaban vigentes (versión 1.6), así que no hizo falta registrar una aceptación nueva. El reporte del periodo 2026-11 salió con 6 señales por atender. Ya está guardado y la corrida quedó registrada como `2026-11-16-privacy-check-1`, con 15 hallazgos.

# La autorización y la conservación de los datos · Consultores Asociados del Café Sintéticos · periodo 2026-11

**Fecha de corte:** 2026-11-16 · **Conservación de la política:** 180 días.

**Lo que hay que atender**

| # | Señal | Candidato | Detalle | Cita |
|---|---|---|---|---|
| 1 | `retention_exceeded` | CAN-A09 | El proceso terminó el 2026-04-10. La política conserva los datos hasta el 2026-10-07 (40 días de atraso) y siguen en la carpeta. | `50-ats/exportacion-ats.csv` fila 10 · `30-candidatos/VAC-A3/CAN-A09/hoja-de-vida.pdf` |
| 2 | `consent_missing` | CAN-A04 | No está en el registro de autorizaciones. | `30-candidatos/VAC-A1/CAN-A04/hoja-de-vida.pdf` |
| 3 | `consent_missing` | CAN-A07 | La autorización es del 2026-09-17, posterior a recibir sus datos el 2026-09-05. | `40-autorizaciones/registro-autorizaciones.csv` fila 7 · `30-candidatos/VAC-A2/CAN-A07/hoja-de-vida.pdf` |
| 4 | `protected_data_received` | CAN-A02 | Llegó fotografía. Se excluye del análisis. | `30-candidatos/VAC-A1/CAN-A02/foto.jpg` · `30-candidatos/VAC-A1/CAN-A02/hoja-de-vida.pdf` |
| 5 | `protected_data_received` | CAN-A06 | Llegó fecha de nacimiento. Se excluye del análisis. | `30-candidatos/VAC-A1/CAN-A06/hoja-de-vida.pdf` |
| 6 | `protected_data_received` | CAN-A06 | Llegó fotografía. Se excluye del análisis. | `30-candidatos/VAC-A1/CAN-A06/foto.jpg` · `30-candidatos/VAC-A1/CAN-A06/hoja-de-vida.pdf` |

**El resultado**

| Candidato | Recibido | Autorización | Estado | Conservar hasta | Excluido |
|---|---|---|---|---|---|
| CAN-A01 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-A02 | 2026-09-05 | 2026-09-05 | Entrevista | — | fotografía |
| CAN-A03 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-A04 | 2026-09-05 | — | Entrevista | — | — |
| CAN-A05 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-A06 | 2026-09-05 | 2026-09-05 | Entrevista | — | fecha de nacimiento, fotografía |
| CAN-A07 | 2026-09-05 | 2026-09-17 | Entrevista | — | — |
| CAN-A08 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-A09 | 2026-02-01 | 2026-02-01 | No seleccionado | 2026-10-07 | — |
| CAN-A10 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-A11 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |

- **Procesamiento:** todo lo que llegó se procesó.
- **Preguntas:** no hubo ninguna en esta corrida.
- **Datos excluidos:** no se copian ni se usan; el reporte solo dice que llegaron.
- **Supresión:** no borré ni moví nada. Borrar los datos de CAN-A09 le corresponde a una persona.

El reporte completo está en `estado-talento/901777654-consultores-asociados-del-cafe-sinteticos/seleccion/2026-11/reporte-privacy-check.md`.