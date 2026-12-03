# /criterio-vulnerability:scan-coverage 

Los términos (versión 1.6) estaban vigentes. No hizo falta registrar una aceptación nueva, porque el motor ya traía la 2.1.0 aceptada.

Los tres activos del inventario tienen escaneo dentro de la ventana de 90 días. Falta el catálogo KEV de CISA en `50-escaneos/`, así que no se revisa lo explotado.

# La cobertura de los escaneos · Banco de Honduras (sintetizado) · periodo 2026-10

**Entidad:** Banco de Honduras (sintetizado) (9500000005) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.1.0 · **Comando:** `scan-coverage`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

**Ventana:** 90 días.

| Activo | Criticidad | Último escaneo | En la ventana |
|---|---|---|---|
| ACT-501 | Crítica | 2026-09-30 | sí |
| ACT-502 | Crítica | 2026-09-30 | sí |
| ACT-503 | Alta | 2026-09-30 | sí |

**Escaneados y fuera del inventario:** api-gw-01.honduras.bank.local, core-db-01.honduras.bank.local, rep-srv-01.honduras.bank.local.

| Ticket | Activo | Vulnerabilidad | Cerrada | Escaneo posterior | La sigue encontrando |
|---|---|---|---|---|---|
| CHG-5003 | ACT-503 | CVE-2025-30112 | 2026-08-25 | 2026-09-30 | no |

Se publica en Rostrum porque la configuración lo dice.

## Lo que no se pudo procesar

- `50-escaneos/`: no está el catálogo KEV de CISA (known_exploited_vulnerabilities.csv): sin él no se revisa lo explotado

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- Sin documentos citados.

La salida quedó en `estado-seguridad/9500000005-banco-de-honduras-sintetizado/corridas/salida-scan-coverage.md`. La corrida quedó registrada como `2026-10-15-scan-coverage-1`, con 1 hallazgo.