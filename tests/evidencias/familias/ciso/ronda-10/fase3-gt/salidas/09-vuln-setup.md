# /criterio-vulnerability:vuln-setup seguridad/9200000002-banco-de-guatemala-sintetizado

Soy Guillermo. Pongo cada vulnerabilidad del escáner al lado del plazo para corregirla; no corro escaneos ni apruebo excepciones.

**Carpeta:** encontré una sola candidata, ya marcada con `_CRITERIO_SEGURIDAD.txt` (Banco de Guatemala (sintetizado), 9200000002) y con las diez carpetas de la estructura: `seguridad/9200000002-banco-de-guatemala-sintetizado`. Respuesta sugerida: sí.

**Lo que procesé:** 31 documentos.
- **Excluidos:** ninguno. No hay credenciales, llaves ni respaldos en la carpeta.
- **Archivos que irían en otra carpeta** (no moví nada):
  - `50-escaneos/activos-escaneados_2026-08-15.csv` y `…_2026-09-30.csv` irían en `00-referencia/`.
  - `80-revisiones/INC-2026-21_revision_2026-08-28.pdf` iría en `70-incidentes/`.

**Exportaciones del escáner:** `escaneo_2026-08-15.csv` y `escaneo_2026-09-30.csv`, con 3 filas cada una.
- Reconocí todas las columnas que hacen falta: activo (`hostname`), vulnerabilidad (`cve`), severidad (`severidad_escaner`), CVSS (`cvss_score`), primera detección y fecha del escaneo.
- Por las columnas no se identifica el fabricante del escáner.
- Las listas `activos-escaneados_*` dicen qué activos se escanearon; no traen vulnerabilidades. El motor las usa para medir la cobertura.
- Respuesta sugerida: sí, se procesan.

**Respuestas, una línea cada una:**
- **Entidad:** Banco de Guatemala (sintetizado), identificación fiscal 9200000002, GT, GTQ.
- **Periodo:** 2026-09.
- **Plazos de corrección:** salen de POL-SEC-01, sección 1 de `00-referencia/politicas-seguridad_2026-09-30.docx`. Crítica 15, alta 30, media 60 y baja 90 días calendario, contados desde la primera detección. Quedaron registrados.
- **Catálogo KEV de CISA:** **no está en `50-escaneos/`**, así que no se revisa qué vulnerabilidades se están explotando. Hay que descargarlo y dejarlo en esa carpeta.
- **Ventana de escaneo:** el trimestre, registrado como 90 días. La política no la fija.
- **Publicar en Rostrum:** sí, por decisión de la persona.
- **Estado:** `estado-seguridad/9200000002-banco-de-guatemala-sintetizado`.
- **Marca de la carpeta:** ya existía, así que no la pedí.

**Términos (versión 1.6):** mostré el texto tal cual y los aceptó José Francisco Ñáñez. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-vulnerability-2.1.0-2026-10-15.md` y `.pdf`.

**Configuración:** `.criterio/vulnerabilidades/9200000002/config.json`, validada sin problemas.

**⚠ La severidad de una vulnerabilidad no sigue la política.** POL-SEC-01 dice que, si no coinciden, manda el CVSS sobre la severidad del escáner.
- CVE-2026-21902 en core-db-01 viene del escáner como Alta, con CVSS 9.8. Según la política sería Crítica, con plazo de 15 días.
- El motor usa la severidad del escáner cuando la exportación la trae, así que el reporte la trata como Alta, con plazo de 30 días.
- Hay que corregirlo en el motor. Intenté hacer que mandara el puntaje cambiando qué columna lee como severidad, pero así ninguna fila quedaba con severidad, y lo revertí.
- Lo dejé anotado en las preguntas de la ficha.

---

# Las vulnerabilidades contra su plazo · Banco de Guatemala (sintetizado) · periodo 2026-09

**Entidad:** Banco de Guatemala (sintetizado) (9200000002) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.1.0 · **Comando:** `vuln-sla`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | core-db-01.guatemala.bank.local · CVE-2026-21902: alta, abierta desde el 2026-08-15 (61 días) y la política da 30 días | — | — | 31 | `50-escaneos/escaneo_2026-09-30.csv` fila 2 |

## El resultado

**Plazos de la política:** critica 15 días · alta 30 días · media 60 días · baja 90 días

| Activo | Vulnerabilidad | Severidad | Abierta desde | Días | Plazo | Excepción hasta |
|---|---|---|---|---|---|---|
| api-gw-01.guatemala.bank.local | CVE-2025-44110 | alta | 2026-07-20 | 87 | 30 | 2026-10-30 |
| core-db-01.guatemala.bank.local | CVE-2026-21902 | alta | 2026-08-15 | 61 | 30 | — |

Se publica en Rostrum porque la configuración lo dice.

## Lo que no se pudo procesar

- `50-escaneos/`: no está el catálogo KEV de CISA (known_exploited_vulnerabilities.csv): sin él no se revisa lo explotado

## Las preguntas que hizo

- ¿Cuáles son los plazos de corrección por severidad? → Los de POL-SEC-01, sección 1 de 00-referencia/politicas-seguridad_2026-09-30.docx: crítica 15, alta 30, media 60 y baja 90 días calendario desde la primera detección. Confirmados en el setup.
- ¿Cada cuántos días tiene que escanearse un activo del inventario? → La persona respondió «el trimestre»; se registró como 90 días en thresholds.scan_window_days. La política no lo dice.
- ¿Se publican los reportes de Guillermo en Rostrum? → Sí, por decisión de la persona en el setup (vulnerability.publish: true).
- La política dice que, si difieren, prevalece el CVSS v3.1 sobre la severidad del escáner. ¿Cómo se clasifica CVE-2026-21902 en core-db-01, que el escáner marca Alta con CVSS 9.8? → Por POL-SEC-01, sección 1, le corresponde Crítica (15 días). El motor de esta versión aplica la severidad del escáner cuando la trae, así que el cálculo de este periodo la trata como Alta (30 días). Queda pendiente de corregir en el motor; no se forzó con un mapeo de columnas porque hacerlo deja sin severidad a todas las filas.

## Fuentes

- `50-escaneos/escaneo_2026-09-30.csv`
- Fuentes técnicas: F-05 (families/criterio-ciso/FUENTES.es.md)

---

**Cuándo vuelvo:** sin reloj. Crear la tarea programada necesita un sí explícito, y en esta sesión no lo dio nadie. Se corre a mano con `/criterio-vulnerability:vuln-wake`.

La corrida quedó registrada como `2026-10-15-vuln-setup-1`, y lo que se mostró está en `estado-seguridad/9200000002-banco-de-guatemala-sintetizado/corridas/salida-vuln-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.