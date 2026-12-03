# /criterio-vulnerability:vuln-setup seguridad/901999456-operador-logistico-del-caribe-sintetico

Guillermo quedó listo para el Operador Logístico del Caribe Sintético (NIT 901999456). Se registró la aceptación de los términos y la primera ficha de 2026-10 deja cuatro alertas: dos vulnerabilidades críticas y una media fuera de plazo, y una excepción vencida.

- **Carpeta:** era la única candidata y ya tenía la marca de Alexis, así que no la volví a pedir.
- **Lo que no abrí:** `credenciales-vpn.txt`, `servidor-web.pem` y `respaldo-correo-2026-06-20.zip`. El motor los clasifica como credenciales, llaves o respaldos.
- **Plazos:** crítica 15, alta 30, media 90 y baja 180 días calendario. Salen de la política v3, §4.
- **Ventana de escaneo:** 30 días, de la política §5 («al menos una vez al mes»).
- **Escáner:** el motor reconoció todas las columnas necesarias en las tres exportaciones. Los documentos no dicen de qué escáner salen, así que lo dejé vacío en vez de adivinarlo. El catálogo KEV está como lo descargó la organización.
- **Rostrum:** no se publica, que es lo que viene por omisión.
- **Términos:** aceptados por José Francisco Ñáñez el 2026-10-15. El comprobante está en `.criterio/terminos/aceptacion-criterio-vulnerability-2.0.1-2026-10-15.md` y `.pdf`.
- **Configuración:** `.criterio/vulnerabilidades/901999456/config.json`.
- **Estructura:** según el inventario, las tres revisiones de `80-revisiones/` irían en `70-incidentes/`. No moví nada.

Este reporte solo cruza cada vulnerabilidad con su plazo. Lo que está en el catálogo KEV y la cobertura de los escaneos lo traen `/criterio-vulnerability:kev-check` y `/criterio-vulnerability:scan-coverage`.

# Las vulnerabilidades contra su plazo · Operador Logístico del Caribe Sintético · periodo 2026-10

**Entidad:** Operador Logístico del Caribe Sintético (901999456) · **Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.0.1 · **Comando:** `vuln-sla`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | olc-db-01 · CVE-2099-12003 · Escalamiento en el motor de base de datos: media, abierta desde el 2026-06-01 (136 días) y la política da 90 días | — | — | 46 | `50-escaneos/escaneo-2026-10-10.csv` fila 15 |
| 2 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | olc-web-01 · CVE-2099-12001 · Ejecución remota en el portal: critica, abierta desde el 2026-08-20 (56 días) y la política da 15 días | — | — | 41 | `50-escaneos/escaneo-2026-10-10.csv` fila 13 |
| 3 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | olc-ad-01 · CVE-2099-12006 · Delegación insegura en el directorio: critica, abierta desde el 2026-09-20 (25 días) y la política da 15 días | — | — | 10 | `50-escaneos/escaneo-2026-10-10.csv` fila 18 |
| 4 | Una excepción a la corrección pasó su vencimiento y la vulnerabilidad sigue abierta (`vuln_exception_expired`) | CVE-2099-12003 en olc-db-01: la excepción venció el 2026-09-30 y la vulnerabilidad sigue abierta en olc-db-01 | — | Gerente de tecnología | 15 | `60-remediacion/excepciones.csv` fila 3 · `50-escaneos/escaneo-2026-10-10.csv` fila 15 |

## El resultado

**Plazos de la política:** critica 15 días · alta 30 días · media 90 días · baja 180 días

| Activo | Vulnerabilidad | Severidad | Abierta desde | Días | Plazo | Excepción hasta |
|---|---|---|---|---|---|---|
| olc-ad-01 | CVE-2099-12006 · Delegación insegura en el directorio | critica | 2026-09-20 | 25 | 15 | — |
| olc-app-01 | TLS-DEBIL · Suites de cifrado débiles | baja | 2026-02-01 | 256 | 180 | 2026-12-31 |
| olc-backup-01 | CVE-2099-12004 · Servicio de respaldo expuesto | media | 2026-09-20 | 25 | 90 | — |
| olc-correo-01 | CVE-2099-12005 · Inyección en el servidor de correo | alta | 2026-09-20 | 25 | 30 | — |
| olc-db-01 | CVE-2099-12003 · Escalamiento en el motor de base de datos | media | 2026-06-01 | 136 | 90 | 2026-09-30 |
| olc-fw-borde-01 | CVE-2099-12002 · Omisión de autenticación en el cortafuegos | alta | 2026-09-20 | 25 | 30 | — |
| olc-web-01 | CVE-2099-11001 · Cabecera de seguridad ausente | baja | 2026-10-10 | 5 | 180 | — |
| olc-web-01 | CVE-2099-11003 · Desbordamiento en el servidor web | media | 2026-10-10 | 5 | 90 | — |
| olc-web-01 | CVE-2099-12001 · Ejecución remota en el portal | critica | 2026-08-20 | 56 | 15 | — |

No se publica en Rostrum: un informe de vulnerabilidades abiertas es un mapa para un atacante (ADR 0023).

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-escaneos/escaneo-2026-10-10.csv`
- `60-remediacion/excepciones.csv`
- Fuentes técnicas: F-05 (families/criterio-ciso/FUENTES.es.md)

---

**Cuándo vuelvo:** sin reloj. La tarea programada necesita un sí explícito y en esta prueba no hay nadie que lo dé. Para correrlo a mano: `/criterio-vulnerability:vuln-wake`.

La corrida quedó registrada como `2026-10-15-vuln-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.