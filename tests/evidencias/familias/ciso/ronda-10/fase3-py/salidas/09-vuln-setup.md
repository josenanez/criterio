# /criterio-vulnerability:vuln-setup seguridad/9400000004-banco-de-paraguay-sintetizado

Soy Guillermo. Pongo cada vulnerabilidad del escáner al lado del plazo para corregirla; no corro escaneos ni apruebo excepciones.

Guillermo quedó listo para el Banco de Paraguay (sintetizado). Encontré **una vulnerabilidad fuera de plazo**: CVE-2026-21902 en `core-db-01`. Hay un punto que resolver antes de confiar en las severidades: la política dice que manda el puntaje CVSS, pero el motor usa la severidad del escáner. Por eso esa misma vulnerabilidad aparece como alta aunque su CVSS es 9.8.

**Carpeta:** 1. `seguridad/9400000004-banco-de-paraguay-sintetizado`, con las carpetas de 00-referencia/ a 90-continuidad/. Era la única candidata y la tomé.

**Inventario:** procesé 31 archivos. No hay credenciales, llaves ni respaldos que excluir. Tres archivos parecen estar fuera de lugar; lo dejo solo como sugerencia y no moví nada:
- `50-escaneos/activos-escaneados_2026-08-15.csv` y `activos-escaneados_2026-09-30.csv` irían en `00-referencia/`.
- `80-revisiones/INC-2026-41_revision_2026-08-28.pdf` iría en `70-incidentes/`.

**Respuestas, una por línea:**
- **Entidad:** Banco de Paraguay (sintetizado), identificación fiscal 9400000004 (sintética), PY, en PYG.
- **Periodo:** 2026-09.
- **Plazos:** salen de la política POL-SEC-01, sección 1, en `00-referencia/politicas-seguridad_2026-09-30.docx`. Son días calendario desde la primera detección: crítica 15, alta 30, media 60 y baja 90.
- **Escáner:** CSV de formato genérico. En las dos exportaciones `escaneo` reconoció:
  - activo = `hostname`
  - vulnerabilidad = `cve`
  - severidad = `severidad_escaner`
  - cvss = `cvss_score`
  - primera detección = `fecha_primera_deteccion`
  - fecha = `fecha_escaneo`

  El motor toma las listas `activos-escaneados_*` como prueba de qué activos se escanearon.
- **Catálogo KEV:** no está en `50-escaneos/`.
- **Ventana de escaneo:** el trimestre, que son 92 días (el valor del motor para «trimestral»).
- **Publicar en Rostrum:** sí, porque así lo decidió la persona.
- **Estado:** `estado-seguridad/9400000004-banco-de-paraguay-sintetizado`.
- **Términos (versión 1.6):** «Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal» → los aceptó José Francisco Ñáñez el 2026-10-15.
- **Marca `_CRITERIO_SEGURIDAD.txt`:** no la dejé, porque nadie la autorizó.

**Configuración:** quedó en `.criterio/vulnerabilidades/9400000004/config.json` y el motor la validó sin problemas.

**Comprobante de los términos:** `.criterio/terminos/aceptacion-criterio-vulnerability-2.1.0-2026-10-15.md` y su `.pdf`.

**El punto que hay que resolver:** la política dice que, si el escáner y el CVSS v3.1 no coinciden, manda el CVSS. El motor toma siempre la severidad del escáner y no tiene cómo aplicar esa regla. En `escaneo_2026-09-30.csv`, CVE-2026-21902 viene como «Alta» con CVSS 9.8, y el reporte la trata como alta. Probé a calcular la severidad desde la columna del CVSS, pero así el motor dejó las 3 filas sin severidad, y lo revertí. No la reclasifiqué a mano: quedó como pregunta en la ficha del periodo.

# Las vulnerabilidades contra su plazo · Banco de Paraguay (sintetizado) · periodo 2026-09

**Entidad:** Banco de Paraguay (sintetizado) (9400000004) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.1.0 · **Comando:** `vuln-sla`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | core-db-01.paraguay.bank.local · CVE-2026-21902: alta, abierta desde el 2026-08-15 (61 días) y la política da 30 días | — | — | 31 | `50-escaneos/escaneo_2026-09-30.csv` fila 2 |

## El resultado

**Plazos de la política:** critica 15 días · alta 30 días · media 60 días · baja 90 días

| Activo | Vulnerabilidad | Severidad | Abierta desde | Días | Plazo | Excepción hasta |
|---|---|---|---|---|---|---|
| api-gw-01.paraguay.bank.local | CVE-2025-44110 | alta | 2026-07-20 | 87 | 30 | 2026-10-30 |
| core-db-01.paraguay.bank.local | CVE-2026-21902 | alta | 2026-08-15 | 61 | 30 | — |

Se publica en Rostrum porque la configuración lo dice.

## Lo que no se pudo procesar

- `50-escaneos/`: no está el catálogo KEV de CISA (known_exploited_vulnerabilities.csv): sin él no se revisa lo explotado

## Las preguntas que hizo

- ¿Cuáles son los plazos de corrección por severidad? → Los de la política POL-SEC-01, sección 1, en días calendario desde la primera detección: crítica 15, alta 30, media 60, baja 90. Fuente: 00-referencia/politicas-seguridad_2026-09-30.docx, sección 1.
- ¿Qué severidad manda cuando el escáner y el puntaje CVSS no coinciden? → La política dice que manda el puntaje CVSS v3.1 (sección 1, «Si difiere de la severidad del escáner, prevalece CVSS»). El motor toma la severidad del escáner cuando la exportación la trae y no tiene cómo aplicar esa regla: en escaneo_2026-09-30.csv hay filas cuya severidad del escáner no coincide con su CVSS (p. ej. CVE-2026-21902, «Alta» con 9.8). Queda pendiente de confirmar con la persona; no se reclasificó a mano.
- ¿Cada cuántos días tiene que escanearse un activo del inventario? → El trimestre, según la persona: 92 días, el valor que el motor da a «trimestral».

## Fuentes

- `50-escaneos/escaneo_2026-09-30.csv`
- Fuentes técnicas: F-05 (families/criterio-ciso/FUENTES.es.md)

**Cuándo vuelvo:** sin reloj. No se aceptó la tarea programada; para revisar a mano, corre `/criterio-vulnerability:vuln-wake`.

**La corrida quedó registrada** como `2026-10-15-vuln-setup-1`. Lo que mostré está guardado tal cual en `estado-seguridad/9400000004-banco-de-paraguay-sintetizado/corridas/salida-vuln-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.