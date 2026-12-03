# /criterio-vulnerability:vuln-setup seguridad/9300000003-banco-de-costa-rica-sintetizado

Soy Guillermo. Pongo cada vulnerabilidad del escáner al lado del plazo para corregirla; no corro escaneos ni apruebo excepciones.

**La carpeta:** solo hay una candidata, `seguridad/9300000003-banco-de-costa-rica-sintetizado`. Ya tenía la marca `_CRITERIO_SEGURIDAD.txt` del Banco de Costa Rica (sintetizado) · 9300000003 y trae las diez subcarpetas de la estructura. Es la que uso.

**Lo que encontré:** 31 documentos. No hay credenciales, llaves ni respaldos que excluir. Tres archivos están en una carpeta que no les corresponde; lo digo solo como sugerencia y no moví nada:
- Los dos `50-escaneos/activos-escaneados_*.csv` irían en `00-referencia/`.
- `80-revisiones/INC-2026-31_revision_2026-08-28.pdf` iría en `70-incidentes/`.

**Exportaciones del escáner:**
- **`escaneo_2026-08-15.csv` y `escaneo_2026-09-30.csv`:** el motor reconoció todas sus columnas: `hostname`, `cve`, `severidad_escaner`, `cvss_score`, `fecha_primera_deteccion` y `fecha_escaneo`.
- **`activos-escaneados_*.csv`:** son listas de los activos que se escanearon, no de vulnerabilidades. No les asigné columna de vulnerabilidad porque sería inventarla.

**Respuestas** (una línea cada una):
1. **Entidad:** Banco de Costa Rica (sintetizado), identificación fiscal 9300000003 (sintética), Costa Rica, en colones (CRC).
2. **Periodo:** 2026-09.
3. **Plazos de corrección:** crítica 15, alta 30, media 60 y baja 90 días calendario, desde la primera detección. Salen de la sección 1 de la política POL-SEC-01, en `00-referencia/politicas-seguridad_2026-09-30.docx`.
4. **Escáner:** los documentos no dicen cuál es. Las columnas se reconocieron solas, así que el nombre del producto queda vacío.
5. **Catálogo KEV de CISA:** no está en `50-escaneos/`.
6. **Cada cuántos días se escanea un activo:** el trimestre, que tomé como 90 días porque nadie dio la cifra exacta.
7. **Rostrum:** sí se publica, por decisión de la persona. Por omisión no se publicaría.
8. **Dónde guardo lo que encuentro:** `estado-seguridad/9300000003-banco-de-costa-rica-sintetizado`.
9. **Términos 1.6:** los mostré tal cual y quedaron aceptados por José Francisco Ñáñez. El comprobante está en `.criterio/terminos/aceptacion-criterio-vulnerability-2.1.0-2026-10-15.md` y en el `.pdf` con el mismo nombre.
10. **Marca de la carpeta:** ya estaba y se volvió a escribir.

La configuración quedó en `.criterio/vulnerabilidades/9300000003/config.json`.

Una vulnerabilidad pasó su plazo sin una excepción vigente. La otra también lo pasó, pero tiene una excepción hasta el 2026-10-30. El catálogo KEV falta, así que no se revisó qué está siendo explotado.

# Las vulnerabilidades contra su plazo · Banco de Costa Rica (sintetizado) · periodo 2026-09

**Entidad:** Banco de Costa Rica (sintetizado) (9300000003) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.1.0 · **Comando:** `vuln-sla`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | core-db-01.costa-rica.bank.local · CVE-2026-21902: alta, abierta desde el 2026-08-15 (61 días) y la política da 30 días | — | — | 31 | `50-escaneos/escaneo_2026-09-30.csv` fila 2 |

## El resultado

**Plazos de la política:** critica 15 días · alta 30 días · media 60 días · baja 90 días

| Activo | Vulnerabilidad | Severidad | Abierta desde | Días | Plazo | Excepción hasta |
|---|---|---|---|---|---|---|
| api-gw-01.costa-rica.bank.local | CVE-2025-44110 | alta | 2026-07-20 | 87 | 30 | 2026-10-30 |
| core-db-01.costa-rica.bank.local | CVE-2026-21902 | alta | 2026-08-15 | 61 | 30 | — |

Se publica en Rostrum porque la configuración lo dice.

## Lo que no se pudo procesar

- `50-escaneos/`: no está el catálogo KEV de CISA (known_exploited_vulnerabilities.csv): sin él no se revisa lo explotado

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-escaneos/escaneo_2026-09-30.csv`
- Fuentes técnicas: F-05 (families/criterio-ciso/FUENTES.es.md)

---

**Cuándo vuelvo:** sin reloj, porque en esta sesión de prueba nadie podía decir sí a la tarea programada. A mano se corre con `/criterio-vulnerability:vuln-wake`.

**Para el motor:** con `escaneo`, `--file` solo funcionó con la ruta completa desde la carpeta de la sesión, no relativa a la carpeta de documentos.

La corrida quedó registrada como `2026-10-15-vuln-setup-1`, y esta salida está en `estado-seguridad/9300000003-banco-de-costa-rica-sintetizado/corridas/salida-vuln-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.