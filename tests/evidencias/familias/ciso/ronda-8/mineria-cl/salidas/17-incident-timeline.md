# /criterio-resilience:incident-timeline 

Los términos estaban vigentes, así que no hizo falta registrar una aceptación nueva. Tres incidentes piden atención.

# La línea de tiempo de cada incidente · Minera del Desierto de Atacama (sintética) · periodo 2026-10

**Fecha de corte:** 2026-10-15 · **Agente:** Amparo, versión 1.8.0

## Lo que hay que atender

| # | Señal | Qué | Días |
|---|---|---|---|
| 1 | Contenido fuera de plazo (`incident_response_late`) | INC-MDC-102, acceso indebido a una cuenta privilegiada: alta, contenido en 30 horas y la política da 24 | — |
| 2 | Sin contener pasado el plazo (`incident_response_late`) | INC-MDC-106, malware en una estación de trabajo de finanzas: alta, detectado el 2026-09-28T16:45 y sin contención registrada; la política da 24 horas | — |
| 3 | Sin revisión posterior (`incident_without_review`) | INC-MDC-105: cerrado el 2026-08-25 y sin revisión posterior; la política da 15 días | 36 |

## El resultado

Plazos de contención de la política: crítica 4 h, alta 24 h, media 72 h, baja 168 h. Revisión posterior: 15 días.

| Incidente | Severidad | Detectado | Contenido | Horas | Plazo | Cerrado | Revisión |
|---|---|---|---|---|---|---|---|
| INC-MDC-105 · Correo de suplantación | baja | 2026-08-18T10:00 | 2026-08-19T16:00 | 30,00 | 168,00 | 2026-08-25 | — |
| INC-MDC-101 · Ransomware en un servidor de archivos | crítica | 2026-09-03T09:10 | 2026-09-03T12:40 | 3,50 | 4,00 | 2026-09-08 | 2026-09-12 |
| INC-MDC-102 · Acceso indebido a una cuenta privilegiada | alta | 2026-09-10T14:00 | 2026-09-11T20:00 | 30,00 | 24,00 | 2026-09-15 | 2026-09-20 |
| INC-MDC-103 · Exfiltración de una base de datos de clientes | crítica | 2026-09-22T07:30 | 2026-09-22T11:00 | 3,50 | 4,00 | 2026-09-26 | 2026-09-30 |
| INC-MDC-106 · Malware en una estación de finanzas | alta | 2026-09-28T16:45 | — | — | 24,00 | — | — |
| INC-MDC-104 · Denegación de servicio en el portal | media | 2026-10-01T11:00 | 2026-10-02T07:00 | 20,00 | 72,00 | — | — |

## Lo que no se pudo procesar

Tres archivos quedaron excluidos por omisión, porque por su nombre o extensión son credenciales, llaves o respaldos:
- `00-referencia/credenciales-vpn.txt`
- `10-controles/A.8.24_certificados/servidor-web.pem`
- `90-continuidad/respaldo-correo-2026-06-20.zip`

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

Los informes `70-incidentes/INC-MDC-102_informe.docx`, `INC-MDC-105_informe.docx` y `INC-MDC-106_informe.docx` (sección «línea de tiempo»), y la fuente técnica F-04.

---

La salida quedó en `estado-seguridad/766123458-minera-del-desierto-de-atacama-sintetica/corridas/salida-incident-timeline.md`. La corrida quedó registrada como `2026-10-15-incident-timeline-1`. El motor dejó 8 hallazgos en ese registro.

Esta salida resume el reporte del motor y no copia cada línea. La versión completa, con las citas por fila, está en `resiliencia/2026-10/reporte-incident-timeline.md`.