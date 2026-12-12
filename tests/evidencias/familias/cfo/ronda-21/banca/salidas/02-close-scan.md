# /criterio-finance:close-scan 

Corrí el barrido del cierre de 2026-09 de Banco Andino con fecha 2026-10-06 y quedó registrado como `2026-10-06-close-scan-1`, con 11 señales.

El inventario trajo 76 archivos nuevos y ninguno cambiado, borrado ni fuera de lugar. No había una corrida previa, así que las 11 señales cuentan como nuevas. El correo del 2026-10-05 de Sofía León declara el cierre "en curso", y los tres Word de auditoría (R-01 a R-03) solo dicen "Entregado el 2026-10-03".

Los términos ya estaban vigentes (aceptados en la versión 2.2.0), así que no hizo falta registrar de nuevo la aceptación de José Francisco Ñáñez. Su nombre ya aparece en las respuestas de la ficha. Tampoco hizo falta reconvertir nada: el correo ya estaba en la ficha del cierre.

Las señales, con las cifras tal como las calculó el motor:
- **Interfaz ACH:** el lote ACH-0928 está contabilizado dos veces por 1.890.000,00, y el lote ACH-0925 (1.630.000,00) no está contabilizado.
- **Cuadre contable:** el balance de comprobación tiene una diferencia de 5.000,00, y viene de la cuenta 5305 (3 señales).
- **Checklist:** la tarea C-02 (conciliar cada cuenta bancaria) figura cumplida, pero no hay soporte en `40-soportes`.
- **Banco andino-1101:** hay un cheque pendiente CH-0450 por -3.000.000,00 con 72 días, y una nota débito sin registrar por -400.000,00 (3 señales).
- **Cuenta 2905:** una consignación sin identificar por 330.000,00 lleva 78 días; el responsable es Marta Ríos.
- **Factura SETP99000104:** el IVA del XML es 1.662.500,00 y en libros 1.663.500,00.

El reporte completo está en `estado-finanzas/900123456-banco-andino/cierre/2026-09/reporte-close-scan.md`. Lo que le mostré está en `estado-finanzas/900123456-banco-andino/corridas/salida-close-scan.md`.