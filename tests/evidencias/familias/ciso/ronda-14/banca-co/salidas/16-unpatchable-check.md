# /criterio-vulnerability:unpatchable-check 

Los términos estaban vigentes (versión 1.6, aceptada con la 2.5.0), así que no hizo falta registrar una aceptación nueva. Corrí el reporte con `--today 2026-10-15`. Dos hallazgos requieren atención:

- **Fin de soporte:** `bco-correo-01` (Correo Sintético 2016 CU23) lleva 366 días sin soporte del fabricante, desde el 2025-10-14. El responsable es el Jefe de infraestructura. La cita es `00-referencia/inventario-activos.xlsx` fila 8 y `00-referencia/fin-de-soporte.csv` fila 2.
- **KEV sin evidencia:** `bco-fw-borde-01` · CVE-2099-12002 está en el catálogo KEV y figura mitigada sin evidencia de la mitigación. La cita es `60-remediacion/seguimiento.xlsx` fila 6 y `50-escaneos/known_exploited_vulnerabilities.csv` fila 3.

Los otros dos activos del inventario, `bco-db-01` y `bco-ad-01`, siguen dentro de soporte. `bco-web-01` · CVE-2099-11003 sí tiene evidencia de mitigación, en `60-remediacion/mitigacion-web-01.pdf`.

El motor no abrió tres archivos por ser credenciales, llaves o respaldos: `credenciales-vpn.txt`, `servidor-web.pem` y `respaldo-correo-2026-06-20.zip`. No hizo preguntas en esta corrida.

El reporte completo está en `estado-seguridad/901555123-banco-cordillera-sintetico/corridas/salida-unpatchable-check.md`. La corrida quedó registrada como `2026-10-15-unpatchable-check-1`.