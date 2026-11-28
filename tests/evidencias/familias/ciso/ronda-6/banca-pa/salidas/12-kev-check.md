# /criterio-vulnerability:kev-check 

Corrí `/kev-check` para 2026-10 con fecha 2026-10-15. Hay **una vulnerabilidad del catálogo KEV abierta después de su fecha de corrección**.

Los términos ya estaban vigentes (versión 1.6), así que no registré ninguna aceptación. La primera línea del archivo de salida dice que la aceptación de José Francisco Ñáñez "ya consta en la configuración". Eso no lo comprobé: la salida de `terminos` solo muestra la versión aceptada, no el nombre de quien aceptó. Ese archivo ya quedó registrado en la corrida con esa línea tal como está. Si hace falta, se corrige y se vuelve a registrar.

**Qué hay que atender (la salida de abajo se copia del reporte):**

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | `kev_past_due` | `bcn-fw-borde-01` · CVE-2099-12002: está en el catálogo KEV desde el 2026-09-17, con corrección al 2026-10-01. El escaneo del 2026-10-10 la sigue encontrando. Se conoce su uso en ransomware. | 14 | `50-escaneos/escaneo-2026-10-10.csv` fila 15 · `50-escaneos/known_exploited_vulnerabilities.csv` fila 3 |

**El resultado.** El catálogo KEV (`50-escaneos/known_exploited_vulnerabilities.csv`) tiene 3 entradas. Dos de ellas están abiertas en el escaneo:

| Activo | Vulnerabilidad | Severidad | Abierta desde | Corrección del catálogo |
|---|---|---|---|---|
| bcn-fw-borde-01 | CVE-2099-12002 | alta | 2026-09-20 | 2026-10-01 |
| bcn-web-01 | CVE-2099-11003 | media | 2026-10-10 | 2026-10-29 |

La fecha de corrección es la del catálogo de CISA (F-06). La directiva que la fija obliga a las agencias federales de los Estados Unidos, y el plazo de la organización es el de su política. El reporte no se publica en Rostrum, porque un informe de vulnerabilidades abiertas es un mapa para un atacante (ADR 0023).

**Lo que no se pudo procesar.** Tres archivos quedaron excluidos por omisión, porque son credenciales, llaves o respaldos:
- `00-referencia/credenciales-vpn.txt`
- `10-controles/A.8.24_certificados/servidor-web.pem`
- `90-continuidad/respaldo-correo-2026-06-20.zip`

**Preguntas que hizo el agente.** Ninguna en esta corrida.

**Fuentes.** `50-escaneos/escaneo-2026-10-10.csv`, `50-escaneos/known_exploited_vulnerabilities.csv` y F-06 (`families/criterio-ciso/FUENTES.es.md`).

El reporte completo está en `estado-seguridad/15566543222013-banco-del-canal-sintetico/vulnerabilidades/2026-10/reporte-kev-check.md`. La salida quedó guardada en `corridas/salida-kev-check.md` de esa misma carpeta de estado. La corrida quedó registrada como `2026-10-15-kev-check-1`, con 9 hallazgos según el motor.