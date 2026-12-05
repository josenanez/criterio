## Listo: Área de Tecnología

**Miré:** 11 documentos en 2 proyectos (10 .md y 1 .csv). El más reciente es del 2026-09-25.

**Configuración:** tomé las respuestas sugeridas desde los documentos, porque nadie contestó.
- **Rol:** PMO.
- **Aviso:** cada dos semanas, con el informe dos días antes del comité. El acta no trae la fecha del próximo comité.
- **Formato:** presentación en página HTML.
- **Marca de carpeta:** dejé `_CRITERIO_PORTAFOLIO.txt` en `proyectos`.
- **Reloj:** no programé la tarea diaria. Se corre a mano con `/criterio-portfolio:portfolio-wake`.

**Términos:** José Francisco Ñáñez los aceptó para la versión 1.4.2 (términos 1.6). El comprobante está en `.criterio/terminos/aceptacion-criterio-portfolio-1.4.2-2026-09-30.md` y `.pdf`. La huella SHA-256 empieza con `147b19eba64058c3`.

Solo hay 2 proyectos, así que procesé los dos. El portafolio completo ya quedó hecho.

**Hallazgos del cálculo (11 señales):**

| Proyecto | Señales |
|---|---|
| PRY-002 Modernización del core de depósitos | Dos hitos se dan por cumplidos sin acta. Las actas que cita el cronograma no están en la carpeta. Luisa Cárdenas quedó encargada de coordinar con originación digital el 2026-09-18, sin fecha. |
| PRY-003 Migración de cargas a nube | Nubetec facturó 620 M y lo aceptado suma 580 M, una diferencia de 40 M. Dos entregables se dan por entregados sin acta de recibo: las primeras diez cargas y el tablero de costos. La migración de las veinte cargas siguientes lleva 15 días de atraso. El cronograma que Nubetec prometió para el 2026-09-12 no está. Nubetec ofreció revisar con facturación la factura de esas veinte cargas, sin fecha. El ahorro mensual medido es 22 M contra una meta de 40 M (55 %). Las cargas migradas no tienen medición y su meta venció el 2026-09-15. |

**Lo que le falta a la carpeta:**
- PRY-003 no tiene cronograma, así que no hay hitos que contrastar.
- La solicitud de cambio de PRY-002 se dice «en trámite» y no hay documento.
- Ningún documento declara la moneda.
- Es una observación mía y el cálculo no la levantó: PRY-003 habla de cuarenta cargas en el acta de constitución, veinte en el caso de negocio y treinta en la orden de compra. Conviene aclarar cuál es la meta vigente.

**Para esta prueba:**
- **Preguntas y tiempo:** hice 0 preguntas a la persona. El motor midió 69 segundos de procesamiento.
- **Corrida y evidencia:** quedó registrada como `2026-09-30-portfolio-setup-1`. Lo que mostré está en `estado/corridas/salida-portfolio-setup.md`.
- **Error de ruta:** al principio la sesión quedó parada en `proyectos` por un `cd` mío y `dejar-listo` falló por rutas relativas. Volví a la carpeta de la sesión y funcionó.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.