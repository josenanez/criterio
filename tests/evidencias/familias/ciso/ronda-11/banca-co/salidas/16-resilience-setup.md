# /criterio-resilience:resilience-setup seguridad/901555123-banco-cordillera-sintetico

Amparo quedó instalada sobre Banco Cordillera Sintético (901555123), y la primera ficha de 2026-10 está procesada. No notifiqué a nadie ni abrí credenciales, llaves o respaldos. Nadie respondió preguntas; todo salió de los documentos.

**Configuración**
- Quedó en `.criterio/resiliencia/901555123/config.json`.
- Contención según la política de respuesta a incidentes (versión 2, sección 5): crítica 4 h, alta 24 h, media 72 h, baja 168 h.
- Revisión posterior (sección 7): 10 días calendario.
- La matriz de notificaciones (4 destinatarios) y el calendario de continuidad (5 pruebas) se reconocieron sin mapeo.

**Términos**
- Texto mostrado tal cual (versión 1.6): «Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal».
- Registrados a nombre de José Francisco Ñáñez, 2026-10-15.
- Comprobante: `.criterio/terminos/aceptacion-criterio-resilience-2.2.1-2026-10-15.md` y `.pdf`.

**Lo excluido y no abierto**
- `00-referencia/credenciales-vpn.txt`: por su nombre es una credencial.
- `10-controles/A.8.24_certificados/servidor-web.pem`: es una llave.
- `90-continuidad/respaldo-correo-2026-06-20.zip`: es un respaldo.

**Ficha del periodo**
- Llevé a la ficha 6 incidentes, 3 revisiones y 4 pruebas.
- Las 3 revisiones están en `80-revisiones/`, y el inventario sugiere `70-incidentes/`. No moví nada.

**Señales del periodo (9)**
- **Respuesta tardía (2):**
  - INC-BCO-102 se contuvo en 30 h y la política da 24 h.
  - INC-BCO-106 (alta) no tiene contención registrada desde su detección, el 2026-09-28.
- **Sin revisión posterior (1):** INC-BCO-105 se cerró el 2026-08-25, lleva 41 días y no tiene revisión (la política da 10).
- **Otras señales:** el motor también marcó 2 de notificación tardía, 1 de respaldo fuera del RPO, 1 prueba de continuidad vencida y 2 de restauración vencidas. No generé esos reportes; salen con `/criterio-resilience:notifications`, `/criterio-resilience:backup-check` y `/criterio-resilience:continuity-tests`.

El reporte `incident-timeline` quedó en `estado-seguridad/901555123-banco-cordillera-sintetico/resiliencia/2026-10/reporte-incident-timeline.md`. La corrida quedó registrada como `2026-10-15-resilience-setup-1`.

**Cuándo vuelvo:** sin reloj. No se programó ninguna tarea; se corre a mano con `/criterio-resilience:resilience-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.