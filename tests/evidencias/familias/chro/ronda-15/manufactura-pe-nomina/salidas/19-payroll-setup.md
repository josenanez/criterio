# /criterio-payroll:payroll-setup talento/20608765432-ensambladora-del-callao-sintetica

Mercedes quedó lista sobre Ensambladora del Callao (sintética) y la corrida ya está registrada. El primer resultado del periodo 2026-11 trae 5 señales.

Como la sesión no tenía interfaz, tomé las respuestas sugeridas por los documentos:

- **Carpeta:** había una sola candidata (`talento/20608765432-ensambladora-del-callao-sintetica`) y esa usé. No dejé la marca `_CRITERIO_TALENTO.txt`, porque nadie dio un sí.
- **Entidad:** 20608765432, Perú, PEN.
- **Términos:** la versión 1.6 quedó aceptada a nombre de José Francisco Ñáñez, con fecha 2026-11-16. Los comprobantes están en `.criterio/terminos/`, en Markdown y en PDF.
- **Conceptos:** confirmé 7 con la propuesta del motor. «Bono de producción» quedó sin equivalencia, porque ni la política ni la nómina dicen si es salarial. No entra al cálculo y P06 queda sin comparar sus aportes ni su base.
- **Topes de horas extra:** la política no los fija, así que quedan los de la ley.
- **Reloj:** quedó sin reloj, porque nadie lo pidió. Se corre a mano con `/criterio-payroll:payroll-wake`.

Las 5 señales del periodo:

| # | Señal | Detalle | Monto |
|---|---|---|---|
| 1 | Prestación subprovisionada | P05, gratificación: provisionado 1,000.00 contra causado 1,500.00 | 500.00 |
| 2 | Pago duplicado | P06, Bono de producción: 150.00 aparece dos veces | 150.00 |
| 3 | Aporte mal calculado | P03, EsSalud: liquidado 200.00; el 9 % sobre 2,500.00 es 225.00 | 25.00 |
| 4 | Hora extra bajo su recargo | P04: 10 horas pagadas a 11.00; con el 25 % son 12.50 | 15.00 |
| 5 | Planilla con días distintos | P07: la planilla reporta 20 días; nómina y maestro dan 30 | — |

Mercedes calcula hoy EsSalud, la gratificación, las horas extra, los duplicados y los días de la planilla. La CTS (DS 001-97-TR) y las vacaciones (DL 713) siguen por verificar en su fuente oficial, así que no se calculan.

Los archivos están en `estado-talento/20608765432-ensambladora-del-callao-sintetica/`:
- `nomina/2026-11/reporte-payroll-scan.md`
- `corridas/salida-payroll-setup.md`

La configuración está en `.criterio/nomina/20608765432/config.json`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.