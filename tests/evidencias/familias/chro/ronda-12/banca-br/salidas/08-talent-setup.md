# /criterio-talent:talent-setup talento/23456789000155-banco-bandeirante-sintetico

Cándido quedó instalado para Banco Bandeirante Sintético (23456789000155), pero la ficha de candidatos está sin llenar. Las 37 hojas de vida y soportes se convirtieron a texto, pero ninguno está aún en la ficha del periodo. No la llené a mano en esta prueba; hay que correr `/criterio-talent:talent-scan`.

**Respuestas tomadas de los documentos**
- **Entidad:** Banco Bandeirante Sintético, país BR, moneda BRL, periodo 2026-11.
- **Plazos de la política** (`politica-de-selecao.pdf`): cobertura de una vacante 45 días, conservación de datos 180 días, 2 aprobaciones con APV-TA-01 obligatoria.
- **Canales mínimos:** 2, según `procedimento-de-selecao.pdf`.
- **Días para responder a un candidato:** el procedimiento no los dice, así que no los puse. Sin ellos no se compara.
- **Estándar de ocupaciones:** CBO, con el archivo de `00-referencia/cbo/`.
- **Publicar en Rostrum:** no.
- **Marca `_CRITERIO_TALENTO.txt`:** no la dejé, porque no hubo un sí.
- **Términos 1.6:** registrados a nombre de José Francisco Ñáñez con fecha 2026-11-16. Los comprobantes quedaron en `.criterio/terminos/aceptacion-criterio-talent-1.7.0-2026-11-16.md` y `.pdf`.
- **Configuración:** `.criterio/seleccion/23456789000155/config.json`. El campo `columns` quedó vacío porque no inventé equivalencias de columnas.

**Resultado del primer cálculo** (corte 2026-11-16)

El motor dio 6 señales: 2 vacantes pasadas del plazo, 1 prueba inconsistente, 1 decisión sin acta, 1 vacante sin aprobación y 1 cubierta tarde. El reporte de vacantes muestra 4 de ellas:
- **VAC-01:** abierta desde el 2026-08-01; el plazo de 45 días venció el 2026-09-15.
- **VAC-04:** abierta desde el 2026-07-01; el plazo de 90 días venció el 2026-09-29.
- **VAC-02:** registra 1 aprobación y la política pide 2; falta la de APV-TA-01.
- **VAC-05:** cubierta a los 58 días; la política da 45.

La prueba inconsistente y la decisión sin acta salen del cálculo, pero ese reporte no las muestra.

**Sin procesar**
- **Fotos:** `CAN-C02/foto.jpg` y `CAN-C06/foto.jpg` no se procesan, y la política dice que no se usa la fotografía.
- **Registro de vacantes:** `registro-vagas.xlsx` lo leyó el motor; mi lector de Excel falló con ese archivo.

**Reloj y cierre**
- Sin reloj programado. A mano: `/criterio-talent:talent-wake`.
- La salida quedó en `estado-talento/23456789000155-banco-bandeirante-sintetico/corridas/salida-talent-setup.md`, y la corrida se registró como `2026-11-16-talent-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.