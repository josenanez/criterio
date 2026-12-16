# /criterio-payroll:payroll-setup talento/900777888-cooperativa-control-sintetica

Mercedes quedó lista sobre la Cooperativa Control Sintética (900777888, CO), periodo 2026-06. Las preguntas las respondí con lo que sugerían los documentos, porque la sesión no tiene interfaz.

- **Configuración:** está en `.criterio/nomina/900777888/config.json`. Reconocí las cinco tablas de nómina y aportes con sus columnas estándar.
- **Conceptos:** confirmé 11 con la equivalencia que propuso el motor.
- **Bonificación por desempeño:** tiene 1 fila, el motor no la reconoce y los documentos no dicen si es salarial. Quedó sin clasificar, y por eso no se comparan los aportes ni la base de cotización de E05.
- **Exoneración:** quedó vacía porque los documentos no dicen si la entidad está exonerada (E.T. art. 114-1). Mientras tanto no se comparan los aportes a salud, SENA e ICBF.
- **Otras respuestas:**
  - Topes de horas extra: los de la ley, porque la política de compensación no trae topes.
  - Rostrum: no.
  - Marca `_CRITERIO_TALENTO.txt`: no.
  - Reloj: no. Se corre a mano con `/criterio-payroll:payroll-wake`.
- **Términos 1.6:** los registré a nombre de José Francisco Ñáñez, con fecha 2026-11-16. El comprobante está en `.criterio/terminos/aceptacion-criterio-payroll-2.0.2-2026-11-16.md` y `.pdf`.
- **Primer resultado:** no hay señales abiertas. Quedaron seis ítems sin procesar: los dos de la bonificación, la exoneración, y cesantías, intereses de cesantías y vacaciones, cuyas reglas están por verificar en su fuente oficial.
- **Registro:** el reporte quedó en `estado-talento/900777888-cooperativa-control-sintetica/nomina/2026-06/reporte-payroll-scan.md`. La salida de este setup está en `estado-talento/900777888-cooperativa-control-sintetica/corridas/salida-payroll-setup.md`, y la corrida quedó registrada como `2026-11-16-payroll-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.