# /criterio-finance:acquirer-check 

**Resultado de acquirer-check (2026-09, Banco Ribera):** no hay nada que revisar, porque `70-operaciones/adquirentes/` no tiene ningún adquirente ni pasarela. El reporte no compara ventas contra liquidaciones, netos ni comisiones. Tampoco muestra cifras ni documentos citados. Dice «Nada abierto» y «Todo lo que llegó se procesó».

- **Términos:** ya estaban vigentes, versión 1.6, aceptados con el plugin 1.9.0. No hizo falta registrar de nuevo la aceptación de José Francisco Ñáñez; ya constaba un comprobante del 2026-10-06.
- **Periodo:** el argumento no lo traía. Tomé 2026-09 por la fecha de prueba (2026-10-06).
- **Reporte:** el motor lo escribió en `<estado>/cierre/2026-09/reporte-acquirer-check.md`. Lo mostré tal cual, con la línea inicial que añadí al guardar la salida. No lo abrí en disco.
- **Salida guardada:** `corridas/salida-acquirer-check.md`, dentro de `estado-finanzas/20710000019-banco-ribera`.
- **Corrida registrada:** `2026-10-06-acquirer-check-1`, con 7 hallazgos según el motor. No los desglosé; son la cuenta que dio el registro.

Para revisar adquirentes hay que cargar sus carpetas en `70-operaciones/adquirentes/` y la tarifa de cada uno en `00-referencia/tarifas-adquirentes`. Si falta una tarifa, hay que pedir el contrato; no la supuse.

Las preguntas que el reporte lista siguen sin confirmar, entre ellas el marco contable (SBS) y la identidad de la entidad.