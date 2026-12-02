# /criterio-assets:asset-check 

Corrida de `asset-check` para 2026-11 (fecha de corte 2026-11-25): de 8 activos, 5 tienen señales abiertas. Tres corren en producción sin soporte y dos no tienen dueño.

Los términos (versión 1.6) ya estaban vigentes, así que no hizo falta registrar la aceptación de nuevo. No hubo preguntas y todo lo que llegó se procesó.

**Producción pasada del fin de soporte, sin excepción aprobada:**
- **A-310**, Servidor do banco de dados de clientes: el soporte terminó el 2025-12-31, hace 329 días.
- **A-101**, Servidor de relatórios: el soporte terminó el 2026-03-31, hace 239 días.
- **A-320**, Sistema operacional do servidor de pagamentos: el soporte terminó el 2026-06-30, hace 148 días.

**Sin dueño en el inventario:**
- **A-210**, Servidor de integração.
- **A-220**, Balanceador de carga.

Renovar, retirar o exceptuar cada activo lo decide el comité de arquitectura. Aquí solo se dice cuál corre sin dueño o sin soporte.

El reporte del motor está en `<estado>/activos/2026-11/reporte-asset-check.md`. Lo que te mostré está guardado, entero y tal cual, en `estado-tecnologia/61234567000188-petroleira-do-espirito-santo-sintetica/corridas/salida-asset-check.md`.

La corrida quedó registrada con el id `2026-11-25-asset-check-1`. El motor la cuenta como 12 hallazgos, aunque el reporte muestra 5 señales. No investigué de dónde sale la diferencia.