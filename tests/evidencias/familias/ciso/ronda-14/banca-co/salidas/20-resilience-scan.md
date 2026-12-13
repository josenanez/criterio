# /criterio-resilience:resilience-scan 

Ya terminé el escaneo, y la corrida quedó registrada como `2026-10-15-resilience-scan-1` con 13 señales. Corrí `terminos`, `inventario`, `excluidos`, los tres `convertir`, `compute` y `reporte`, y anoté la corrida.

Términos vigentes; la ficha del periodo ya traía todos los incidentes, revisiones y pruebas, así que no hubo que llevar nada nuevo. No registré aceptación de términos. Pasé `--today 2026-10-15` a `compute`, `reporte` y `corrida`. `terminos`, `inventario`, `excluidos` y `convertir` no aceptan esa bandera.

El reporte completo está en `estado-seguridad/901555123-banco-cordillera-sintetico/corridas/salida-resilience-scan.md` y en `resiliencia/2026-10/reporte-resilience-scan.md`.

Las 13 señales, con las cifras que da el motor:
- **INC-BCO-103** (robo de datos):
  - Sin el alcance de lo extraído, 23 días después de detectarlo.
  - Amenaza de publicación con fecha 2026-10-19 y sin decisión del comité de crisis.
  - 76 días entre la primera evidencia y la detección; el umbral es 30.
  - Notificación a la Superintendencia 6 horas tarde.
  - El Portal de clientes se restringió sin plan de continuidad.
- **INC-BCO-104:** falta la notificación a clientes, que la matriz pide en 72 horas.
- **INC-BCO-102 e INC-BCO-106:** contención tardía; el segundo sigue sin contención registrada.
- **INC-BCO-105:** cerrado sin revisión posterior, 41 días después.
- **Core bancario:** 72.0 horas sin respaldo exitoso, con un RPO de 24.
- **Pruebas vencidas:**
  - Recuperación del centro de datos alterno.
  - Restauración del correo corporativo.
  - Restauración de la base de clientes, que nunca se ha probado.

Dos cosas que no se pudieron resolver:
- **Preguntas sin respuesta:** el alcance de los datos extraídos y el acta del comité de crisis, porque la sesión no tiene interfaz.
- **Archivos no abiertos:** `credenciales-vpn.txt`, `servidor-web.pem` y `respaldo-correo-2026-06-20.zip`, excluidos por ser credenciales, llaves o respaldos.

El inventario también marca las tres revisiones de `80-revisiones/` como fuera de lugar, porque irían en `70-incidentes/`. No las moví.