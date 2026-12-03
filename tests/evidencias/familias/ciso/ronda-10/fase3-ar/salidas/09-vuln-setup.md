# /criterio-vulnerability:vuln-setup seguridad/9100000001-banco-de-argentina-sintetizado

Guillermo quedó configurado para Banco de Argentina (sintetizado) y el primer reporte, del periodo 2026-09, muestra una vulnerabilidad vencida.

**Lo que se respondió** (en cada pregunta tomé la respuesta sugerida):
- **Carpeta:** `seguridad/9100000001-banco-de-argentina-sintetizado`. Era la única candidata y ya tenía la marca, así que no la marqué otra vez.
- **Lo excluido:** el motor no encontró credenciales, llaves ni respaldos. No moví nada, pero sugiero pasar dos archivos de lugar:
  - `activos-escaneados_*.csv` irían en `00-referencia/`.
  - `80-revisiones/INC-2026-11_revision_2026-08-28.pdf` iría en `70-incidentes/`.
- **Entidad:** 9100000001, GT, ARS. **Periodo:** 2026-09.
- **Plazos:** crítica 15, alta 30, media 60 y baja 90 días calendario desde la primera detección. Salen de la sección 1, POL-SEC-01, de `00-referencia/politicas-seguridad_2026-09-30.docx`.
- **Escáner:** las dos exportaciones `escaneo_*.csv` traen todas las columnas. Las exportaciones no dicen de qué escáner salen, así que ese campo quedó vacío.
- **Listas de activos escaneados:** el motor pidió una columna de vulnerabilidad que en esos dos archivos no existe; no la inventé. El motor las usa como lista de activos escaneados.
- **Catálogo KEV:** no está en `50-escaneos/`.
- **Ventana de escaneo:** el trimestre, 92 días.
- **Rostrum:** sí se publica.
- **Estado:** `estado-seguridad/9100000001-banco-de-argentina-sintetizado`.
- **Términos 1.6:** aceptados por José Francisco Ñáñez el 2026-10-15. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-vulnerability-2.2.0-2026-10-15.md` y `.pdf`.
- **Configuración:** `.criterio/vulnerabilidades/9100000001/config.json`, validada sin problemas.

**Una diferencia con la política:** la política dice que, si la severidad del escáner y el puntaje CVSS difieren, manda el CVSS. El motor usó la severidad del escáner. El CVSS que la exportación le da a CVE-2026-21902 corresponde a una crítica, pero el reporte la trata como alta. No lo cambié; lo tiene que decidir quien responde por la política.

---

# Las vulnerabilidades contra su plazo · Banco de Argentina (sintetizado) · periodo 2026-09

**Entidad:** Banco de Argentina (sintetizado) (9100000001) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.2.0 · **Comando:** `vuln-sla`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | core-db-01.argentina.bank.local · CVE-2026-21902: alta, abierta desde el 2026-08-15 (61 días) y la política da 30 días | — | — | 31 | `50-escaneos/escaneo_2026-09-30.csv` fila 2 |

## El resultado

**Plazos de la política:** critica 15 días · alta 30 días · media 60 días · baja 90 días

| Activo | Vulnerabilidad | Severidad | Abierta desde | Días | Plazo | Excepción hasta |
|---|---|---|---|---|---|---|
| api-gw-01.argentina.bank.local | CVE-2025-44110 | alta | 2026-07-20 | 87 | 30 | 2026-10-30 |
| core-db-01.argentina.bank.local | CVE-2026-21902 | alta | 2026-08-15 | 61 | 30 | — |

Se publica en Rostrum porque la configuración lo dice.

## Lo que no se pudo procesar

- `50-escaneos/`: no está el catálogo KEV de CISA (known_exploited_vulnerabilities.csv): sin él no se revisa lo explotado

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-escaneos/escaneo_2026-09-30.csv`
- Fuentes técnicas: F-05 (families/criterio-ciso/FUENTES.es.md)

---

**Cuándo vuelvo:** sin reloj. La tarea programada necesita un sí explícito y en esta sesión no lo hubo. Para correrlo a mano: `/criterio-vulnerability:vuln-wake`.

La corrida quedó registrada como `2026-10-15-vuln-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.