# /criterio-vulnerability:vuln-setup seguridad/9500000005-banco-de-honduras-sintetizado

Soy Guillermo. Pongo cada vulnerabilidad del escáner al lado del plazo para corregirla; no corro escaneos ni apruebo excepciones.

La configuración está lista y la primera ficha (2026-09) también. Hay una vulnerabilidad alta abierta después de su plazo y sin una excepción vigente.

**Carpeta:** la única que encontré fue `seguridad/9500000005-banco-de-honduras-sintetizado`, con las diez carpetas de 00-referencia/ a 90-continuidad/. La propuse y quedó elegida.

**Procesé 31 documentos.** No excluí ninguno: no hay credenciales, llaves ni respaldos.

**Archivos que irían en otra carpeta** (solo es una sugerencia; no moví nada):
- `50-escaneos/activos-escaneados_2026-08-15.csv` y `activos-escaneados_2026-09-30.csv` irían en `00-referencia/`.
- `80-revisiones/INC-2026-51_revision_2026-08-28.pdf` iría en `70-incidentes/`.

**Respuestas (una línea cada una):**
- **Entidad:** Banco de Honduras (sintetizado), identificación fiscal 9500000005 (sintética, la dio la persona), HN, HNL. Periodo 2026-09.
- **Plazos:** los saqué de POL-SEC-01 §1 (`00-referencia/politicas-seguridad_2026-09-30.docx`): crítica 15, alta 30, media 60 y baja 90 días calendario, contados desde la primera detección.
- **Escáner:** el producto no se identifica. En las dos `escaneo_*.csv` reconocí las columnas `hostname`, `cve`, `severidad_escaner`, `cvss_score`, `fecha_primera_deteccion` y `fecha_escaneo`, así que no hubo que señalar ninguna a mano.
- **Archivos `activos-escaneados_*.csv`:** son listas de activos escaneados, no de vulnerabilidades. No tienen una columna de vulnerabilidad y no le asigné ninguna.
- **Catálogo KEV de CISA:** no está en `50-escaneos/`.
- **Ventana de escaneo:** la persona dijo «el trimestre». La convertí yo a 90 días en `thresholds.scan_window_days`; la política no da esa cifra.
- **Rostrum:** sí se publica, porque la persona lo pidió expresamente (`publish: true`). Por omisión no se publicaría: un informe de vulnerabilidades abiertas es un mapa para un atacante.
- **Estado:** `estado-seguridad/9500000005-banco-de-honduras-sintetizado`.
- **Marca `_CRITERIO_SEGURIDAD.txt`:** no la dejé, porque nadie dijo que sí.

**Términos (versión 1.6):** los mostré tal cual y quedaron aceptados por José Francisco Ñáñez el 2026-10-15. El comprobante está en `.criterio/terminos/aceptacion-criterio-vulnerability-2.1.0-2026-10-15.md` y `.pdf`. Ojo: esa versión de los términos lleva fecha 2026-11-16, posterior a la fecha de esta prueba.

**Configuración:** `.criterio/vulnerabilidades/9500000005/config.json`. La validación no encontró problemas.

---

# Las vulnerabilidades contra su plazo · Banco de Honduras (sintetizado) · periodo 2026-09

**Entidad:** Banco de Honduras (sintetizado) (9500000005) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.1.0 · **Comando:** `vuln-sla`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | core-db-01.honduras.bank.local · CVE-2026-21902: alta, abierta desde el 2026-08-15 (61 días) y la política da 30 días | — | — | 31 | `50-escaneos/escaneo_2026-09-30.csv` fila 2 |

## El resultado

**Plazos de la política:** critica 15 días · alta 30 días · media 60 días · baja 90 días

| Activo | Vulnerabilidad | Severidad | Abierta desde | Días | Plazo | Excepción hasta |
|---|---|---|---|---|---|---|
| api-gw-01.honduras.bank.local | CVE-2025-44110 | alta | 2026-07-20 | 87 | 30 | 2026-10-30 |
| core-db-01.honduras.bank.local | CVE-2026-21902 | alta | 2026-08-15 | 61 | 30 | — |

Se publica en Rostrum porque la configuración lo dice.

## Lo que no se pudo procesar

- `50-escaneos/`: no está el catálogo KEV de CISA (known_exploited_vulnerabilities.csv): sin él no se revisa lo explotado

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-escaneos/escaneo_2026-09-30.csv`
- Fuentes técnicas: F-05 (families/criterio-ciso/FUENTES.es.md)

---

**Cuándo vuelvo:** sin reloj. No hubo un sí para la tarea programada; se corre a mano con `/criterio-vulnerability:vuln-wake`.

La corrida quedó registrada como `2026-10-15-vuln-setup-1`. Lo que se mostró está en `estado-seguridad/9500000005-banco-de-honduras-sintetizado/corridas/salida-vuln-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.