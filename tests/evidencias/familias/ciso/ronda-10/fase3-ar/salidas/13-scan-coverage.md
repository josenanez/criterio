# /criterio-vulnerability:scan-coverage 

Los términos vigentes (versión 1.6) ya estaban aceptados; no hizo falta pedir nada más. Faltó el catálogo KEV en `50-escaneos/`, y eso se dice abajo.

# La cobertura de los escaneos · Banco de Argentina (sintetizado) · periodo 2026-10

**Entidad:** Banco de Argentina (sintetizado) (9100000001) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.2.0 · **Comando:** `scan-coverage`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

**Ventana:** 92 días.

| Activo | Criticidad | Último escaneo | En la ventana |
|---|---|---|---|
| ACT-101 | Crítica | 2026-09-30 | sí |
| ACT-102 | Crítica | 2026-09-30 | sí |
| ACT-103 | Alta | 2026-09-30 | sí |

**Escaneados y fuera del inventario:** api-gw-01.argentina.bank.local, core-db-01.argentina.bank.local, rep-srv-01.argentina.bank.local.

| Ticket | Activo | Vulnerabilidad | Cerrada | Escaneo posterior | La sigue encontrando |
|---|---|---|---|---|---|
| CHG-1003 | ACT-103 | CVE-2025-30112 | 2026-08-25 | 2026-09-30 | no |

Se publica en Rostrum porque la configuración lo dice.

## Lo que no se pudo procesar

- `50-escaneos/`: no está el catálogo KEV de CISA (known_exploited_vulnerabilities.csv): sin él no se revisa lo explotado

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- Sin documentos citados.

La corrida quedó registrada como `2026-10-15-scan-coverage-1`.