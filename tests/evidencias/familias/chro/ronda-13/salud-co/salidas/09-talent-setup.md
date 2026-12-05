# /criterio-talent:talent-setup talento/900888321-clinica-altos-del-valle-sintetica

Cándido quedó instalado sobre la Clínica Altos del Valle Sintética (900888321). La ficha de 2026-11 tiene 11 candidatos y el motor reportó 18 señales.

Como nadie podía contestar, tomé cada respuesta de los documentos:
- **Plazos:** cobertura de 30 días y conservación de datos de 180 días, según la política de selección. El procedimiento pide mínimo 2 canales de publicación.
- **Días de respuesta al candidato:** el procedimiento no los fija, así que no los puse en la configuración.
- **Rostrum:** no se publica.
- **Estándar:** CUOC, con el archivo sintético de `00-referencia/estandar/`.
- **Términos:** versión 1.6, aceptados por José Francisco Ñáñez con fecha 2026-11-16.
- **Reloj:** no creé la tarea programada porque nadie podía confirmar el sí. Se corre a mano con `/criterio-talent:talent-wake`.

**Archivos**
- **Configuración:** `.criterio/seleccion/900888321/config.json`.
- **Comprobante de aceptación:** `.criterio/terminos/aceptacion-criterio-talent-1.8.0-2026-11-16.md` y `.pdf`.
- **Marca de la carpeta:** `_CRITERIO_TALENTO.txt`. Ya existía y la actualicé, porque el comando de dejar listo la reemplaza.

**Documentos**
- **Hojas de vida y soportes:** procesé 37 de 39 documentos de `30-candidatos/`.
- **Fotos:** las dos `foto.jpg` (CAN-902 y CAN-906) no se abren. La ficha las registra como dato protegido, sin copiar su contenido.
- **Datos protegidos:** CAN-906 además trae fecha de nacimiento, que quedó registrada solo por su tipo y su lugar en la hoja de vida.

**Señales del motor (18):** todas son del periodo 2026-11, con la fecha de corte 2026-11-16.

| Señal | Cantidad |
|---|---|
| Requisitos sin evidencia | 3 |
| Datos protegidos recibidos | 3 |
| Autorización de tratamiento de datos faltante | 2 |
| Vacantes pasadas del plazo | 2 |
| Afirmaciones sin soporte | 2 |
| Conservación de datos excedida | 1 |
| Certificación vencida | 1 |
| Fechas de empleo que no coinciden | 1 |
| Título sin verificar | 1 |
| Referencia que contradice la hoja de vida | 1 |
| Oferta sin banda | 1 |

**Vacantes pasadas del plazo (reporte `vacancy-status`):**
- **VAC-91:** abierta desde el 2026-08-01; la política da 30 días y el plazo venció el 2026-08-31.
- **VAC-94:** abierta desde el 2026-07-01; el registro de vacantes fija 90 días y el plazo venció el 2026-09-29.

La corrida quedó registrada con 0 preguntas y la fecha 2026-12-05, no 2026-11-16, porque el comando de registro no admite `--today`. El reporte quedó en `estado-talento/900888321-clinica-altos-del-valle-sintetica/seleccion/2026-11/reporte-vacancy-status.md`, y la salida completa en `estado-talento/900888321-clinica-altos-del-valle-sintetica/corridas/salida-talent-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.