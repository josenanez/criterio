# /criterio-vulnerability:scan-coverage 

Cobertura de los escaneos de Cooperativa Control Sintética, calculada por el motor.

# La cobertura de los escaneos · Cooperativa Control Sintética · periodo 2026-10

**Entidad:** Cooperativa Control Sintética (900777888) · **Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.5.0 · **Comando:** `scan-coverage`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

**Ventana:** 30 días.

| Activo | Criticidad | Último escaneo | En la ventana |
|---|---|---|---|
| ctl-web-01 | alta | 2026-10-10 | sí |
| ctl-app-01 | media | 2026-10-10 | sí |
| ctl-db-01 | alta | 2026-10-10 | sí |
| ctl-fw-borde-01 | alta | 2026-10-10 | sí |
| ctl-vpn-01 | media | 2026-10-10 | sí |
| ctl-ad-01 | alta | 2026-10-10 | sí |
| ctl-correo-01 | media | 2026-10-10 | sí |
| ctl-backup-01 | media | 2026-10-10 | sí |
| ctl-ws-finanzas-01 | media | 2026-09-20 | sí |

| Ticket | Activo | Vulnerabilidad | Cerrada | Escaneo posterior | La sigue encontrando |
|---|---|---|---|---|---|
| TK-201 | ctl-app-01 | CVE-2099-11002 | 2026-09-01 | 2026-09-20 | no |

No se publica en Rostrum: un informe de vulnerabilidades abiertas es un mapa para un atacante (ADR 0023).

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- Sin documentos citados.

---
Dos aclaraciones sobre la corrida:
- Los términos ya estaban vigentes (versión 1.6, aceptados con el agente 2.5.0). No registré ninguna aceptación nueva.
- La corrida quedó registrada como `2026-10-15-scan-coverage-1`, con 0 hallazgos.