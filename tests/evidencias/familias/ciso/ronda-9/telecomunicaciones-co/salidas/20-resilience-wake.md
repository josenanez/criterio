# /criterio-resilience:resilience-wake 

Hoy (2026-10-15) solo tocaba el escaneo de resiliencia (`resilience-scan`) y nadie dejó peticiones. No llegaron documentos nuevos, cambiados ni borrados, y la ficha ya tenía todo lo que hay en la carpeta; esta corrida no cambió nada. El inventario marca las tres revisiones de `80-revisiones/` como fuera de lugar, pero son revisiones posteriores a incidentes, así que las dejé donde están (respuesta sugerida según su contenido).

# Qué cambió en la respuesta · Operador de Fibra del Pacífico Sintético · periodo 2026-10

**Entidad:** Operador de Fibra del Pacífico Sintético (901999123) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 2.0.1 · **Comando:** `resilience-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una notificación que pide la matriz —al supervisor, a la autoridad de datos, a los clientes— se hizo tarde o no se hizo (`incident_notification_late`) | INC-OFP-103 → Comisión de Regulación de Comunicaciones: notificado el 2026-09-23T13:30, 6 horas después del plazo de 24 horas (Reglamento sectorial de ciberseguridad (sintético)) | — | — | — | `00-referencia/matriz-notificaciones.xlsx` fila 2 · `70-incidentes/INC-OFP-103_notificacion-comision-de-regulacion-de-comunicaciones.pdf` |
| 2 | Una notificación que pide la matriz —al supervisor, a la autoridad de datos, a los clientes— se hizo tarde o no se hizo (`incident_notification_late`) | INC-OFP-104 → Clientes afectados: la matriz pide notificar en 72 horas (Política de comunicación con clientes) y la ficha no registra la notificación | — | — | — | `00-referencia/matriz-notificaciones.xlsx` fila 4 · `70-incidentes/INC-OFP-104_informe.docx, línea de tiempo` |
| 3 | La prueba del plan de continuidad o de recuperación pasó su fecha, o no hay ninguna (`continuity_test_overdue`) | Recuperación del centro de datos alterno: la última prueba es del 2026-02-20; tocaba el 2026-08-19 | — | Jefe de infraestructura | 57 | `00-referencia/calendario-continuidad.csv` fila 3 · `90-continuidad/prueba_recuperacion-del-centro-de-datos-alterno_2026-02-20.pdf` |
| 4 | La prueba de restauración de un respaldo crítico pasó su fecha, o no hay ninguna (`restore_test_overdue`) | Restauración del correo corporativo: la última prueba es del 2026-06-20; tocaba el 2026-09-18 | — | Jefe de infraestructura | 27 | `00-referencia/calendario-continuidad.csv` fila 5 · `90-continuidad/prueba_restauracion-del-correo-corporativo_2026-06-20.pdf` |
| 5 | Un incidente se contuvo después del plazo de su severidad en la política, o sigue sin contener pasado ese plazo (`incident_response_late`) | INC-OFP-102 · Acceso indebido a una cuenta privilegiada: alta, contenido en 18 horas y la política da 12 | — | — | — | `70-incidentes/INC-OFP-102_informe.docx, línea de tiempo` |
| 6 | Un incidente se contuvo después del plazo de su severidad en la política, o sigue sin contener pasado ese plazo (`incident_response_late`) | INC-OFP-106 · Malware en una estación de trabajo de finanzas: alta, detectado el 2026-09-28T16:45 y sin contención registrada; la política da 12 horas | — | — | — | `70-incidentes/INC-OFP-106_informe.docx, línea de tiempo` |
| 7 | La prueba de restauración de un respaldo crítico pasó su fecha, o no hay ninguna (`restore_test_overdue`) | Restauración de la base de clientes: ninguna prueba registrada; el calendario pide una cada 180 días | — | Jefe de infraestructura | — | `00-referencia/calendario-continuidad.csv` fila 6 |
| 8 | Un incidente cerrado no tiene su revisión posterior dentro del plazo (`incident_without_review`) | INC-OFP-105: cerrado el 2026-08-25 y sin revisión posterior; la política da 10 días | — | — | 41 | `70-incidentes/INC-OFP-105_informe.docx, línea de tiempo` |

## El resultado

**En la ficha:** 6 incidentes, 3 revisiones posteriores y 4 pruebas.

**Excluidos por omisión:** 3 archivos —credenciales, llaves o respaldos— que el motor no abre: `00-referencia/credenciales-vpn.txt`, `10-controles/A.8.24_certificados/servidor-web.pem`, `90-continuidad/respaldo-correo-2026-06-20.zip`.

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/calendario-continuidad.csv`
- `00-referencia/matriz-notificaciones.xlsx`
- `70-incidentes/INC-OFP-102_informe.docx, línea de tiempo`
- `70-incidentes/INC-OFP-103_notificacion-comision-de-regulacion-de-comunicaciones.pdf`
- `70-incidentes/INC-OFP-104_informe.docx, línea de tiempo`
- `70-incidentes/INC-OFP-105_informe.docx, línea de tiempo`
- `70-incidentes/INC-OFP-106_informe.docx, línea de tiempo`
- `90-continuidad/prueba_recuperacion-del-centro-de-datos-alterno_2026-02-20.pdf`
- `90-continuidad/prueba_restauracion-del-correo-corporativo_2026-06-20.pdf`
- Fuentes técnicas: F-04 (families/criterio-ciso/FUENTES.es.md)

---

Registré las dos corridas con el caso `2026-10`: `2026-10-15-resilience-scan-2` y `2026-10-15-resilience-wake-1`. No notifiqué a nadie, no cerré ningún incidente ni ejecuté pruebas, y no abrí los tres archivos excluidos. Quién atiende cada uno de los 8 puntos lo decide una persona.