# /criterio-vulnerability:unpatchable-check 

Corrí `unpatchable-check` para Banco Cordillera (sintético, 901555123), periodo 2026-10, con fecha 2026-10-15. Los términos ya estaban vigentes (versión 1.6, aceptada con la 2.5.0), así que no registré ninguna aceptación nueva.

Hay dos señales por atender:

1. **Sin soporte:** `bco-correo-01` (Correo Sintético 2016 CU23) perdió el soporte del fabricante el 2025-10-14. Van 366 días y el responsable es el jefe de infraestructura. Las citas son `inventario-activos.xlsx` fila 8 y `fin-de-soporte.csv` fila 2.
2. **KEV sin evidencia:** `bco-fw-borde-01` tiene CVE-2099-12002, que está en el catálogo KEV y figura mitigada sin evidencia de la mitigación. Las citas son `seguimiento.xlsx` fila 6 y `known_exploited_vulnerabilities.csv` fila 3.

`bco-db-01` y `bco-ad-01` siguen con soporte. `bco-web-01` también está en KEV (CVE-2099-11003), pero sí tiene evidencia de mitigación en `mitigacion-web-01.pdf`.

El motor excluyó tres archivos por ser credenciales, llaves o respaldos: `credenciales-vpn.txt`, `servidor-web.pem` y `respaldo-correo-2026-06-20.zip`. No los abrí. Nadie tuvo que responder preguntas en esta corrida.

Guardé el reporte entero en `estado-seguridad/901555123-banco-cordillera-sintetico/corridas/salida-unpatchable-check.md`. La corrida quedó registrada como `2026-10-15-unpatchable-check-1`.

La corrida registró 14 hallazgos, pero el reporte solo muestra dos señales. No averigüé de dónde sale esa diferencia.