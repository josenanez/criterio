# /criterio-talent:privacy-check 

Los términos (versión 1.6) ya estaban vigentes, así que no registré ninguna aceptación nueva. El reporte de privacidad del periodo 2026-11, con corte al 2026-11-16, encontró 6 señales abiertas.

# La autorización y la conservación de los datos · Ensambladora del Callao Sintética · periodo 2026-11

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | `retention_exceeded` | CAN-809: su proceso terminó el 2026-06-09. La política conserva los datos 120 días, hasta el 2026-10-07, y siguen en la carpeta. | 40 | `50-ats/exportacion-ats.csv` fila 10 · `30-candidatos/VAC-83/CAN-809/hoja-de-vida.pdf` |
| 2 | `consent_missing` | CAN-804: no está en el registro de autorizaciones. | — | `30-candidatos/VAC-81/CAN-804/hoja-de-vida.pdf` |
| 3 | `consent_missing` | CAN-807: la autorización es del 2026-09-17, después de recibir sus datos el 2026-09-05. | — | `40-autorizaciones/registro-autorizaciones.csv` fila 7 · `30-candidatos/VAC-82/CAN-807/hoja-de-vida.pdf` |
| 4 | `protected_data_received` | CAN-802: llegó fotografía. Se excluye del análisis. | — | `30-candidatos/VAC-81/CAN-802/foto.jpg` · `hoja-de-vida.pdf` |
| 5 | `protected_data_received` | CAN-806: llegó fecha de nacimiento. Se excluye del análisis. | — | `30-candidatos/VAC-81/CAN-806/hoja-de-vida.pdf` |
| 6 | `protected_data_received` | CAN-806: llegó fotografía. Se excluye del análisis. | — | `30-candidatos/VAC-81/CAN-806/foto.jpg` · `hoja-de-vida.pdf` |

## El resultado

**Conservación de la política:** 120 días.

| Candidato | Recibido | Autorización | Estado | Conservar hasta | Excluido |
|---|---|---|---|---|---|
| CAN-801 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-802 | 2026-09-05 | 2026-09-05 | Entrevista | — | fotografía |
| CAN-803 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-804 | 2026-09-05 | — | Entrevista | — | — |
| CAN-805 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-806 | 2026-09-05 | 2026-09-05 | Entrevista | — | fecha de nacimiento, fotografía |
| CAN-807 | 2026-09-05 | 2026-09-17 | Entrevista | — | — |
| CAN-808 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-809 | 2026-03-01 | 2026-03-01 | No seleccionado | 2026-10-07 | — |
| CAN-810 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |

Lo excluido no se copia ni se usa: aquí solo se dice que llegó.

**Lo que no se pudo procesar:** todo lo que llegó se procesó. **Preguntas que hizo:** ninguna.

**Fuentes:** las nueve rutas citadas arriba, entre ellas `40-autorizaciones/registro-autorizaciones.csv` y `50-ats/exportacion-ats.csv`.

No borré ni moví ningún dato. Dije cuáles pasaron su conservación, y la supresión la decide una persona.

La salida quedó en `estado-talento/20608765432-ensambladora-del-callao-sintetica/corridas/salida-privacy-check.md`. La corrida quedó registrada como `2026-11-16-privacy-check-1`, con 13 hallazgos.