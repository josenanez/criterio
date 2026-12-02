# /criterio-vulnerability:kev-check 

Una vulnerabilidad del catálogo KEV sigue abierta después de su fecha de corrección: CVE-2099-12002 en `mdc-fw-borde-01`. Se conoce su uso en ransomware.

Los términos 1.6 estaban vigentes y quedaron aceptados a nombre de José Francisco Ñáñez, fecha 2026-10-15. Usé `--today 2026-10-15` en cada llamada. Las demás preguntas tomaron la respuesta sugerida, y el reporte las lista.

# Lo explotado: el catálogo KEV · Minera del Desierto de Atacama (sintética) · periodo 2026-10

**Entidad:** Minera del Desierto de Atacama (sintética) (766123458) · **Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 1.8.0 · **Comando:** `kev-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vulnerabilidad del catálogo KEV sigue abierta después de su fecha de corrección (`kev_past_due`) | mdc-fw-borde-01 · CVE-2099-12002: está en el catálogo KEV desde el 2026-09-17 con corrección al 2026-10-01, y el escaneo del 2026-10-10 la sigue encontrando · uso conocido en ransomware | — | — | 14 | `50-escaneos/escaneo-2026-10-10.csv` fila 15 · `50-escaneos/known_exploited_vulnerabilities.csv` fila 3 |

## El resultado

**Catálogo KEV:** `50-escaneos/known_exploited_vulnerabilities.csv`, 3 entradas.

| Activo | Vulnerabilidad | Severidad | Abierta desde | Corrección del catálogo |
|---|---|---|---|---|
| mdc-fw-borde-01 | CVE-2099-12002 | alta | 2026-09-20 | 2026-10-01 |
| mdc-web-01 | CVE-2099-11003 | media | 2026-10-10 | 2026-10-29 |

La fecha de corrección es la que trae el catálogo de CISA (F-06); la directiva que la fija obliga a las agencias federales de los Estados Unidos, y el plazo de la organización es el de su política.

No se publica en Rostrum: un informe de vulnerabilidades abiertas es un mapa para un atacante (ADR 0023).

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

- ¿Cuál es la carpeta de la entidad? → seguridad/766123458-minera-del-desierto-de-atacama-sintetica (sugerida: única candidata, ya marcada con _CRITERIO_SEGURIDAD.txt; sesión de prueba sin interfaz)
- ¿Entidad, identificación fiscal y país? → Minera del Desierto de Atacama (sintética), 766123458, CL (sugerida: la misma del setup de Alexis)
- ¿Periodo? → 2026-10 (sugerida desde la fecha de la prueba)
- ¿Plazos de corrección por severidad? → Crítica 15, alta 30, media 90, baja 180 días calendario, contados desde la primera detección (sugerida desde la política)
- ¿De qué escáner salen las exportaciones? → Tenable Vulnerability Management: el motor reconoció asset.name, definition.cve, definition.name, severity, definition.cvss4.base_score, first_observed y last_seen en las tres exportaciones; sin mapeo en scanner.columns (sugerida)
- ¿El catálogo KEV de CISA está en 50-escaneos/? → Sí: known_exploited_vulnerabilities.csv; es el catálogo, no una exportación del escáner, por eso no trae columna de activo (sugerida)
- ¿Cada cuántos días tiene que escanearse un activo del inventario? → 30 días: la política dice «al menos una vez al mes» (sugerida)
- ¿Se publican los reportes en Rostrum? → No (por omisión: un informe de vulnerabilidades abiertas es un mapa para un atacante)
- ¿Dónde guardo lo que encuentro? → estado-seguridad/766123458-minera-del-desierto-de-atacama-sintetica (sugerida: el mismo estado de la familia)
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-10-15
- ¿Marco la carpeta con _CRITERIO_SEGURIDAD.txt? → No se preguntó: la carpeta ya estaba marcada
- ¿Programo la tarea diaria (reloj)? → No: sesión de prueba sin interfaz, sin sí explícito

## Fuentes

- `50-escaneos/escaneo-2026-10-10.csv`
- `50-escaneos/known_exploited_vulnerabilities.csv`
- Fuentes técnicas: F-06 (families/criterio-ciso/FUENTES.es.md)

La corrida quedó registrada como `2026-10-15-kev-check-1`. La salida está en `estado-seguridad/766123458-minera-del-desierto-de-atacama-sintetica/corridas/salida-kev-check.md`.