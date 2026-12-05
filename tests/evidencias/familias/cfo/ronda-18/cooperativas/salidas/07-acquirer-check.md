# /criterio-finance:acquirer-check 

Términos vigentes (versión 1.6, ya aceptados). Revisé el periodo 2026-09, el último con contabilidad. Casi todo quedó sin revisar, porque no existe la carpeta `70-operaciones/adquirentes/`. No tengo ventas con tarjeta ni liquidaciones que cruzar, y tampoco la tarifa pactada. Para revisar esto hace falta cargar los adquirentes y la tarifa en `00-referencia/tarifas-adquirentes`.

**Lo que el reporte sí marca:**
- **Conciliación sin actualizar:** en `pacifico-2302` falta el extracto de 2026-09 (señal `reconciliation_stale`). No tiene monto, responsable ni días calculados.

Aprueba Sofía León. Las preguntas que el reporte hizo ya tienen respuesta, sacada de los documentos.

**Registro:**
- **Reporte:** el motor lo escribió en `cierre/2026-09/reporte-acquirer-check.md`.
- **Salida entera:** la dejé en `estado-finanzas/1790012345001-cooperativa-sierra-alta/corridas/salida-acquirer-check.md`.
- **Corrida:** quedó registrada como `2026-10-06-acquirer-check-1` y el motor la cuenta con 9 hallazgos. Esa cifra no coincide con la única señal del reporte y no sé a qué corresponde.
- **Aceptación de términos:** no la registré, porque el motor ya la tenía vigente (versión 1.9.0). Eso incluye la aceptación a nombre de José Francisco Ñáñez que dejó la primera corrida.