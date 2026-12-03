# /criterio-vulnerability:scan-coverage 

Los términos (versión 1.6) están vigentes. Los tres activos del inventario están dentro de la ventana de 90 días y el único cierre revisado no reaparece. Falta el catálogo KEV en `50-escaneos/`.

# La cobertura de los escaneos · Banco de Costa Rica (sintetizado) · periodo 2026-10

**Entidad:** Banco de Costa Rica (sintetizado) (9300000003) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.1.0 · **Comando:** `scan-coverage`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

**Ventana:** 90 días.

| Activo | Criticidad | Último escaneo | En la ventana |
|---|---|---|---|
| ACT-301 | Crítica | 2026-09-30 | sí |
| ACT-302 | Crítica | 2026-09-30 | sí |
| ACT-303 | Alta | 2026-09-30 | sí |

**Escaneados y fuera del inventario:** api-gw-01.costa-rica.bank.local, core-db-01.costa-rica.bank.local, rep-srv-01.costa-rica.bank.local.

| Ticket | Activo | Vulnerabilidad | Cerrada | Escaneo posterior | La sigue encontrando |
|---|---|---|---|---|---|
| CHG-3003 | ACT-303 | CVE-2025-30112 | 2026-08-25 | 2026-09-30 | no |

Se publica en Rostrum porque la configuración lo dice.

## Lo que no se pudo procesar

- `50-escaneos/`: no está el catálogo KEV de CISA (known_exploited_vulnerabilities.csv): sin él no se revisa lo explotado

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- Sin documentos citados.

La corrida quedó registrada dos veces (`2026-10-15-scan-coverage-1` y `-2`). La primera tenía el error de "un activo" en mi nota, y la segunda lo corrige. La que vale es la `-2`. No registré aceptación de términos, porque ya estaban vigentes. Tampoco publiqué nada en Rostrum por mi cuenta.