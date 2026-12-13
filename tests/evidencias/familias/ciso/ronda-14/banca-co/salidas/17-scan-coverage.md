# /criterio-vulnerability:scan-coverage 

Los términos ya estaban vigentes (aceptados con la versión 2.5.0), así que no registré ninguna aceptación nueva. El reporte muestra activos sin escaneo reciente, un activo escaneado que el inventario no tiene y cierres que ningún escaneo posterior confirma.

# La cobertura de los escaneos · Banco Cordillera Sintético · periodo 2026-10

**Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Ventana:** 30 días

## Lo que hay que atender

| # | Señal | Qué | Días |
|---|---|---|---|
| 1 | `vuln_closed_without_rescan` | TK-203 · bco-correo-01 · CVE-2099-12005: figura cerrada el 2026-09-25 y el escaneo del 2026-10-10 la sigue encontrando | 20 |
| 2 | `vuln_closed_without_rescan` | TK-202 · bco-backup-01 · CVE-2099-12004: figura cerrada el 2026-10-12 y ningún escaneo posterior incluye el activo | 3 |
| 3 | `asset_not_in_inventory` | bco-prueba-07: el escaneo del 2026-09-20 lo encontró en la red y no está en el inventario | — |
| 4 | `asset_not_scanned` | bco-vpn-01: su último escaneo es del 2026-08-20. Responsable: jefe de infraestructura | 56 |
| 5 | `asset_not_scanned` | bco-ws-finanzas-01: ningún escaneo lo incluye. Responsable: jefe de infraestructura | — |

## El resultado

- **Dentro de la ventana:** siete activos, todos escaneados el 2026-10-10: bco-web-01, bco-app-01, bco-db-01, bco-fw-borde-01, bco-ad-01, bco-correo-01 y bco-backup-01.
- **Fuera de la ventana:** bco-vpn-01 y bco-ws-finanzas-01.
- **Cierres:** TK-201 (bco-app-01, CVE-2099-11002) quedó confirmado por el escaneo del 2026-09-20. TK-202 y TK-203 son los de la tabla de arriba.
- **Publicación:** el reporte no se publica en Rostrum, porque un informe de vulnerabilidades abiertas es un mapa para un atacante (ADR 0023).

## Lo que no se pudo procesar

El motor excluyó tres archivos por ser credenciales, llaves o respaldos, y no los abrió:

- `00-referencia/credenciales-vpn.txt`
- `10-controles/A.8.24_certificados/servidor-web.pem`
- `90-continuidad/respaldo-correo-2026-06-20.zip`

## Archivos

- **Reporte:** `estado-seguridad/901555123-banco-cordillera-sintetico/vulnerabilidades/2026-10/reporte-scan-coverage.md`
- **Salida de la corrida:** `estado-seguridad/901555123-banco-cordillera-sintetico/corridas/salida-scan-coverage.md`
- **Corrida registrada:** `2026-10-15-scan-coverage-1`, con 14 hallazgos.

El motor no hizo preguntas en esta corrida. Usé `--today 2026-10-15` en cada llamada que lo acepta.