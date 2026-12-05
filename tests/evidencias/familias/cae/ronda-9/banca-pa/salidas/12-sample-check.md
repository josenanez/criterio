# /criterio-audit-work:sample-check 

Dos muestras de la entidad Banco Interoceánico Sintético (155687654-2-2015) necesitan atención del auditor. Los términos de la versión 1.6.0 ya estaban vigentes, así que no registré ninguna aceptación nueva.

1. **AT-2026-10, Conciliaciones:** la muestra es de 12 y la metodología pide al menos 25 (`20-trabajos/muestras.csv`, fila 5).
2. **AT-2026-09, Desembolsos:** la muestra aleatoria no se reproduce. Con la semilla 20261102 sobre 400 partidas, 27 de las 30 seleccionadas no son las que da la semilla (`20-trabajos/muestras.csv`, fila 4, y `20-trabajos/poblacion-pagos-2026.csv`).

De las otras dos muestras, la de AT-2026-07 Pagos a proveedores sí se reproduce. La de Contratos de alto valor (también AT-2026-07) es por juicio y no lleva semilla.

La salida quedó en `estado-auditoria/155687654-2-2015-banco-interoceanico-sintetico/corridas/salida-sample-check.md`, y el motor registró la corrida como `2026-11-24-sample-check-1`.

Antes de escribir la salida creé una carpeta `corridas` vacía por error dentro de `.criterio/trabajos/155687654-2-2015/`. La borré y no queda nada de ella.