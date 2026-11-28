# /criterio-resilience:incident-timeline 

Tres incidentes del periodo 2026-10 piden atención. El motor escribió el reporte y la corrida quedó registrada como `2026-10-15-incident-timeline-1`. Los términos ya estaban vigentes (versión 1.6, aceptada el 2026-10-15), así que no hubo que registrar nada.

# La línea de tiempo de cada incidente · Banco del Canal Sintético · periodo 2026-10

**Entidad:** Banco del Canal Sintético (15566543222013) · **Fecha de corte:** 2026-10-15 · **Agente:** Amparo, versión 1.6.0

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Contención fuera de plazo (`incident_response_late`) | INC-BCN-102 · Acceso indebido a una cuenta privilegiada: alta, contenido en 30 horas y la política da 24 | `70-incidentes/INC-BCN-102_informe.docx, línea de tiempo` |
| 2 | Sin contención pasado el plazo (`incident_response_late`) | INC-BCN-106 · Malware en una estación de trabajo de finanzas: alta, detectado el 2026-09-28T16:45 y sin contención registrada; la política da 24 horas | `70-incidentes/INC-BCN-106_informe.docx, línea de tiempo (contención: pendiente; cierre: abierto)` |
| 3 | Sin revisión posterior (`incident_without_review`) | INC-BCN-105: cerrado el 2026-08-25 y sin revisión posterior; la política da 15 días (36 días) | `70-incidentes/INC-BCN-105_informe.docx, línea de tiempo` |

## El resultado

**Plazos de contención:** crítica 4 h · alta 24 h · media 72 h · baja 168 h. **Revisión posterior:** 15 días.

| Incidente | Severidad | Detectado | Contenido | Horas | Plazo | Cerrado | Revisión |
|---|---|---|---|---|---|---|---|
| INC-BCN-105 · Correo de suplantación | baja | 2026-08-18T10:00 | 2026-08-19T16:00 | 30.00 | 168.00 | 2026-08-25 | — |
| INC-BCN-101 · Ransomware en servidor de archivos | crítica | 2026-09-03T09:10 | 2026-09-03T12:40 | 3.50 | 4.00 | 2026-09-08 | 2026-09-12 |
| INC-BCN-102 · Acceso indebido a cuenta privilegiada | alta | 2026-09-10T14:00 | 2026-09-11T20:00 | 30.00 | 24.00 | 2026-09-15 | 2026-09-20 |
| INC-BCN-103 · Exfiltración de base de datos de clientes | crítica | 2026-09-22T07:30 | 2026-09-22T11:00 | 3.50 | 4.00 | 2026-09-26 | 2026-09-30 |
| INC-BCN-106 · Malware en estación de finanzas | alta | 2026-09-28T16:45 | — | — | 24.00 | — | — |
| INC-BCN-104 · Denegación de servicio al portal | media | 2026-10-01T11:00 | 2026-10-02T07:00 | 20.00 | 72.00 | — | — |

## Lo que no se pudo procesar

Tres archivos quedaron excluidos por omisión, porque son credenciales, llaves o respaldos. No se abrieron.
- `00-referencia/credenciales-vpn.txt`
- `10-controles/A.8.24_certificados/servidor-web.pem`
- `90-continuidad/respaldo-correo-2026-06-20.zip`

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `70-incidentes/INC-BCN-102_informe.docx`, `70-incidentes/INC-BCN-105_informe.docx` y `70-incidentes/INC-BCN-106_informe.docx`, línea de tiempo
- F-04 (`families/criterio-ciso/FUENTES.es.md`)

**Dónde quedó todo:**
- **Reporte del motor:** `<espacio>/estado-seguridad/15566543222013-banco-del-canal-sintetico/resiliencia/2026-10/reporte-incident-timeline.md`.
- **Salida mostrada:** `<espacio>/estado-seguridad/15566543222013-banco-del-canal-sintetico/corridas/salida-incident-timeline.md`.

**Qué hacer con esto es de una persona.** Este comando no declara ni cierra incidentes ni notifica a nadie.