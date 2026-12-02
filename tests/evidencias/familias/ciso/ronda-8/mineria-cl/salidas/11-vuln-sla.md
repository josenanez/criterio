# /criterio-vulnerability:vuln-sla 

Tres vulnerabilidades abiertas pasaron el plazo de su severidad y una excepción venció con la vulnerabilidad aún abierta.

# Las vulnerabilidades contra su plazo · Minera del Desierto de Atacama (sintética) · periodo 2026-10

**Entidad:** Minera del Desierto de Atacama (sintética) (766123458) · **Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 1.8.0 · **Comando:** `vuln-sla`

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | Abierta después del plazo, sin excepción vigente (`vuln_past_sla`) | mdc-db-01 · CVE-2099-12003 · Escalamiento en el motor de base de datos: media, abierta desde el 2026-06-01 (136 días) y la política da 90 días | 46 | `50-escaneos/escaneo-2026-10-10.csv` fila 16 |
| 2 | Abierta después del plazo, sin excepción vigente (`vuln_past_sla`) | mdc-web-01 · CVE-2099-12001 · Ejecución remota en el portal: crítica, abierta desde el 2026-08-20 (56 días) y la política da 15 días | 41 | `50-escaneos/escaneo-2026-10-10.csv` fila 14 |
| 3 | Abierta después del plazo, sin excepción vigente (`vuln_past_sla`) | mdc-ad-01 · CVE-2099-12006 · Delegación insegura en el directorio: crítica, abierta desde el 2026-09-20 (25 días) y la política da 15 días | 10 | `50-escaneos/escaneo-2026-10-10.csv` fila 19 |
| 4 | Excepción vencida con la vulnerabilidad abierta (`vuln_exception_expired`) | CVE-2099-12003 en mdc-db-01: la excepción venció el 2026-09-30. Responsable: Gerente de tecnología | 15 | `60-remediacion/excepciones.csv` fila 3 · `50-escaneos/escaneo-2026-10-10.csv` fila 16 |

## El resultado

**Plazos de la política:** crítica 15 días · alta 30 días · media 90 días · baja 180 días

| Activo | Vulnerabilidad | Severidad | Abierta desde | Días | Plazo | Excepción hasta |
|---|---|---|---|---|---|---|
| mdc-ad-01 | CVE-2099-12006 · Delegación insegura en el directorio | crítica | 2026-09-20 | 25 | 15 | — |
| mdc-app-01 | 40001 · Suites de cifrado débiles | baja | 2026-02-01 | 256 | 180 | 2026-12-31 |
| mdc-backup-01 | CVE-2099-12004 · Servicio de respaldo expuesto | media | 2026-09-20 | 25 | 90 | — |
| mdc-correo-01 | CVE-2099-12005 · Inyección en el servidor de correo | alta | 2026-09-20 | 25 | 30 | — |
| mdc-db-01 | CVE-2099-12003 · Escalamiento en el motor de base de datos | media | 2026-06-01 | 136 | 90 | 2026-09-30 |
| mdc-fw-borde-01 | CVE-2099-12002 · Omisión de autenticación en el cortafuegos | alta | 2026-09-20 | 25 | 30 | — |
| mdc-web-01 | CVE-2099-11001 · Cabecera de seguridad ausente | baja | 2026-10-10 | 5 | 180 | — |
| mdc-web-01 | CVE-2099-11003 · Desbordamiento en el servidor web | media | 2026-10-10 | 5 | 90 | — |
| mdc-web-01 | CVE-2099-12001 · Ejecución remota en el portal | crítica | 2026-08-20 | 56 | 15 | — |

No se publica en Rostrum: un informe de vulnerabilidades abiertas es un mapa para un atacante (ADR 0023).

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión (credencial o llave)
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión (llave, credencial o respaldo)
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión (llave, credencial o respaldo)

## Las preguntas que hizo

Las respuestas sugeridas se tomaron de los documentos: carpeta, entidad (CL), periodo 2026-10, plazos 15/30/90/180 días, escáner Tenable, catálogo KEV presente, escaneo cada 30 días, sin publicar en Rostrum, y términos 1.6 aceptados por José Francisco Ñáñez el 2026-10-15. No se programó la tarea diaria por ser una sesión sin interfaz.

## Fuentes

- `50-escaneos/escaneo-2026-10-10.csv`
- `60-remediacion/excepciones.csv`
- Fuentes técnicas: F-05 (families/criterio-ciso/FUENTES.es.md)

La corrida quedó registrada como `2026-10-15-vuln-sla-1`, con 9 hallazgos. Dejé la salida en `corridas/salida-vuln-sla.md` dentro del estado. Al mostrar el reporte resumí las preguntas y quité las columnas vacías de "Monto" y "Responsable" de la primera tabla. El reporte completo del motor está en `vulnerabilidades/2026-10/reporte-vuln-sla.md`.