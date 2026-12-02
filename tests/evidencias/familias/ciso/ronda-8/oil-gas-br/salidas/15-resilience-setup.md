# /criterio-resilience:resilience-setup seguridad/45678912000155-petroleira-da-bacia-de-santos-sintetica

Soy Amparo. Pongo cada incidente al lado de los plazos que se comprometieron y cada prueba de continuidad al lado de su calendario; no notifico a nadie.

**La carpeta:** había una sola candidata y la tomé, porque en esta sesión nadie responde:
1. `seguridad/45678912000155-petroleira-da-bacia-de-santos-sintetica`: ya estaba marcada con `_CRITERIO_SEGURIDAD.txt` (Petroleira da Bacia de Santos (sintética), CNPJ 45678912000155) y tiene las 10 subcarpetas, de `00-referencia/` a `90-continuidad/`.

**Lo que no abro**, porque se excluye por omisión:
- `00-referencia/credenciales-vpn.txt`: por su nombre es una credencial o una llave.
- `10-controles/A.8.24_certificados/servidor-web.pem`: un .pem es una llave, una credencial o un respaldo.
- `90-continuidad/respaldo-correo-2026-06-20.zip`: un .zip es una llave, una credencial o un respaldo.

**Sobre la estructura, solo una sugerencia:** el inventario sugiere que las tres revisiones de `80-revisiones/` irían en `70-incidentes/`. No moví nada. Las procesé como revisiones posteriores, que es lo que son.

**Las respuestas, tomadas de los documentos:**
- **Entidad:** Petroleira da Bacia de Santos (sintética), CNPJ 45678912000155, Brasil. El periodo es 2026-10. Coincide con el setup de Alexis y Guillermo.
- **Contención:** crítica 4 h, alta 24 h, media 72 h y baja 168 h, según la sección 5 de `politica-respuesta-incidentes.docx`.
- **Revisión posterior:** 15 días calendario desde el cierre, según la sección 7 de la misma política.
- **Matriz de notificaciones:**
  - ANP para los incidentes críticos.
  - ANPD y Titulares afectados cuando hay datos personales, con plazo en días hábiles.
  - Clientes afectados cuando hay clientes afectados.
  - Comité de riesgos en todos los casos.
  - El motor reconoce sus columnas, así que no hizo falta `columns.notifications`.
