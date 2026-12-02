# /criterio-vulnerability:vuln-sla 

Hay cuatro señales sobre Petroleira da Bacia de Santos (sintética), periodo 2026-10, con corte del escaneo el 2026-10-10. Los términos estaban vigentes, así que no hizo falta registrar la aceptación de José Francisco Ñáñez.

El motor calculó todas las cifras. Tres vulnerabilidades siguen abiertas pasado el plazo de su severidad, sin una excepción vigente:

| Activo | Vulnerabilidad | Severidad | Días abierta | Plazo |
|---|---|---|---|---|
| pbs-db-01 | CVE-2099-12003 | media | 136 | 90 |
| pbs-web-01 | CVE-2099-12001 | crítica | 56 | 15 |
| pbs-ad-01 | CVE-2099-12006 | crítica | 25 | 15 |

La cuarta señal es la excepción de CVE-2099-12003 en pbs-db-01. Venció el 2026-09-30 y la vulnerabilidad sigue abierta. El responsable es el Gerente de tecnología.

El reporte completo, con la tabla de las nueve vulnerabilidades abiertas, quedó en `estado-seguridad/45678912000155-petroleira-da-bacia-de-santos-sintetica/vulnerabilidades/2026-10/reporte-vuln-sla.md`. No se publicó en Rostrum.

El motor no abrió tres archivos de credenciales, llaves o respaldos: `credenciales-vpn.txt`, `servidor-web.pem` y `respaldo-correo-2026-06-20.zip`. No hubo preguntas en esta corrida.

La salida quedó en `corridas/salida-vuln-sla.md` y la corrida se registró como `2026-10-15-vuln-sla-1`, con 9 hallazgos.