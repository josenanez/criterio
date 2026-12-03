# /criterio-vulnerability:scan-coverage 

Términos vigentes (versión 1.6, aceptada con la instalación 2.1.0). El reporte se escribió con la fecha de prueba 2026-10-15.

# La cobertura de los escaneos · Banco de Guatemala (sintetizado) · periodo 2026-10

**Entidad:** Banco de Guatemala (sintetizado) (9200000002) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.1.0 · **Comando:** `scan-coverage`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

**Ventana:** 90 días.

| Activo | Criticidad | Último escaneo | En la ventana |
|---|---|---|---|
| ACT-201 | Crítica | 2026-09-30 | sí |
| ACT-202 | Crítica | 2026-09-30 | sí |
| ACT-203 | Alta | 2026-09-30 | sí |

**Escaneados y fuera del inventario:** api-gw-01.guatemala.bank.local, core-db-01.guatemala.bank.local, rep-srv-01.guatemala.bank.local.

| Ticket | Activo | Vulnerabilidad | Cerrada | Escaneo posterior | La sigue encontrando |
|---|---|---|---|---|---|
| CHG-2003 | ACT-203 | CVE-2025-30112 | 2026-08-25 | 2026-09-30 | no |

Se publica en Rostrum porque la configuración lo dice.

## Lo que no se pudo procesar

- `50-escaneos/`: no está el catálogo KEV de CISA (known_exploited_vulnerabilities.csv): sin él no se revisa lo explotado

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- Sin documentos citados.

La corrida quedó registrada como `2026-10-15-scan-coverage-1`.

Hay dos puntos sobre el estado de las cosas:
- **Los términos no se registraron en esta sesión.** El motor ya los marcaba como vigentes, así que no los mostré para aceptarlos y no registré la aceptación a nombre de José Francisco Ñáñez.
- **La salida del comando dice que se publica en Rostrum** porque la configuración lo indica. No publiqué nada por mi cuenta.