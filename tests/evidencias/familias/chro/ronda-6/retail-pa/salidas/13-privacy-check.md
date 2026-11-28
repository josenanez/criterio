# /criterio-talent:privacy-check 

Revisión de autorizaciones y conservación del periodo 2026-11: hay un candidato con datos pasados de conservación, dos sin autorización válida y dos con datos que no se deben tratar.

El reporte completo está en `estado-talento/15565432122012-almacenes-del-istmo-sinteticos/seleccion/2026-11/reporte-privacy-check.md`. Lo que sigue es lo que muestra, sin cambios.

**Lo que hay que atender**
1. **CAN-709, conservación vencida (`retention_exceeded`).** Su proceso terminó el 2026-06-09. La política conserva los datos 120 días, hasta el 2026-10-07, y siguen en la carpeta, 40 días después. Fuentes: `50-ats/exportacion-ats.csv` fila 10 y `30-candidatos/VAC-73/CAN-709/hoja-de-vida.pdf`.
2. **CAN-704, sin autorización (`consent_missing`).** No está en el registro de autorizaciones. Fuente: `30-candidatos/VAC-71/CAN-704/hoja-de-vida.pdf`.
3. **CAN-707, autorización tardía (`consent_missing`).** La autorización es del 2026-09-17 y sus datos llegaron el 2026-09-05. Fuentes: `40-autorizaciones/registro-autorizaciones.csv` fila 7 y `30-candidatos/VAC-72/CAN-707/hoja-de-vida.pdf`.
4. **CAN-702, dato protegido (`protected_data_received`).** Llegó una fotografía. Se excluye del análisis y no se usa. Fuentes: `30-candidatos/VAC-71/CAN-702/foto.jpg` y su hoja de vida.
5. **CAN-706, dato protegido (`protected_data_received`).** Llegó la fecha de nacimiento. Se excluye. Fuente: `30-candidatos/VAC-71/CAN-706/hoja-de-vida.pdf`.
6. **CAN-706, dato protegido (`protected_data_received`).** Llegó una fotografía. Se excluye. Fuentes: `30-candidatos/VAC-71/CAN-706/foto.jpg` y su hoja de vida.

**El resultado.** La conservación de la política es de 120 días. Los 10 candidatos (CAN-701 a CAN-710) recibieron sus datos el 2026-09-05, salvo CAN-709, que los recibió el 2026-03-01. Ocho de ellos están en "Entrevista" y CAN-709 está en "No seleccionado".

**Lo que no se pudo procesar.** Nada: todo lo que llegó se procesó.

**Las preguntas que hizo.** Ninguna.

No borré ni moví datos. La supresión de lo de CAN-709 la tiene que hacer una persona.

La salida quedó en `estado-talento/15565432122012-almacenes-del-istmo-sinteticos/corridas/salida-privacy-check.md`. La corrida quedó registrada como `2026-11-16-privacy-check-1`, con 13 hallazgos.