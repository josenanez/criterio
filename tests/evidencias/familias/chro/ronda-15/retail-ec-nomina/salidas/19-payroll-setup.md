# /criterio-payroll:payroll-setup talento/1792345678001-almacenes-del-pacifico-sinteticos

Mercedes quedó lista para Almacenes del Pacífico (1792345678001, Ecuador, USD, periodo 2026-11). El primer resultado trae 5 señales para atender.

**Lo que dejé configurado**
- **Configuración:** `.criterio/nomina/1792345678001/config.json`.
- **Estado:** `estado-talento/1792345678001-almacenes-del-pacifico-sinteticos`.
- **Tablas:** el motor reconoció las cuatro (maestro, nómina, novedades de tiempo y planilla IESS), con sus columnas tal cual.
- **Conceptos:** como nadie podía responder, tomé las propuestas del motor como confirmadas. Sueldo es `basico`, el aporte personal IESS es `iess_personal`, el aporte patronal IESS es `iess_patronal` y Horas suplementarias es `suplementaria`.
- **Otras respuestas:** la exoneración no aplica (solo Colombia), los topes de horas extra son los de la ley y no se publica en Rostrum.
- **Términos:** la versión 1.6 quedó aceptada por José Francisco Ñáñez el 2026-11-16. El comprobante está en `.criterio/terminos/aceptacion-criterio-payroll-2.0.2-2026-11-16.md` y en el `.pdf` del mismo nombre.
- **Marca y reloj:** no dejé la marca `_CRITERIO_TALENTO.txt` ni creé una tarea programada, porque ninguna de las dos tenía un sí. Se corre a mano con `/criterio-payroll:payroll-wake`.

**Las 5 señales del periodo 2026-11**
1. X06 está activo y con pagos por 700.00, pero no aparece en la planilla IESS.
2. X02 tiene un salario de 450 para 40 horas semanales, y el mínimo proporcional es 482.
3. X03 tiene el aporte patronal liquidado en 91.35, y con la tasa del 11.15 % sobre 900.00 son 100.35.
4. X04 tiene 10 horas suplementarias pagadas a 4.17, y con el recargo del 50 % cada una debía ser 5.00.
5. X05 tiene en la semana 2026-45 un día de 5 horas extra, con un tope de 4.

**Lo que Mercedes no calcula todavía:** décimo tercero, décimo cuarto y fondos de reserva, porque esas reglas están por verificar en su fuente oficial.

El reporte quedó en `estado-talento/1792345678001-almacenes-del-pacifico-sinteticos/nomina/2026-11/reporte-payroll-scan.md`. La salida de esta sesión está en `estado-talento/1792345678001-almacenes-del-pacifico-sinteticos/corridas/salida-payroll-setup.md`, y la corrida se registró como `2026-11-16-payroll-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.