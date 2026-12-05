# /criterio-audit-work:work-setup auditoria/155687654-2-2015-banco-interoceanico-sintetico

Justo quedó instalado sobre Banco Interoceánico Sintético (155687654-2-2015) y corrió la primera ficha del periodo 2026-11. El reporte `finding-check` trae 2 señales abiertas, las dos sobre H-01 de TR-01.

**Respuestas que tomé de los documentos** (nadie contestó, así que no hubo preguntas):
- **Carpeta:** la única candidata, con 29 documentos.
- **Entidad:** país PA y moneda USD. Los puse yo, a partir del nombre de la carpeta del caso; los documentos no los traen.
- **Metodología:** escala alta desde 15, media desde 8, baja desde 1. Aprueba el comité de auditoría. No se publica en Rostrum.
- **Marca:** no dejé `_CRITERIO_AUDITORIA.txt`, porque nadie la autorizó.

**Términos:** la versión 1.6 quedó aceptada a nombre de José Francisco Ñáñez (2026-11-24). El comprobante está en `.criterio/terminos/aceptacion-criterio-audit-work-1.6.0-2026-11-24.md` y `.pdf`.

**Lo que hay que atender** (ambas señales en `20-trabajos/TR-01_credito-comercial/PT-03.pdf`):
1. **Causa:** TR-01 · H-01 no trae la causa ni la razón por la que no se identificó (normas 14.2 y 14.3).
2. **Prioridad:** el auditor puso «Media», pero con impacto 4 y probabilidad 4 la metodología da «alta» (norma 14.3).

**Otras señales:** la ficha suma 9 señales en total. Las otras 7 quedaron en `resultados.json`; no las revisé una por una. Tres de ellas son:
- el informe de TR-01 no coincide con los papeles: H-02 dice $540.000.000 y el papel dice $450.000.000;
- H-02 cita el papel PT-09, que no existe en el índice;
- un auditor revisa su propio trabajo.

**Reloj:** no lo ofrecí, porque la sesión no tenía interfaz. Se corre a mano con `/criterio-audit-work:work-wake`.

La corrida quedó registrada como `2026-11-24-work-setup-1`. El reporte está en `estado-auditoria/155687654-2-2015-banco-interoceanico-sintetico/trabajos/2026-11/reporte-finding-check.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.