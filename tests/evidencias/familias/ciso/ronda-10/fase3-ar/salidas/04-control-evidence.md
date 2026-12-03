# /criterio-security:control-evidence 

Reporte del periodo 2026-09, que es el de la ficha vigente. Tres controles aplicables figuran implementados y no tienen evidencia de que operaron. Los otros dos tienen evidencia dentro de su periodicidad.

Mi primer intento usó 2026-10, que no tiene ficha, y mostraba los cinco controles sin evidencia. Lo repetí con 2026-09, el periodo de la configuración.

Los términos estaban vigentes (versión 1.6, aceptados por José Francisco Ñáñez el 2026-10-15), así que no hubo que registrar nada.

# Los controles contra su evidencia · Banco de Argentina (sintetizado) · periodo 2026-09

**Fecha de corte:** 2026-10-15 · **Agente:** Alexis, versión 2.2.0 · **Comando:** `control-evidence`

## Lo que hay que atender

| # | Control | Señal | Responsable | Cita |
|---|---|---|---|---|
| 1 | A.5.19 · Seguridad de la información en relaciones con proveedores | Figura «Implementado» y la ficha no tiene ninguna evidencia de que operó | Riesgo Terceros | `00-referencia/declaracion-aplicabilidad_2026-09-30.xlsx` fila 3 |
| 2 | A.5.24 · Planificación y preparación de gestión de incidentes | Figura «Implementado» y la ficha no tiene ninguna evidencia de que operó | CSIRT Interno | `00-referencia/declaracion-aplicabilidad_2026-09-30.xlsx` fila 6 |
| 3 | A.8.8 · Gestión de vulnerabilidades técnicas | Figura «Implementado» y la ficha no tiene ninguna evidencia de que operó | Infraestructura TI | `00-referencia/declaracion-aplicabilidad_2026-09-30.xlsx` fila 4 |

## El resultado

| Control | Estado | Evidencias | La más reciente | Vence |
|---|---|---|---|---|
| 5.15 · Control de acceso | Implementado | 1 | 2026-09-30 | 2026-12-31 |
| 5.19 · Seguridad de la información en relaciones con proveedores | Implementado | 0 | — | — |
| 8.8 · Gestión de vulnerabilidades técnicas | Implementado | 0 | — | — |
| 8.13 · Respaldo de la información | Implementado | 1 | 2026-09-30 | 2026-10-31 |
| 5.24 · Planificación y preparación de gestión de incidentes | Implementado | 0 | — | — |

Ningún control se declara cumplido aquí: se dice cuál no tiene evidencia de que operó.

**Lo que no se pudo procesar:** todo lo que llegó se procesó.

**Preguntas que hizo:** entidad Banco de Argentina (sintetizado), 9100000001 (sintética), GT, ARS. Periodo 2026-09. Estado en `estado-seguridad/9100000001-banco-de-argentina-sintetizado`. Marca de carpeta `_CRITERIO_SEGURIDAD.txt`: sí (respuesta sugerida, sesión de prueba).

**Fuentes:** `00-referencia/declaracion-aplicabilidad_2026-09-30.xlsx`

La corrida quedó registrada como `2026-10-15-control-evidence-1` con 8 hallazgos. La salida completa está en `corridas/salida-control-evidence.md`, dentro de la carpeta de estado.

La tabla de arriba es un resumen mío del reporte. El texto completo y exacto del motor está en `seguridad/2026-09/reporte-control-evidence.md`. El mismo comando dejó también `seguridad/2026-10/reporte-control-evidence.md`, el del primer intento, que conviene ignorar.