# /criterio-vulnerability:vuln-setup seguridad/901555123-banco-cordillera-sintetico

Guillermo quedó instalado sobre Banco Cordillera Sintético (901555123), y la primera ficha del periodo 2026-10 ya está calculada.

**Qué se configuró**
- **Carpeta:** `seguridad/901555123-banco-cordillera-sintetico`. Era la única candidata y la tomé tal cual. Dejé la marca `_CRITERIO_SEGURIDAD.txt`, que era la respuesta sugerida.
- **Excluidos sin abrir:** `credenciales-vpn.txt`, `servidor-web.pem` y `respaldo-correo-2026-06-20.zip`.
- **Fuera de lugar:** las tres revisiones de `80-revisiones/` irían en `70-incidentes/`. No moví nada.
- **Exportaciones:** las tres de `50-escaneos/` son formato Tenable. El motor reconoció todas las columnas, así que no hizo falta preguntar nada.
- **Plazos de corrección:** 15, 30, 60 y 120 días para crítica, alta, media y baja (política v3, sección 4). Los usé en vez de los 90 y 180 días del ejemplo para media y baja.
- **Escaneo:** al menos una vez al mes (sección 5), es decir, 30 días.
- **Publicación:** no se publica en Rostrum. El reporte lo dice así: un informe de vulnerabilidades abiertas es un mapa para un atacante.
- **Términos 1.6:** los aceptó José Francisco Ñáñez el 2026-10-15. El comprobante en Markdown y PDF está en `.criterio/terminos/`.
- **Reloj:** sin reloj, porque nadie confirmó la tarea programada. A mano se corre con `/criterio-vulnerability:vuln-wake`.

**Primera ficha (corte 2026-10-10)**

Salieron 11 señales en total. El reporte `vuln-sla` destaca cuatro:
1. **bco-db-01, CVE-2099-12003:** media, abierta 136 días con plazo de 60. Lleva 76 días de atraso.
2. **bco-web-01, CVE-2099-12001:** crítica, abierta 56 días con plazo de 15. Lleva 41 días de atraso.
3. **bco-ad-01, CVE-2099-12006:** crítica, abierta 25 días con plazo de 15. Lleva 10 días de atraso.
4. **Excepción vencida:** la de CVE-2099-12003 en bco-db-01 venció el 2026-09-30 y la vulnerabilidad sigue abierta.

Las otras siete señales son una de hallazgo de pentest fuera de plazo, una de KEV vencido, dos de cierres sin reescaneo, una de cierre de pentest sin nueva prueba y dos de activos sin escanear.

Los archivos están en:
- `estado-seguridad/901555123-banco-cordillera-sintetico/vulnerabilidades/2026-10/reporte-vuln-sla.md`
- `estado-seguridad/901555123-banco-cordillera-sintetico/corridas/salida-vuln-setup.md`

La corrida quedó registrada como `2026-10-15-vuln-setup-1`.