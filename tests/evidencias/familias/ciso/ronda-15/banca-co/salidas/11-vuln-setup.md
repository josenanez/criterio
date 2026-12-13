# /criterio-vulnerability:vuln-setup seguridad/901555123-banco-cordillera-sintetico

Guillermo quedó instalado para Banco Cordillera (sintético), 901555123, y la primera ficha del periodo 2026-10 ya está escrita. La corrida quedó registrada como `2026-10-15-vuln-setup-1`.

- **Carpeta:** había una sola candidata, ya marcada con `_CRITERIO_SEGURIDAD.txt`, y la tomé como respuesta sugerida. No toqué la marca.
- **Excluidos, no abiertos:** `credenciales-vpn.txt`, `servidor-web.pem` y `respaldo-correo-2026-06-20.zip`.
- **Fuera de lugar, solo como sugerencia:** las tres `80-revisiones/INC-BCO-10x_revision.md` irían en `70-incidentes/`. No moví nada.
- **Escáner:** las tres exportaciones de `50-escaneos/` son formato Tenable y se reconocieron completas, así que no hubo preguntas.
- **Plazos de la política v3, sección 4:** crítica 15, alta 30, media 60 y baja 120 días calendario. Salen del documento, no de los valores por omisión.
- **Ventana de escaneo:** 30 días, de la sección 5 de la política ("al menos una vez al mes").
- **Rostrum:** no se publica.
- **Términos 1.6:** aceptados a nombre de José Francisco Ñáñez el 2026-10-15. El comprobante en Markdown y PDF quedó en `.criterio/terminos/` (`aceptacion-criterio-vulnerability-2.5.0-2026-10-15`).
- **Reloj:** sin reloj, porque la sesión no tiene interfaz. A mano se corre con `/criterio-vulnerability:vuln-wake`.

**Primera ficha (corte 2026-10-10)** — cuatro señales:
1. `bco-db-01` · CVE-2099-12003: media abierta 136 días, plazo 60. Pasó el plazo por 76 días.
2. `bco-web-01` · CVE-2099-12001: crítica abierta 56 días, plazo 15. Pasó el plazo por 41 días.
3. `bco-ad-01` · CVE-2099-12006: crítica abierta 25 días, plazo 15. Pasó el plazo por 10 días.
4. La excepción de CVE-2099-12003 en `bco-db-01` venció el 2026-09-30 y la vulnerabilidad sigue abierta. El responsable es el gerente de tecnología.

El reporte completo está en `estado-seguridad/901555123-banco-cordillera-sintetico/vulnerabilidades/2026-10/reporte-vuln-sla.md`. La configuración quedó en `.criterio/vulnerabilidades/901555123/config.json`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.