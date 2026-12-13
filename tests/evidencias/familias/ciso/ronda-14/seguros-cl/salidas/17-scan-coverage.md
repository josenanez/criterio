# /criterio-vulnerability:scan-coverage 

Corrí `scan-coverage` para el periodo 2026-10. Los términos (versión 1.6) ya estaban vigentes, así que no hizo falta registrar una aceptación nueva. Dos cierres de vulnerabilidades no tienen un escaneo que los pruebe, y la cobertura de los activos del inventario no se pudo calcular.

**Lo que hay que atender**
- **TK-203 · seg-correo-01 · CVE-2099-12005:** figura cerrada el 2026-09-25, pero el escaneo del 2026-10-10 la sigue encontrando. Lleva 20 días.
- **TK-202 · seg-backup-01 · CVE-2099-12004:** figura cerrada el 2026-10-12 y ningún escaneo posterior incluye el activo. Lleva 3 días.
- **TK-201 · seg-app-01 · CVE-2099-11002:** cerrada el 2026-09-01 y un escaneo del 2026-09-20 ya no la encuentra, así que no es una señal.

**Lo que no se pudo procesar**
- **Cobertura del inventario:** la tabla de activos contra escaneo quedó vacía. Las exportaciones de Microsoft Defender listan vulnerabilidades, no los equipos escaneados, y hace falta otra exportación que diga cuáles se escanearon. Tampoco se pudo revisar si hay activos en la red que no estén en el inventario.
- **Archivos excluidos:** `credenciales-vpn.txt`, `servidor-web.pem` y `respaldo-correo-2026-06-20.zip`. No se abrieron.

El reporte no se publicó en Rostrum.

La corrida quedó registrada con el id `2026-10-15-scan-coverage-1`. El reporte está en `estado-seguridad/965123456-seguros-del-sur-sinteticos/vulnerabilidades/2026-10/reporte-scan-coverage.md` y lo que te mostré, en `corridas/salida-scan-coverage.md`, en la misma carpeta de estado.