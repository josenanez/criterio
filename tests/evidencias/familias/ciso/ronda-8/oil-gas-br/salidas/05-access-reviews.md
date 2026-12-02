# /criterio-security:access-reviews 

Dos de los cuatro sistemas tienen la revisión de accesos vencida o sin hacer. Los términos 1.6 ya estaban vigentes, así que no hizo falta registrar la aceptación.

## Revisiones de acceso · Petroleira da Bacia de Santos (sintética) · 2026-10

**Qué hay que atender:**
1. **Directorio activo:** se revisa cada 90 días. La última revisión es del 2026-06-30 y tocaba el 2026-09-28, así que lleva 17 días vencida.
2. **Portal de clientes:** no tiene ninguna revisión registrada, y la tabla pide una cada 180 días.

El responsable de ambos es el Jefe de seguridad de la información.

**Al día:**
- **SCADA das plataformas:** última revisión el 2026-08-10, toca el 2026-11-08.
- **Correo corporativo:** última revisión el 2026-05-02, toca el 2026-10-29.

**Sin procesar:** el motor excluyó tres archivos porque son credenciales, llaves o respaldos, y no se abrieron: `credenciales-vpn.txt`, `servidor-web.pem` y `respaldo-correo-2026-06-20.zip`.

El reporte completo está en `estado-seguridad/45678912000155-petroleira-da-bacia-de-santos-sintetica/seguridad/2026-10/reporte-access-reviews.md`. La corrida quedó registrada como `2026-10-15-access-reviews-1`, con 8 hallazgos.