# /criterio-resilience:resilience-scan 

Los términos estaban vigentes (versión 1.6, aceptada con la 2.5.0), así que no hizo falta registrar aceptación.

Los incidentes, las revisiones y las pruebas ya estaban en la ficha del periodo (6 incidentes, 3 revisiones, 4 pruebas), y no hubo `record_issues`. El inventario no trajo documentos nuevos. Las tres revisiones de `80-revisiones/` salen como "fuera de lugar" (irían en `70-incidentes/`), pero se procesaron igual. Los 3 archivos excluidos (credenciales, llave, respaldo) no se abrieron.

El reporte, con la fecha de corte 2026-10-15, trae 13 señales. Esas señales son lo que hay que atender y no cambié nada de lo que dicen:

- **INC-BCO-103:** robo de datos sin su alcance, permanencia de 76 días antes de la detección, notificación tardía a la Superintendencia, amenaza de publicación para el 2026-10-19 sin decisión del comité, y el Portal de clientes restringido sin plan de continuidad.
- **Otros incidentes:** INC-BCO-102 se contuvo fuera de plazo, INC-BCO-106 sigue sin contención registrada, a INC-BCO-104 le falta la notificación a clientes e INC-BCO-105 no tiene revisión posterior.
- **Continuidad y respaldos:** al Core le pasaron 72 horas sin respaldo (su RPO es de 24). Están vencidas las pruebas del centro de datos alterno y de restauración del correo corporativo, y no hay ninguna de restauración de la base de clientes.

Este comando no notifica, no cierra incidentes ni ejecuta pruebas; eso lo decide una persona.

El reporte completo está en `estado-seguridad/901555123-banco-cordillera-sintetico/corridas/salida-resilience-scan.md`. La corrida quedó registrada como `2026-10-15-resilience-scan-1`, con 13 hallazgos.

No generé el archivo `reporte-resilience-scan.md` por separado. El motor imprimió el reporte en pantalla y no confirmó dónde lo guardó.