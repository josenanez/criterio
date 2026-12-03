# /criterio-vulnerability:kev-check 

Los términos están vigentes. Se aceptaron en `vuln-setup`, así que no pedí ninguna aceptación nueva. Hay una vulnerabilidad del catálogo KEV abierta después de su fecha de corrección.

# Lo explotado: el catálogo KEV · Constructora del Istmo Sintética · periodo 2026-10

**Entidad:** Constructora del Istmo Sintética (15577890122017) · **Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.0.1 · **Comando:** `kev-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vulnerabilidad del catálogo KEV sigue abierta después de su fecha de corrección (`kev_past_due`) | cis-fw-borde-01 · CVE-2099-12002: está en el catálogo KEV desde el 2026-09-17 con corrección al 2026-10-01, y el escaneo del 2026-10-10 la sigue encontrando · uso conocido en ransomware | — | — | 14 | `50-escaneos/escaneo-2026-10-10.json.gz` fila 6 · `50-escaneos/known_exploited_vulnerabilities.csv` fila 3 |

## El resultado

**Catálogo KEV:** `50-escaneos/known_exploited_vulnerabilities.csv`, 3 entradas.

| Activo | Vulnerabilidad | Severidad | Abierta desde | Corrección del catálogo |
|---|---|---|---|---|
| cis-fw-borde-01 | CVE-2099-12002 | alta | 2026-09-20 | 2026-10-01 |
| cis-web-01 | CVE-2099-11003 | media | 2026-10-10 | 2026-10-29 |

La fecha de corrección es la que trae el catálogo de CISA (F-06); la directiva que la fija obliga a las agencias federales de los Estados Unidos, y el plazo de la organización es el de su política.

No se publica en Rostrum: un informe de vulnerabilidades abiertas es un mapa para un atacante (ADR 0023).

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo
- `50-escaneos/`: las exportaciones de Microsoft Defender listan vulnerabilidades, no los equipos escaneados: la cobertura del inventario no se calcula sin otra exportación que lo diga

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-escaneos/escaneo-2026-10-10.json.gz`
- `50-escaneos/known_exploited_vulnerabilities.csv`
- Fuentes técnicas: F-06 (families/criterio-ciso/FUENTES.es.md)

La corrida quedó registrada como `2026-10-15-kev-check-1`. La salida está en `corridas/salida-kev-check.md`, dentro de la carpeta de estado de la entidad.