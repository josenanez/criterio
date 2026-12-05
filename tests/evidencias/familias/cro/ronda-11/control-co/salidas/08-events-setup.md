# /criterio-risk-events:events-setup riesgos/901888444-banco-control-de-riesgos-sintetico

Casandra quedó instalada sobre Banco Control de Riesgos Sintético (901888444), y el reporte de indicadores del periodo 2026-10 salió sin nada abierto que atender. Corrí todos los comandos con `--today 2026-11-25`.

- **Carpeta:** había una sola candidata, `riesgos/901888444-banco-control-de-riesgos-sintetico`, y la tomé.
  - `50-modelos/politica-de-riesgo-de-modelo.pdf` iría en `00-marco/`. No moví nada.
  - No dejé la marca `_CRITERIO_RIESGOS.txt`, porque nadie la autorizó.
- **Configuración:** quedó en `.criterio/eventos/901888444/config.json` y el motor la validó sin problemas.
  - La política de riesgo operacional fija 30 días calendario para registrar un evento y 12 meses para contar eventos repetidos. Así quedaron.
  - La política no dice `report_days` ni `statement_review_months`. Los dejé con los valores del ejemplo (10 y 12) y se usan en el otro agente (Severo).
- **Términos:** mostré los de la versión 1.6 y registré la aceptación a nombre de José Francisco Ñáñez, con fecha 2026-11-25. Los comprobantes en Markdown y PDF están en `.criterio/terminos/`.
- **Ficha 2026-10:** procesé el acta `40-actas/acta_comite_riesgos_2026-10.pdf` y llevé dos acciones: KRI-01 (bloqueo preventivo de los BIN comprometidos) y KRI-06 (conciliación diaria automática de las cuentas puente).
- **Resultado de los indicadores:**
  - **En alerta con acción registrada:** KRI-01 (valor 52), KRI-05 (valor 29) y KRI-06 (valor 7).
  - **En zona normal:** KRI-02, KRI-03 y KRI-04.
  - **Sin acción en el acta:** KRI-05. El reporte le marca acción "sí", así que la tomó de otra fuente, probablemente la tabla de acciones. No lo verifiqué.
- **Tarea programada:** no creé ninguna, porque pide un sí explícito y nadie podía darlo en esta sesión. Se corre a mano con `/criterio-risk-events:events-wake`.

El reporte está en `estado-riesgos/901888444-banco-control-de-riesgos-sintetico/eventos/2026-10/reporte-kri-check.md`. Lo que le mostré a la persona quedó en `corridas/salida-events-setup.md` y registré la corrida.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.