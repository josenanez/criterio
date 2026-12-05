# /criterio-assets:exit-check 

Los términos (versión 1.6) ya estaban vigentes, así que no hizo falta registrar una aceptación nueva.

En el reporte de Banco del Istmo Sintético, periodo 2026-11, corte 2026-11-25, sale una señal:

- **Procesador Regional (Procesamiento de pagos):** es proveedor crítico y no tiene plan de salida. La cita es `40-proveedores/planes-salida.csv`, fila 3.

Los otros dos proveedores no generan señal:

| Proveedor | Servicio | Crítico | Plan de salida | Probado |
|---|---|---|---|---|
| Nube Andina | Infraestructura del core | sí | planes/PS-01.pdf | 2026-05-20 |
| Procesador Regional | Procesamiento de pagos | sí | — | — |
| Mesa de Ayuda Externa | Soporte de primer nivel | no | — | — |

Todo lo que llegó se procesó y la corrida no hizo preguntas.

La corrida quedó registrada con el id `2026-11-25-exit-check-1`. El texto mostrado está en `estado-tecnologia/155612345-2-2019-banco-del-istmo-sintetico/corridas/salida-exit-check.md`.