# /criterio-assistant:expense-check 

Hay dos gastos de viaje por atender: uno pasa el tope de la política y otro no tiene soporte. No aprobé ni rechacé ninguno; aquí está la diferencia con la política.

Los términos ya estaban vigentes (versión 1.6, aceptada con la 1.7.0), así que no hubo que registrar ninguna aceptación. Usé `--today 2026-10-26` en cada llamada que lo acepta.

| Gasto | Concepto | Valor | Tope | Diferencia | Cita |
|---|---|---|---|---|---|
| G-04 | Alojamiento (2026-10-13) | 265,00 | 200,00 | 65,00 sobre el tope | `30-viajes/gastos.csv` fila 5 |
| G-05 | Alimentación (2026-10-14) | 52,00 | 60,00 | Dentro del tope, pero sin soporte | `30-viajes/gastos.csv` fila 6 |

Los otros tres gastos (G-01, G-02 y G-03) están dentro de los topes y tienen soporte.

El reporte también lista 13 documentos sin procesar: cuatro sesiones de órganos y ocho correos sin ficha, más un archivo en `90-borradores/` sin «BORRADOR» en el nombre. Las fichas faltantes se resuelven con `/criterio-assistant:ea-scan`; eso no afecta este resultado.

La salida completa quedó en `estado-direccion/presidencia/corridas/salida-expense-check.md`. La corrida está registrada como `2026-10-26-expense-check-1`.