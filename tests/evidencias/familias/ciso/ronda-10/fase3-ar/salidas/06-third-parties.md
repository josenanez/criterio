# /criterio-security:third-parties 

Los tres terceros críticos del registro no tienen ninguna evaluación de seguridad registrada.

# Los terceros críticos · Banco de Argentina (sintetizado) · periodo 2026-10

**Fecha de corte:** 2026-10-15 · **Agente:** Alexis, versión 2.2.0

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Evaluación vencida o inexistente | PRV-ARG-01: sin ninguna evaluación registrada; el registro pide una cada 183 días | `00-referencia/terceros_2026-09-30.xlsx` fila 2 |
| 2 | Evaluación vencida o inexistente | PRV-ARG-02: sin ninguna evaluación registrada; el registro pide una cada 183 días | `00-referencia/terceros_2026-09-30.xlsx` fila 3 |
| 3 | Evaluación vencida o inexistente | PRV-ARG-03: sin ninguna evaluación registrada; el registro pide una cada 366 días | `00-referencia/terceros_2026-09-30.xlsx` fila 4 |

## El resultado

| Tercero | Servicio | Crítico | Cada | Última evaluación | Resultado |
|---|---|---|---|---|---|
| PRV-ARG-01 | Autorización y compensación | sí | 183 días | — | — |
| PRV-ARG-02 | Hosting Cloud IaaS | sí | 183 días | — | — |
| PRV-ARG-03 | Envío tokens autenticación | sí | 366 días | — | — |

Todo lo que llegó se procesó. No hubo preguntas en esta corrida. La única fuente es `00-referencia/terceros_2026-09-30.xlsx`.

- **Términos:** estaban vigentes (versión 1.6, aceptada con la versión 2.2.0 del plugin), así que no registré ninguna aceptación nueva.
- **Fecha de la prueba:** pasé `--today 2026-10-15` al reporte y a la corrida.
- **Reporte:** quedó en `estado-seguridad/9100000001-banco-de-argentina-sintetizado/seguridad/2026-10/reporte-third-parties.md`.
- **Salida registrada:** copié el reporte en `corridas/salida-third-parties.md` de esa misma carpeta de estado. La corrida quedó registrada como `2026-10-15-third-parties-1`.
- **Diferencia con el reporte:** el texto de arriba resume la tabla del reporte, sin las columnas vacías. Lo que quedó registrado es el reporte completo, tal como lo escribió el motor.