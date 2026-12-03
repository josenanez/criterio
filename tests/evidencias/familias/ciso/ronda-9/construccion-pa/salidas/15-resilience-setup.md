# /criterio-resilience:resilience-setup seguridad/15577890122017-constructora-del-istmo-sintetica

Amparo quedó configurada para Constructora del Istmo Sintética (15577890122017), periodo 2026-10. En el reporte de la línea de tiempo hay tres incidentes que atender: dos con la contención fuera de plazo y uno sin su revisión posterior.

**Carpeta:** había una sola candidata, ya marcada con `_CRITERIO_SEGURIDAD.txt`, y la tomé. Como ya estaba marcada, no la volví a marcar.

**Lo que no abrí:** tres archivos que el motor excluye por omisión porque son credenciales, llaves o respaldos.
- `00-referencia/credenciales-vpn.txt`
- `10-controles/A.8.24_certificados/servidor-web.pem`
- `90-continuidad/respaldo-correo-2026-06-20.zip`

**Estructura (solo es una sugerencia; no moví nada):** según el inventario, los tres archivos `80-revisiones/INC-CIS-10x_revision.md` irían en `70-incidentes/`.

**Respuestas que tomé.** Para cada pregunta usé la respuesta que sugieren los documentos y la configuración que ya habían dejado Alexis y Guillermo:
- **Entidad y estado:** Constructora del Istmo Sintética, 15577890122017, PA, periodo 2026-10. Lo que encuentro se guarda en `estado-seguridad/15577890122017-constructora-del-istmo-sintetica`.
- **Contención:** crítica 6 h, alta 24 h, media 72 h y baja 168 h. Salen de `politica-respuesta-incidentes.docx`, sección 5; la crítica da 6 h y no las 4 del ejemplo.
- **Revisión posterior:** 15 días calendario desde el cierre (sección 7).
- **Matriz de notificaciones:** CSIRT Panamá en incidentes críticos, 24 h. Autoridad de protección de datos cuando hay datos personales, 72 h. Clientes afectados, 72 h. Comité de riesgos en todos, 48 h.
- **Calendario de continuidad:** las cinco pruebas de `calendario-continuidad.xlsx`, con su tipo y su frecuencia.
- **Términos:** versión 1.6, mostrados tal cual y aceptados por José Francisco Ñáñez el 2026-10-15. El comprobante está en `.criterio/terminos/aceptacion-criterio-resilience-2.0.1-2026-10-15.md` y `.pdf`.

La configuración quedó en `.criterio/resiliencia/15577890122017/config.json`. A la ficha de 2026-10 pasaron seis incidentes, tres revisiones y cuatro pruebas.

---

# La línea de tiempo de cada incidente · Constructora del Istmo Sintética · periodo 2026-10

**Entidad:** Constructora del Istmo Sintética (15577890122017) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 2.0.1 · **Comando:** `incident-timeline`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un incidente se contuvo después del plazo de su severidad en la política, o sigue sin contener pasado ese plazo (`incident_response_late`) | INC-CIS-102 · Acceso indebido a una cuenta privilegiada: alta, contenido en 30 horas y la política da 24 | — | — | — | `70-incidentes/INC-CIS-102_informe.docx, línea de tiempo` |
| 2 | Un incidente se contuvo después del plazo de su severidad en la política, o sigue sin contener pasado ese plazo (`incident_response_late`) | INC-CIS-106 · Malware en una estación de trabajo de finanzas: alta, detectado el 2026-09-28T16:45 y sin contención registrada; la política da 24 horas | — | — | — | `70-incidentes/INC-CIS-106_informe.docx, línea de tiempo` |
| 3 | Un incidente cerrado no tiene su revisión posterior dentro del plazo (`incident_without_review`) | INC-CIS-105: cerrado el 2026-08-25 y sin revisión posterior; la política da 15 días | — | — | 36 | `70-incidentes/INC-CIS-105_informe.docx, línea de tiempo` |

## El resultado

**Plazos de contención de la política:** critica 6 h · alta 24 h · media 72 h · baja 168 h · **Revisión posterior:** 15 días

| Incidente | Severidad | Detectado | Contenido | Horas | Plazo | Cerrado | Revisión |
|---|---|---|---|---|---|---|---|
| INC-CIS-105 · Correo de suplantación con un enlace malicioso | baja | 2026-08-18T10:00 | 2026-08-19T16:00 | 30.00 | 168.00 | 2026-08-25 | — |
| INC-CIS-101 · Ransomware contenido en un servidor de archivos | critica | 2026-09-03T09:10 | 2026-09-03T14:40 | 5.50 | 6.00 | 2026-09-08 | 2026-09-12 |
| INC-CIS-102 · Acceso indebido a una cuenta privilegiada | alta | 2026-09-10T14:00 | 2026-09-11T20:00 | 30.00 | 24.00 | 2026-09-15 | 2026-09-20 |
| INC-CIS-103 · Exfiltración de una base de datos de clientes | critica | 2026-09-22T07:30 | 2026-09-22T13:00 | 5.50 | 6.00 | 2026-09-26 | 2026-09-30 |
| INC-CIS-106 · Malware en una estación de trabajo de finanzas | alta | 2026-09-28T16:45 | — | — | 24.00 | — | — |
| INC-CIS-104 · Indisponibilidad del portal por denegación de servicio | media | 2026-10-01T11:00 | 2026-10-02T07:00 | 20.00 | 72.00 | — | — |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `70-incidentes/INC-CIS-102_informe.docx, línea de tiempo`
- `70-incidentes/INC-CIS-105_informe.docx, línea de tiempo`
- `70-incidentes/INC-CIS-106_informe.docx, línea de tiempo`
- Fuentes técnicas: F-04 (families/criterio-ciso/FUENTES.es.md)

---

**Cuándo vuelvo:** queda sin reloj. Una tarea programada necesita un sí explícito y en esta sesión nadie podía darlo. Para revisar lo que toca, se corre a mano `/criterio-resilience:resilience-wake`.

La corrida quedó registrada como `2026-10-15-resilience-setup-1`. El cálculo dio 8 señales en total. Este reporte muestra 3; las notificaciones fuera de plazo y las pruebas de continuidad y de restauración vencidas salen en `/criterio-resilience:notifications` y `/criterio-resilience:continuity-tests`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.