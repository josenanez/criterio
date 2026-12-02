# /criterio-talent:privacy-check 

Revisé la conservación y las autorizaciones de los 11 candidatos de 2026-11. Hay 6 señales por atender y no se borró ni movió ningún dato.

# La autorización y la conservación de los datos · Clínica Altos del Valle Sintética · periodo 2026-11

**Entidad:** Clínica Altos del Valle Sintética (900888321) · **Fecha de corte:** 2026-11-16 · **Agente:** Cándido 1.4.0

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | `retention_exceeded` | CAN-909: su proceso terminó el 2026-04-10. La política conserva los datos 180 días, hasta el 2026-10-07 (40 días de más), y siguen en la carpeta. | `50-ats/exportacion-ats.csv` fila 10 · `30-candidatos/VAC-93/CAN-909/hoja-de-vida.pdf` |
| 2 | `consent_missing` | CAN-904: no está en el registro de autorizaciones. | `30-candidatos/VAC-91/CAN-904/hoja-de-vida.pdf` |
| 3 | `consent_missing` | CAN-907: la autorización es del 2026-09-17, después de recibir sus datos el 2026-09-05. | `40-autorizaciones/registro-autorizaciones.csv` fila 7 · `30-candidatos/VAC-92/CAN-907/hoja-de-vida.pdf` |
| 4 | `protected_data_received` | CAN-902: llegó fotografía. Se excluye del análisis. | `30-candidatos/VAC-91/CAN-902/foto.jpg` · `hoja-de-vida.pdf` |
| 5 | `protected_data_received` | CAN-906: llegó fecha de nacimiento. Se excluye del análisis. | `30-candidatos/VAC-91/CAN-906/hoja-de-vida.pdf` |
| 6 | `protected_data_received` | CAN-906: llegó fotografía. Se excluye del análisis. | `30-candidatos/VAC-91/CAN-906/foto.jpg` · `hoja-de-vida.pdf` |

## El resultado

**Conservación de la política:** 180 días.

| Candidato | Recibido | Autorización | Estado | Conservar hasta | Excluido |
|---|---|---|---|---|---|
| CAN-901 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-902 | 2026-09-05 | 2026-09-05 | Entrevista | — | fotografía |
| CAN-903 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-904 | 2026-09-05 | — | Entrevista | — | — |
| CAN-905 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-906 | 2026-09-05 | 2026-09-05 | Entrevista | — | fecha de nacimiento, fotografía |
| CAN-907 | 2026-09-05 | 2026-09-17 | Entrevista | — | — |
| CAN-908 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-909 | 2026-02-01 | 2026-02-01 | No seleccionado | 2026-10-07 | — |
| CAN-910 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-911 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |

Lo excluido no se copia ni se usa: aquí solo se dice que llegó.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Las respondí con los documentos de la entidad:
- **Carpeta de talento:** `talento/900888321-clinica-altos-del-valle-sintetica`.
- **Entidad:** Clínica Altos del Valle Sintética, NIT 900888321, CO.
- **Periodo:** 2026-11.
- **Plazo de cobertura de una vacante:** 30 días calendario.
- **Conservación de los datos de un candidato:** 180 días.
- **Estándar:** CUOC, el mismo de Norma.
- **Publicar los reportes en Rostrum:** no.
- **Términos 1.6:** aceptados por José Francisco Ñáñez, 2026-11-16.

## Fuentes

- `30-candidatos/VAC-91/CAN-902/foto.jpg` y `hoja-de-vida.pdf`
- `30-candidatos/VAC-91/CAN-904/hoja-de-vida.pdf`
- `30-candidatos/VAC-91/CAN-906/foto.jpg` y `hoja-de-vida.pdf`
- `30-candidatos/VAC-92/CAN-907/hoja-de-vida.pdf`
- `30-candidatos/VAC-93/CAN-909/hoja-de-vida.pdf`
- `40-autorizaciones/registro-autorizaciones.csv`
- `50-ats/exportacion-ats.csv`

La corrida quedó registrada como `2026-11-16-privacy-check-1`. La salida completa está en `estado-talento/900888321-clinica-altos-del-valle-sintetica/corridas/salida-privacy-check.md`. La supresión de los datos de CAN-909 la tiene que hacer una persona.