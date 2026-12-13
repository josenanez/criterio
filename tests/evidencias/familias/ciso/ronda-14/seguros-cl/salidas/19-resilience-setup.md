# /criterio-resilience:resilience-setup seguridad/965123456-seguros-del-sur-sinteticos

Amparo quedó instalada sobre Seguros del Sur (sintéticos) y la primera ficha de 2026-10 está calculada. El motor encontró 9 señales en total. El reporte `incident-timeline` destaca tres.

**Qué dejé hecho**
- **Configuración:** `.criterio/resiliencia/965123456/config.json`. Los plazos salen de la política de respuesta a incidentes v2.
  - Contención: crítica 4 h, alta 12 h, media 48 h, baja 120 h.
  - Revisión posterior: 14 días calendario.
- **Términos:** aceptó José Francisco Ñáñez (v1.6, 2026-10-15). El comprobante en Markdown y PDF está en `.criterio/terminos/aceptacion-criterio-resilience-2.5.0-2026-10-15.*`.
- **Ficha:** `estado-seguridad/965123456-seguros-del-sur-sinteticos/resiliencia/2026-10/ficha.json`. Lleva 6 incidentes, 3 revisiones y 4 pruebas de continuidad.
- **Calendario:** el motor reconoció sus 5 pruebas sin mapeo adicional.
- **Reporte:** `reporte-incident-timeline.md`, en la misma carpeta.
- **Corrida:** registrada como `2026-10-15-resilience-setup-1`.

**Lo que hay que atender (del reporte)**
- **INC-SEG-102 (alta):** se contuvo en 18 h y la política da 12 h.
- **INC-SEG-106 (alta):** sigue sin contención registrada desde su detección el 2026-09-28, y la política da 12 h.
- **INC-SEG-105 (baja):** cerró el 2026-08-25 y no tiene revisión posterior, con 37 días desde el cierre.

Las otras 6 señales están en `resultados.json`. Son 2 notificaciones tardías, 1 permanencia del atacante sobre el umbral, 1 prueba de continuidad vencida y 2 pruebas de restauración vencidas. No las revisé una por una.

**Decisiones que tomé sin preguntar**
- No abrí tres archivos que el motor excluye: `credenciales-vpn.txt`, `servidor-web.pem` y `respaldo-correo-2026-06-20.zip`.
- Las tres revisiones de `80-revisiones/` están fuera de lugar, porque la estructura las ubica en `70-incidentes/`. No moví nada.
- No creé la marca `_CRITERIO_SEGURIDAD.txt`, porque nadie la autorizó.
- No creé el reloj programado, porque no hubo un sí. A mano: `/criterio-resilience:resilience-wake`.
- Puse todos los incidentes en la ficha de 2026-10, aunque varios son de agosto y septiembre.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.