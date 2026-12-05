# /criterio-remediation:remediation-setup auditoria/901777321-banco-andino-sintetico

Remedios quedó instalada sobre Banco Andino Sintético (901777321), y el primer reporte de planes de acción (`action-status`) salió con 3 señales.

- **Configuración:** está en `.criterio/seguimiento/901777321-banco-andino-sintetico/config.json`. El periodo es 2026-11 y se permiten 2 reprogramaciones, según la metodología. No se publica en Rostrum. El estado queda en `estado-auditoria/901777321-banco-andino-sintetico`.
- **Términos:** José Francisco Ñáñez aceptó la versión 1.6 el 2026-11-24. El comprobante está en `.criterio/terminos/aceptacion-criterio-remediation-1.7.0-2026-11-24.md` y `.pdf`.
- **Marca:** no dejé `_CRITERIO_AUDITORIA.txt` en la carpeta, porque nadie la autorizó.
- **Primera ficha:** registré una evidencia (H-20) y dos hallazgos del revisor fiscal (RF-01 y RF-02).
- **Señales del reporte `action-status`:**
  - **H-03 vencido:** el plan de acción pasó su fecha del 2026-09-30, hace 55 días, sin evidencia ni explicación documentada del atraso (norma 15.2).
  - **H-02 sin responsable:** el hallazgo se comunicó el 2026-04-30 y su plan no tiene responsable (norma 15.1).
  - **H-03 reprogramado de más:** su fecha se corrió 3 veces y la metodología permite 2.
- **Otras señales:** al calcular el periodo salieron 5 señales más, que este reporte no muestra:
  - un requerimiento del supervisor vencido
  - un cierre sin evidencia
  - un riesgo aceptado sin escalar
  - un hallazgo externo sin seguimiento
  - un hallazgo repetido

  Salen en los otros comandos, como `closure-check` y `committee-brief`.
- **Reloj:** no creé la tarea programada, porque nadie respondió. Para revisar lo que toca, corre `/criterio-remediation:remediation-wake`.
- **Registro:** la salida completa y la corrida quedaron en `estado-auditoria/901777321-banco-andino-sintetico/corridas/`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.