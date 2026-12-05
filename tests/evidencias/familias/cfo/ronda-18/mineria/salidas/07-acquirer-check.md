# /criterio-finance:acquirer-check 

Corrí `acquirer-check` para Minera Cóndor, periodo 2026-09, y no había nada que revisar. La carpeta `70-operaciones/adquirentes/` no existe, así que no hay ventas ni liquidaciones que cruzar. Tampoco hay tarifas de adquirentes que verificar.

- **Términos:** estaban vigentes (versión 1.6, aceptados por José Francisco Ñáñez el 2026-10-06). No hizo falta registrarlos de nuevo.
- **Periodo:** 2026-09, tomado de la configuración, porque nadie podía responder esa pregunta.
- **Reporte:** el motor lo escribió en `estado-finanzas/0990054321001-minera-condor/cierre/2026-09/reporte-acquirer-check.md`. Dice "Nada abierto en lo que procesa este comando" y "No hay adquirentes".
- **Corrida:** guardé lo que te mostré en `corridas/salida-acquirer-check.md` y la registré con el id `2026-10-06-acquirer-check-1`. El motor reportó 9 hallazgos en ese registro, pero el reporte de adquirentes no muestra ninguno.

Para tener un resultado real hay que cargar los adquirentes y pasarelas en `70-operaciones/adquirentes/`, con la tarifa pactada en `00-referencia/tarifas-adquirentes`, y volver a correr el comando.