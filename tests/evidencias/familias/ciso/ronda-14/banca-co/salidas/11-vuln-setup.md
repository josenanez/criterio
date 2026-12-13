# /criterio-vulnerability:vuln-setup seguridad/901555123-banco-cordillera-sintetico

Guillermo quedó instalado sobre Banco Cordillera Sintético (901555123), con la configuración validada y el primer reporte de plazos generado. Corrí `seguridad.py` en todos los pasos, con `--today 2026-10-15` donde lo aceptaba.

**Configuración**
- **Carpeta y archivos:** la carpeta única tenía 74 archivos. No se abrieron tres: `credenciales-vpn.txt`, `servidor-web.pem` y `respaldo-correo-2026-06-20.zip`. No moví nada. Las 3 revisiones de `80-revisiones/` quedan fuera de lugar y irían en `70-incidentes/`.
- **Exportaciones:** las 3 de `50-escaneos/` son de Tenable y se reconocieron completas, sin preguntas de columnas.
- **Plazos:** crítica 15, alta 30, media 60 y baja 120 días, tomados de la política v3, sección 4. El escaneo debe ser mensual (sección 5). Los plazos se escribieron a partir de la política, no de los valores por omisión del motor.
- **Otras decisiones:** no se publica en Rostrum. No se dejó la marca `_CRITERIO_SEGURIDAD.txt`, y tampoco se creó la tarea programada. A mano se corre `/criterio-vulnerability:vuln-wake`.
- **Términos:** la versión 1.6 quedó aceptada a nombre de José Francisco Ñáñez el 2026-10-15. El comprobante está en `.criterio/terminos/aceptacion-criterio-vulnerability-2.5.0-2026-10-15.md` y `.pdf`.
- **Archivos:** la configuración está en `.criterio/vulnerabilidades/901555123/config.json`. Lo que muestro aquí queda guardado en `estado-seguridad/901555123-banco-cordillera-sintetico/corridas/salida-vuln-setup.md`, y la corrida quedó registrada.

**Primer reporte (periodo 2026-10, corte 2026-10-10): 14 señales**

Lo más urgente son estas tres vulnerabilidades abiertas fuera de plazo y sin excepción vigente:

| Activo | Vulnerabilidad | Severidad | Días abierta | Plazo | Días de retraso |
|---|---|---|---|---|---|
| bco-web-01 | CVE-2099-12001 | crítica | 56 | 15 | 41 |
| bco-ad-01 | CVE-2099-12006 | crítica | 25 | 15 | 10 |
| bco-db-01 | CVE-2099-12003 | media | 136 | 60 | 76 |

La excepción de CVE-2099-12003 en bco-db-01 venció el 2026-09-30 y la vulnerabilidad sigue abierta. Las otras 10 señales incluyen un KEV vencido, un KEV mitigado sin evidencia y 2 activos sin escanear. Están en `resultados.json` y en el reporte `reporte-vuln-sla.md`, dentro de `vulnerabilidades/2026-10/`. El informe no se publica.

Por un `cd` mío, la primera llamada con ruta relativa dejó el directorio de trabajo en `50-escaneos/`. Lo volví a la raíz antes de seguir y no afectó ningún resultado.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.