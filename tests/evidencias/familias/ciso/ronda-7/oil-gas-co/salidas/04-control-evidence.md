# /criterio-security:control-evidence 

Los términos 1.6 estaban vigentes y quedaron a nombre de José Francisco Ñáñez, 2026-10-15. Dos controles necesitan atención este periodo (2026-10, corte 2026-10-15). El reporte lo escribió el motor y está completo en `estado-seguridad/900555812-operadora-de-campos-del-llano-sintetica/seguridad/2026-10/reporte-control-evidence.md`.

**Lo que hay que atender**
1. **A.8.15 · Registro de eventos** figura «Implementado» y no tiene ninguna evidencia de que operó (`00-referencia/declaracion-aplicabilidad.xlsx`, fila 12). El responsable es el Oficial de cumplimiento.
2. **A.5.18 · Derechos de acceso** tiene la evidencia más reciente del 2026-06-30, y su periodicidad es de 92 días. Venció el 2026-09-30, hace 15 días. El responsable es el Jefe de infraestructura (`10-controles/A.5.18_derechos-de-acceso_2026-06.pdf, p. 1`).

**El resultado**
- Los otros controles aplicables tienen evidencia dentro de su periodicidad.
- A.8.28 está «En implementación» y sin evidencia, así que no se marca.
- Tres archivos se excluyeron sin abrirlos, porque por su nombre o extensión son credenciales, llaves o respaldos:
  - `00-referencia/credenciales-vpn.txt`
  - `10-controles/A.8.24_certificados/servidor-web.pem`
  - `90-continuidad/respaldo-correo-2026-06-20.zip`

Ningún control se declara cumplido aquí. En esta sesión sin interfaz tomé las respuestas sugeridas, y el reporte las lista. No programé la revisión diaria porque nadie la pidió de forma explícita.

La salida quedó en `corridas/salida-control-evidence.md` y la corrida se registró como `2026-10-15-control-evidence-1`.