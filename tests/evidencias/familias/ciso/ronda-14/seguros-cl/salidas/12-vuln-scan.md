# /criterio-vulnerability:vuln-scan 

Corrí `/vuln-scan` para el periodo 2026-10 (fecha de prueba 2026-10-15) y encontré 9 señales. La corrida quedó registrada como `2026-10-15-vuln-scan-1`.

Los términos ya estaban vigentes, así que no registré ninguna aceptación nueva.

El comando `escaneo` falló con las exportaciones `.json.gz`. `compute` sí las procesó, y las tres aparecen en el reporte. Nadie respondió preguntas, así que no hubo ninguna.

Lo que hay que atender, según el reporte del motor:
- **Plazo vencido (3):** CVE-2099-12003 en seg-db-01 (76 días tarde), CVE-2099-12001 en seg-web-01 (46 días) y CVE-2099-12006 en seg-ad-01 (15 días).
- **KEV (2):** CVE-2099-12002 en seg-fw-borde-01 sigue abierta 14 días después de su fecha de corrección, y además figura como mitigada sin evidencia.
- **Cerradas sin reescaneo que lo confirme (2):** TK-203 y TK-202.
- **Excepción vencida (1):** CVE-2099-12003 en seg-db-01, vencida el 2026-09-30.
- **Pentest (1):** PT-02 está cerrado y ninguna nueva prueba lo confirma.

El reporte también advierte que la cobertura del inventario no se calcula. Las exportaciones de Microsoft Defender listan vulnerabilidades, no los equipos escaneados, y falta otra exportación que lo diga.

El motor no abrió tres archivos excluidos por ser credenciales, llaves o respaldos. No se publicó nada en Rostrum.

El reporte está en `estado-seguridad/965123456-seguros-del-sur-sinteticos/vulnerabilidades/2026-10/reporte-vuln-scan.md`. Lo que te mostré, tal cual, está en `estado-seguridad/965123456-seguros-del-sur-sinteticos/corridas/salida-vuln-scan.md`.