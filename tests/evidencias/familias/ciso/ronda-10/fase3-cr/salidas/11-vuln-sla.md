# /criterio-vulnerability:vuln-sla 

Los términos ya estaban vigentes (versión 1.6, aceptados), así que no hizo falta registrar la aceptación. Una vulnerabilidad lleva más tiempo abierta que su plazo y no tiene excepción, y falta el catálogo KEV.

**Las vulnerabilidades contra su plazo · Banco de Costa Rica (sintetizado) · periodo 2026-10**

Fecha de corte del escaneo: 2026-09-30. Procesado el 2026-10-15.

**Lo que hay que atender**
- `core-db-01.costa-rica.bank.local` · CVE-2026-21902: severidad alta, abierta desde el 2026-08-15 (61 días). La política da 30 días, así que va 31 días fuera de plazo y no tiene excepción vigente. Cita: `50-escaneos/escaneo_2026-09-30.csv`, fila 2.

**El resultado**

Plazos de la política: crítica 15 días, alta 30, media 60, baja 90.

| Activo | Vulnerabilidad | Severidad | Abierta desde | Días | Plazo | Excepción hasta |
|---|---|---|---|---|---|---|
| api-gw-01.costa-rica.bank.local | CVE-2025-44110 | alta | 2026-07-20 | 87 | 30 | 2026-10-30 |
| core-db-01.costa-rica.bank.local | CVE-2026-21902 | alta | 2026-08-15 | 61 | 30 | — |

`api-gw-01` también pasa de su plazo (87 días contra 30), pero tiene una excepción vigente hasta el 2026-10-30. Por eso no aparece entre las señales.

El reporte dice que se publica en Rostrum porque la configuración lo dice.

**Lo que no se pudo procesar**
- No está el catálogo KEV de CISA (`known_exploited_vulnerabilities.csv`) en `50-escaneos/`. Sin él no se revisa si alguna vulnerabilidad abierta está siendo explotada.

**Las preguntas que hizo:** ninguna en esta corrida.

**Fuentes:** `50-escaneos/escaneo_2026-09-30.csv`; F-05 (`families/criterio-ciso/FUENTES.es.md`).

La corrida quedó registrada como `2026-10-15-vuln-sla-1`, con 1 hallazgo. El reporte está en `estado-seguridad/9300000003-banco-de-costa-rica-sintetizado/vulnerabilidades/2026-10/reporte-vuln-sla.md`. Lo que se mostró quedó en `corridas/salida-vuln-sla.md`, en la misma carpeta de estado.