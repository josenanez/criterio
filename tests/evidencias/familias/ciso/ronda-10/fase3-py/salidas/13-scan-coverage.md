# /criterio-vulnerability:scan-coverage 

Cobertura de los escaneos del periodo 2026-10: los tres activos del inventario están escaneados dentro de la ventana, y falta el catálogo KEV.

# La cobertura de los escaneos · Banco de Paraguay (sintetizado) · periodo 2026-10

**Entidad:** Banco de Paraguay (sintetizado) (9400000004) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.1.0 · **Comando:** `scan-coverage`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

**Ventana:** 92 días.

| Activo | Criticidad | Último escaneo | En la ventana |
|---|---|---|---|
| ACT-401 | Crítica | 2026-09-30 | sí |
| ACT-402 | Crítica | 2026-09-30 | sí |
| ACT-403 | Alta | 2026-09-30 | sí |

**Escaneados y fuera del inventario:** api-gw-01.paraguay.bank.local, core-db-01.paraguay.bank.local, rep-srv-01.paraguay.bank.local.

| Ticket | Activo | Vulnerabilidad | Cerrada | Escaneo posterior | La sigue encontrando |
|---|---|---|---|---|---|
| CHG-4003 | ACT-403 | CVE-2025-30112 | 2026-08-25 | 2026-09-30 | no |

Se publica en Rostrum porque la configuración lo dice.

## Lo que no se pudo procesar

- `50-escaneos/`: no está el catálogo KEV de CISA (known_exploited_vulnerabilities.csv): sin él no se revisa lo explotado

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- Sin documentos citados.

---

La corrida quedó registrada como `2026-10-15-scan-coverage-1`, con un hallazgo. El texto de arriba se guardó entero en `corridas/salida-scan-coverage.md`. Los términos estaban vigentes (versión 1.6, aceptada con la 2.1.0 del plugin), así que no hizo falta registrar la aceptación. Pasé `--today 2026-10-15` en todas las llamadas del motor que lo aceptan.

Dos cosas que conviene saber:
- Tres equipos aparecen escaneados pero no están en el inventario (`api-gw-01`, `core-db-01` y `rep-srv-01`). El reporte los lista sin más, y no pude saber si son los mismos activos ACT-401 a ACT-403 con otro nombre.
- No publiqué nada en Rostrum. El reporte dice que la configuración lo permite, pero no tengo una herramienta para hacerlo desde esta sesión.