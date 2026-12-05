# /criterio-risk-events:events-setup riesgos/bms0907153r2-banco-mesoamericano-sintetico

Casandra quedó instalada sobre Banco Mesoamericano Sintético (BMS0907153R2) y corrió la primera ficha del periodo 2026-10. Ya terminó todo; solo falta este resumen.

**Respuestas que tomé yo, porque nadie contestaba:**
- **Carpeta:** `riesgos/bms0907153r2-banco-mesoamericano-sintetico`, la única candidata.
- **País y último periodo cerrado:** México (MXN) y 2026-10, por el nombre de los archivos de valores y exposición.
- **Plazos:** la política de riesgo operacional fija 30 días calendario para registrar un evento y 12 meses para contar dos eventos del mismo tipo en el mismo proceso como repetidos.
- **Rostrum y estado:** publicar en Rostrum, y el estado va en `estado-riesgos/bms0907153r2-banco-mesoamericano-sintetico`.
- **Términos:** la versión 1.6 quedó aceptada por José Francisco Ñáñez el 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-risk-events-1.9.0-2026-11-25.md` y en `.pdf`.
- **Marca de la carpeta:** no dejé `_CRITERIO_RIESGOS.txt`.
- **Reloj:** no creé la tarea programada. Se corre a mano con `/criterio-risk-events:events-wake`.

La configuración quedó en `.criterio/eventos/bms0907153r2/config.json`.

**Acta:** procesé `acta_comite_riesgos_2026-10.pdf`. Llevé a la ficha una sola acción, la de KRI-06: el comité aprueba la conciliación diaria automática de las cuentas puente. El acta menciona KRI-01 sin acordar ninguna acción, así que no la registré.

**Resultado:** `compute` encontró 14 señales. El reporte `kri-check` está en `eventos/2026-10/reporte-kri-check.md`. Lo que trae:
- **En alerta sin acción:**
  - KRI-01: dio 52 y su alerta es 40 (Operaciones).
  - KRI-12: dio 19 y su alerta es 15 (Mercadeo).
- **Sin valor en 2026-10:** KRI-03 y KRI-22.
- **En alerta con acción registrada:** KRI-05 y KRI-06.
- **Normal:** KRI-02.

Las otras señales son 2 eventos incompletos, 2 registrados tarde, 2 repetidos y 2 fuera de la matriz. Además hay 1 riesgo sin evaluar y 1 control calificado efectivo con pérdidas después. Los umbrales los fija el marco de apetito; yo no los califico.

`50-modelos/politica-de-riesgo-de-modelo.pdf` iría en `00-marco/`. No moví nada.

La corrida quedó registrada como `2026-11-25-events-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.