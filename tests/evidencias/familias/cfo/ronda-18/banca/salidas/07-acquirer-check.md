# /criterio-finance:acquirer-check 

Periodo 2026-09: no hay adquirentes en `70-operaciones/adquirentes/`, así que no hay ventas ni liquidaciones que cruzar y la tarifa no se pudo comparar. Si Banco Andino tiene datáfonos o pasarelas, hay que cargar sus exportaciones de ventas y liquidaciones en esa carpeta. También hace falta la tarifa pactada en `00-referencia/tarifas-adquirentes`, o el contrato si no existe esa referencia. Sin eso no la supongo.

Los términos (versión 1.6) ya estaban vigentes y registrados a nombre de José Francisco Ñáñez, con fecha 2026-10-06.

El reporte quedó en `estado-finanzas/900123456-banco-andino/cierre/2026-09/reporte-acquirer-check.md`. Esto es lo que dice, sin cifras porque no hay datos:

- **Lo que hay que atender:** nada abierto en lo que procesa este comando.
- **El resultado:** no hay adquirentes en `70-operaciones/adquirentes/`.
- **Lo que no se pudo procesar:** todo lo que llegó se procesó.
- **Fuentes:** sin documentos citados.

Lo mostrado quedó guardado en `estado-finanzas/900123456-banco-andino/corridas/salida-acquirer-check.md`. La corrida quedó registrada con el id `2026-10-06-acquirer-check-1`; el motor la contó con 11 hallazgos, aunque el reporte no lista ninguno.

Pasé `--today 2026-10-06` en todas las llamadas del motor. El comando `reporte` tampoco lo rechazó, pero el reporte quedó con procesado 2026-10-06.