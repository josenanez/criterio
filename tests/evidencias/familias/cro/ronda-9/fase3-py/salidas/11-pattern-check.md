# /criterio-risk-events:pattern-check 

Los términos (v1.6) ya estaban vigentes y aceptados, así que no registré ninguna aceptación nueva. El reporte salió sin preguntas y todo lo que llegó se procesó.

**Lo que se repite, periodo 2026-10, Banco de Paraguay (sintetizado):**

- **Señal:** «Fraude externo» en Canales digitales, por la misma causa (phishing dirigido a banca móvil). Hay 2 eventos a 30 días o menos uno del otro: EVT-402 y EVT-403, del 2026-07-18 al 2026-08-10.
- **Monto:** 1.036.000.000,00.
- **Fuente:** `30-eventos/eventos_2026-09-30.xlsx`, filas 3 y 4.
- **Eventos fuera de la matriz:** el reporte no lista ninguno.

Si estos eventos cambian la calificación del riesgo, lo decide el área de riesgos.

El motor escribió el reporte completo en `<estado>/eventos/2026-10/reporte-pattern-check.md`. Copié lo que muestro aquí en `estado-riesgos/9400000004-banco-de-paraguay-sintetizado/corridas/salida-pattern-check.md`. La corrida quedó registrada con el id `2026-10-15-pattern-check-1`, y el motor reportó 3 hallazgos en el registro. El reporte solo muestra la señal de arriba, así que no sé a qué corresponden los otros dos.