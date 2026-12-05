# /criterio-treasury:treasury-setup finanzas/20710000019-banco-ribera

Áurea quedó instalada para Banco Ribera (RUC 20710000019), y la posición de caja de 2026-09 ya está calculada.

**Qué encontró**
- **Caja consolidada:** 466,959.20.
- **Cuentas contra su mínimo:** andino-7101 tiene 16,959.20 PEN contra un mínimo de 4,479.60. pacifico-7102 tiene 120,000.00 USD contra un mínimo de 56,000.00. Ninguna de las dos se desvía de su proyección.
- **Exposición en USD:** supera el límite de la política. La posición equivale a 450,000.00 PEN y el límite es 225,000.00.
- **Otras señales:** el cálculo detectó cuatro señales en total. Además de la exposición, hay un firmante sin autoridad, un vencimiento cercano y un contacto de cobranza demasiado frecuente. Esas tres no están detalladas en el reporte de caja, así que no tengo sus cifras.

**Términos:** José Francisco Ñáñez los aceptó con fecha 2026-10-06, para la versión 1.9.0 (términos 1.6). El comprobante en Markdown y PDF quedó en `.criterio/terminos/aceptacion-criterio-treasury-1.9.0-2026-10-06.md` y `.pdf`.

**Respuestas que tomé yo, porque nadie podía contestar:**
- Usé la carpeta que viene en el argumento, `finanzas/20710000019-banco-ribera`.
- Tomé de la configuración de Clara la entidad, la moneda funcional (PEN) y el aprobador.
- Marqué pacifico-7102 como USD según la columna de moneda de su extracto.
- Dejé los umbrales por omisión: 10 % de desviación, 30 días y 10 % de margen del covenant.
- Guardé el estado en `estado-finanzas/20710000019-banco-ribera`.
- No marqué la carpeta con `_CRITERIO_FINANZAS.txt` ni programé la tarea diaria del reloj, porque no hubo un sí a ninguna de las dos. La revisión diaria se corre a mano con `/criterio-treasury:treasury-wake`.

Todo lo que llegó se procesó. El reporte lo escribió el motor y la corrida quedó registrada como `2026-10-06-treasury-setup-1`.

Archivos en `<espacio>`:
- `.criterio/tesoreria/20710000019/config.json`
- `estado-finanzas/20710000019-banco-ribera/tesoreria/2026-09/reporte-cash-position.md`
- `estado-finanzas/20710000019-banco-ribera/corridas/salida-treasury-setup.md`

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.