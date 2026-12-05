# /criterio-audit-work:work-setup auditoria/155687654-2-2015-banco-interoceanico-sintetico

Justo quedó instalado sobre Banco Interoceánico Sintético (155687654-2-2015, PA, USD), periodo 2026-11. La primera ficha encontró 10 señales: dos son de `finding-check` (hallazgo H-01 de TR-01) y las otras ocho vienen de revisar los papeles y el programa de los dos trabajos.

**Lo que dejé hecho**
- **Configuración:** quedó en `.criterio/trabajos/155687654-2-2015/config.json`.
- **Valores de la metodología:**
  - Prioridad: alta desde 15, media desde 8, baja desde 1.
  - Muestra mínima: 25 elementos.
  - Reprogramaciones: hasta 2.
  - Aprueba el plan: el comité de auditoría.
  - Publicación en Rostrum: no.
- **Términos 1.6:** José Francisco Ñáñez los aceptó el 2026-11-24. El comprobante está en `.criterio/terminos/aceptacion-criterio-audit-work-1.6.0-2026-11-24.md` y `.pdf`.
- **Ficha:** `estado-auditoria/155687654-2-2015-banco-interoceanico-sintetico/trabajos/2026-11/ficha.json`, con los trabajos TR-01 y TR-02 y sus tres hallazgos, H-01, H-02 y H-03. Procesé los 17 documentos de `20-trabajos/` sin ninguno ilegible.
- **Reporte:** `trabajos/2026-11/reporte-finding-check.md`.

**Las señales de `finding-check` (ambas sobre TR-01 · H-01)**
- **Causa:** el papel PT-03 no trae la causa ni la razón por la que no se identificó (normas 14.2 y 14.3). La dejé vacía en la ficha.
- **Prioridad:** el auditor puso «Media», pero con impacto 4 y probabilidad 4 la metodología da «alta».

**Las otras ocho señales** salen de la comparación de papeles, programa, muestras y asignaciones, y el motor no las detalla en el reporte de `finding-check`. Por el tipo de señal que dio el motor, son:
- el informe no coincide con los papeles (H-02: el papel dice $450.000.000 y el informe $540.000.000);
- un auditor revisa su propio trabajo;
- un hallazgo cita un papel que no existe (H-02 cita PT-09);
- una muestra está por debajo del mínimo y otra no se puede reproducir;
- un programa figura sin aprobar;
- un paso del programa no se ejecutó (el P4 de TR-01);
- un papel no tiene revisión (el PT-03 de TR-01).

La decisión sobre todas es del auditor.

**Preguntas:** hice cero. Tomé la única carpeta candidata como respuesta sugerida, y en la sesión sin interfaz no hubo respuesta sobre la marca `_CRITERIO_AUDITORIA.txt` ni sobre el reloj. No dejé ninguna de las dos.

**Cuándo vuelvo:** sin reloj. A mano se corre con `/criterio-audit-work:work-wake`.

La corrida quedó registrada como `2026-11-24-work-setup-1`, y lo que te mostré está en `corridas/salida-work-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.