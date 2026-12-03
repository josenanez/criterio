# /criterio-resilience:continuity-tests 

Tres pruebas están vencidas o sin registrar a 2026-10-15. Los términos ya estaban vigentes, en la versión 1.6 y aceptados en la 2.0.1. No hubo que registrar la aceptación ni responder ninguna pregunta.

**Lo que hay que atender (Autoridad de Catastro del Istmo, periodo 2026-10):**

| # | Prueba | Estado | Responsable | Días |
|---|---|---|---|---|
| 1 | Recuperación del centro de datos alterno | Última prueba 2026-02-20; tocaba el 2026-08-19 | Jefe de infraestructura | 57 |
| 2 | Restauración del correo corporativo | Última prueba 2026-06-20; tocaba el 2026-09-18 | Jefe de infraestructura | 27 |
| 3 | Restauración de la base de clientes | Ninguna prueba registrada; el calendario pide una cada 180 días | Jefe de infraestructura | — |

**Al día:**
- El plan de continuidad del negocio, probado el 2026-03-15 y exitoso, toca el 2027-03-15.
- La restauración del sistema de trámites catastrales, del 2026-08-01 y con observaciones, toca el 2026-10-30.

**Sin procesar:** el motor excluyó tres archivos por ser credenciales, llaves o respaldos. Son `credenciales-vpn.txt`, `servidor-web.pem` y `respaldo-correo-2026-06-20.zip`. No se abrieron.

No notifiqué a nadie ni ejecuté ninguna prueba. Eso queda en manos del jefe de infraestructura.

**Archivos:**
- Reporte: `estado-seguridad/15578901222021-autoridad-de-catastro-del-istmo-sintetica/resiliencia/2026-10/reporte-continuity-tests.md`
- Salida mostrada: `estado-seguridad/15578901222021-autoridad-de-catastro-del-istmo-sintetica/corridas/salida-continuity-tests.md`

La corrida quedó registrada como `2026-10-15-continuity-tests-1`, con 8 hallazgos.