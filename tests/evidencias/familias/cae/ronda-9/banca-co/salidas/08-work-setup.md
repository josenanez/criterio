# /criterio-audit-work:work-setup auditoria/901777321-banco-andino-sintetico

Justo quedó instalado sobre Banco Andino Sintético (901777321) y la primera ficha del periodo 2026-11 ya está calculada. El motor levantó 10 señales en total, de las que el reporte de hallazgos muestra 2.

**Instalación**
- Tomé la única carpeta candidata, `auditoria/901777321-banco-andino-sintetico`, y no la marqué con `_CRITERIO_AUDITORIA.txt`, porque nadie podía autorizarlo.
- La metodología salió de `00-referencia/metodologia-de-auditoria.pdf`:
  - Escala de prioridad: alta desde 15, media desde 8, baja desde 1.
  - Aprueba el Comité de auditoría y no se publica en Rostrum.
  - Evaluación de riesgos del 2025-09-15; evaluación externa de calidad terminada el 2021-03-31.
- Los términos 1.6 quedaron aceptados a nombre de José Francisco Ñáñez, con fecha 2026-11-24. El comprobante está en `.criterio/terminos/aceptacion-criterio-audit-work-1.6.0-2026-11-24.md` y `.pdf`.
- No hice ninguna pregunta; tomé las respuestas sugeridas.
- No creé la tarea diaria de Justo porque nadie respondió. Se corre a mano con `/criterio-audit-work:work-wake`; queda «sin reloj».

**Primera ficha**

Procesé 17 documentos de `20-trabajos/`, sin ilegibles. Hay 3 hallazgos en 2 trabajos. El reporte los muestra así:

| Trabajo | Hallazgo | Prioridad del auditor | Prioridad según la metodología | Observación |
|---|---|---|---|---|
| TR-01 | H-01 | Media | Alta (impacto 4 × probabilidad 4) | Le falta la causa y la razón por la que no se identificó (normas 14.2 y 14.3) |
| TR-01 | H-02 | Media | Media | Cita el papel PT-09 |
| TR-02 | H-03 | Media | Media | Sin observaciones |

Las otras 8 señales no salen en el reporte de hallazgos. Alcanzo a ver cuáles son, pero el motor no dice a qué trabajo corresponde cada una. Son estas: informe distinto de los papeles, auditor que revisa su propio trabajo, hallazgo sin papel, muestra no reproducible, programa sin aprobar, paso sin ejecutar, muestra sin semilla y papel sin revisar. Las veo con los otros comandos de Justo.

Dejé registradas estas anotaciones de la ficha, que el auditor puede revisar:
- **H-01:** la causa va vacía, porque el papel PT-03 no la trae.
- **H-02:** el papel PT-02 cita PT-09, que no está en la carpeta. El monto del papel es $450.000.000 y el del informe es $540.000.000.

La corrida quedó registrada en `estado-auditoria/901777321-banco-andino-sintetico/corridas/salida-work-setup.md`. El reporte completo está en `estado-auditoria/901777321-banco-andino-sintetico/trabajos/2026-11/reporte-finding-check.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.