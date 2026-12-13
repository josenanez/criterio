# /criterio-vulnerability:vuln-scan 

Términos vigentes; la exportación más reciente se reconoció sin preguntas. Un archivo de `80-revisiones/` está fuera de lugar (iría en `70-incidentes/`) y tres archivos sensibles no se abrieron.

# Qué cambió en las vulnerabilidades · Cooperativa Control Sintética · periodo 2026-10

**Entidad:** Cooperativa Control Sintética (900777888) · **Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.5.0 · **Comando:** `vuln-scan`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

| Escaneo | Fecha | Activos | Hallazgos |
|---|---|---|---|
| `50-escaneos/escaneo-2026-08-20.csv` | 2026-08-20 | 8 | 2 |
| `50-escaneos/escaneo-2026-09-20.csv` | 2026-09-20 | 9 | 1 |
| `50-escaneos/escaneo-2026-10-10.csv` | 2026-10-10 | 8 | 3 |

**Abiertas en el último escaneo de cada activo:** 3 · **Catálogo KEV:** `50-escaneos/known_exploited_vulnerabilities.csv`, 2 entradas.

**Excluidos por omisión:** 3 archivos (credenciales, llaves o respaldos) que el motor no abre: `00-referencia/credenciales-vpn.txt`, `10-controles/A.8.24_certificados/servidor-web.pem`, `90-continuidad/respaldo-correo-2026-06-20.zip`.

No se publica en Rostrum: un informe de vulnerabilidades abiertas es un mapa para un atacante (ADR 0023).

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión; por su nombre es una credencial o una llave.
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión; .pem es una llave, una credencial o un respaldo.
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión; .zip es una llave, una credencial o un respaldo.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- Sin documentos citados.
- Fuentes técnicas: F-05, F-06 (families/criterio-ciso/FUENTES.es.md)

---

La corrida quedó registrada como `2026-10-15-vuln-scan-1`. La salida está en `estado-seguridad/900777888-cooperativa-control-sintetica/corridas/salida-vuln-scan.md`.

- **Términos:** el motor los dio por vigentes (aceptada con la versión 2.5.0). No registré ninguna aceptación nueva, porque no hizo falta.
- **Ruta del escaneo:** el comando `escaneo` necesita la ruta desde la raíz del espacio de trabajo, es decir `seguridad/900777888-cooperativa-control-sintetica/50-escaneos/…`. Con la ruta relativa a `50-escaneos/` falló con `FileNotFoundError`.
- **Por qué el reporte dice «Nada abierto» y a la vez 3 abiertas:** el motor da las dos cifras. Las 3 abiertas son hallazgos del último escaneo. La frase «Nada abierto» es el resultado de la sección «Lo que hay que atender», que cubre solo señales de este comando. El plazo contra la política y el cruce con KEV son de `/criterio-vulnerability:vuln-sla` y `/criterio-vulnerability:kev-check`.