- **Calendario:** 5 pruebas: 1 de continuidad, 1 de recuperación y 3 de restauración. Sus columnas se reconocen.
- **Estado:** `estado-seguridad/45678912000155-petroleira-da-bacia-de-santos-sintetica`.
- **Términos (versión 1.6):** los aceptó José Francisco Ñáñez el 2026-10-15. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-resilience-1.8.0-2026-10-15.md` y en el `.pdf` del mismo nombre.
- **Marca:** la carpeta ya estaba marcada, así que no la volví a marcar.

La configuración quedó en `.criterio/resiliencia/45678912000155/config.json` y el motor no encontró problemas.

Procesé 6 informes de incidente con 10 constancias de notificación, 3 revisiones posteriores y 4 pruebas de continuidad. El motor encontró 9 señales:
- 2 contenciones fuera de plazo.
- 1 revisión posterior que falta.
- 3 notificaciones tardías.
- 1 prueba de continuidad vencida.
- 2 pruebas de restauración vencidas.

Este reporte trae solo las de la línea de tiempo. Las notificaciones salen en `/criterio-resilience:notifications` y las pruebas en `/criterio-resilience:continuity-tests`.

# La línea de tiempo de cada incidente · Petroleira da Bacia de Santos (sintética) · periodo 2026-10

**Entidad:** Petroleira da Bacia de Santos (sintética) (45678912000155) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 1.8.0 · **Comando:** `incident-timeline`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un incidente se contuvo después del plazo de su severidad en la política, o sigue sin contener pasado ese plazo (`incident_response_late`) | INC-PBS-102 · Acceso indebido a una cuenta privilegiada: alta, contenido en 30 horas y la política da 24 | — | — | — | `70-incidentes/INC-PBS-102_informe.docx, línea de tiempo` |
| 2 | Un incidente se contuvo después del plazo de su severidad en la política, o sigue sin contener pasado ese plazo (`incident_response_late`) | INC-PBS-106 · Malware en una estación de trabajo de finanzas: alta, detectado el 2026-09-28T16:45 y sin contención registrada; la política da 24 horas | — | — | — | `70-incidentes/INC-PBS-106_informe.docx, línea de tiempo` |
| 3 | Un incidente cerrado no tiene su revisión posterior dentro del plazo (`incident_without_review`) | INC-PBS-105: cerrado el 2026-08-25 y sin revisión posterior; la política da 15 días | — | — | 36 | `70-incidentes/INC-PBS-105_informe.docx, línea de tiempo` |

## El resultado

**Plazos de contención de la política:** critica 4 h · alta 24 h · media 72 h · baja 168 h · **Revisión posterior:** 15 días

| Incidente | Severidad | Detectado | Contenido | Horas | Plazo | Cerrado | Revisión |
|---|---|---|---|---|---|---|---|
| INC-PBS-105 · Correo de suplantación con un enlace malicioso | baja | 2026-08-18T10:00 | 2026-08-19T16:00 | 30,00 | 168,00 | 2026-08-25 | — |
| INC-PBS-101 · Ransomware contenido en un servidor de archivos | critica | 2026-09-03T09:10 | 2026-09-03T12:40 | 3,50 | 4,00 | 2026-09-08 | 2026-09-12 |
| INC-PBS-102 · Acceso indebido a una cuenta privilegiada | alta | 2026-09-10T14:00 | 2026-09-11T20:00 | 30,00 | 24,00 | 2026-09-15 | 2026-09-20 |
| INC-PBS-103 · Exfiltración de una base de datos de clientes | critica | 2026-09-22T07:30 | 2026-09-22T11:00 | 3,50 | 4,00 | 2026-09-26 | 2026-09-30 |
| INC-PBS-106 · Malware en una estación de trabajo de finanzas | alta | 2026-09-28T16:45 | — | — | 24,00 | — | — |
| INC-PBS-104 · Indisponibilidad del portal por denegación de servicio | media | 2026-10-01T11:00 | 2026-10-02T07:00 | 20,00 | 72,00 | — | — |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

- ¿Las horas de contención por severidad son crítica 4, alta 24, media 72 y baja 168, y la revisión posterior se hace dentro de 15 días calendario del cierre? → Sí, tomado de 00-referencia/politica-respuesta-incidentes.docx, secciones 5 y 7 (sesión de prueba sin interfaz: respuesta sugerida por el documento).
- ¿La matriz de notificaciones de 00-referencia/matriz-notificaciones.xlsx es la vigente, con sus columnas tal como están? → Sí, tal como está: el motor reconoce destinatario, cuando, plazo_horas, plazo_dias_habiles y norma (sesión de prueba sin interfaz: respuesta sugerida por el documento).
- ¿El calendario de continuidad es 00-referencia/calendario-continuidad.csv, con sus columnas tal como están? → Sí, tal como está (sesión de prueba sin interfaz: respuesta sugerida por el documento).

## Fuentes

- `70-incidentes/INC-PBS-102_informe.docx, línea de tiempo`
- `70-incidentes/INC-PBS-105_informe.docx, línea de tiempo`
- `70-incidentes/INC-PBS-106_informe.docx, línea de tiempo`
- Fuentes técnicas: F-04 (families/criterio-ciso/FUENTES.es.md)

**Cuándo vuelvo:** no hay reloj. La tarea programada solo se crea con un sí explícito, y en esta sesión nadie lo dio. Se corre a mano con `/criterio-resilience:resilience-wake`.

La salida quedó guardada en `estado-seguridad/45678912000155-petroleira-da-bacia-de-santos-sintetica/corridas/salida-resilience-setup.md` y registrada como la corrida `2026-10-15-resilience-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.