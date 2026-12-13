# /criterio-vulnerability:vuln-scan 

Términos vigentes (aceptados por José Francisco Ñáñez, 2026-10-15). No hubo preguntas. La exportación `escaneo-2026-10-10.csv` se reconoció sin columnas nuevas, así que no registré ninguna en `scanner.columns`.

El reporte completo (14 señales) está en `estado-seguridad/901555123-banco-cordillera-sintetico/vulnerabilidades/2026-10/reporte-vuln-scan.md`. La salida que te mostré está en `corridas/salida-vuln-scan.md` de esa misma carpeta de estado. La corrida quedó registrada como `2026-10-15-vuln-scan-1`.

# Qué cambió en las vulnerabilidades · Banco Cordillera (sintético) · periodo 2026-10

**Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo 2.5.0

**Lo que hay que atender:**

| # | Señal | Qué | Días |
|---|---|---|---|
| 1 | Fin de soporte (`asset_end_of_life`) | bco-correo-01: Correo Sintético 2016 CU23 sin soporte desde el 2025-10-14 | 366 |
| 2 | Pasó el plazo (`vuln_past_sla`) | bco-db-01 · CVE-2099-12003: media, abierta desde el 2026-06-01 (136 días); la política da 60 | 76 |
| 3 | Prueba de penetración vencida (`pentest_finding_past_sla`) | PT-01 (alta): el plazo venció el 2026-08-31 | 45 |
| 4 | Pasó el plazo (`vuln_past_sla`) | bco-web-01 · CVE-2099-12001: crítica, abierta desde el 2026-08-20 (56 días); la política da 15 | 41 |
| 5 | KEV vencida (`kev_past_due`) | bco-fw-borde-01 · CVE-2099-12002: corrección al 2026-10-01, el escaneo del 2026-10-10 la sigue encontrando; uso conocido en ransomware | 14 |
| 6 | Pasó el plazo (`vuln_past_sla`) | bco-ad-01 · CVE-2099-12006: crítica, abierta desde el 2026-09-20 (25 días); la política da 15 | 10 |
| 7 | KEV mitigada sin evidencia (`kev_mitigated_without_evidence`) | bco-fw-borde-01 · CVE-2099-12002 | — |
| 8 | Cerrada sin reescaneo (`vuln_closed_without_rescan`) | TK-203 · bco-correo-01 · CVE-2099-12005: cerrada el 2026-09-25, el escaneo del 2026-10-10 la sigue encontrando | 20 |
| 9 | Excepción vencida (`vuln_exception_expired`) | CVE-2099-12003 en bco-db-01: la excepción venció el 2026-09-30 | 15 |
| 10 | Cerrada sin reescaneo (`vuln_closed_without_rescan`) | TK-202 · bco-backup-01 · CVE-2099-12004: cerrada el 2026-10-12, ningún escaneo posterior incluye el activo | 3 |
| 11 | Activo fuera del inventario (`asset_not_in_inventory`) | bco-prueba-07, encontrado en el escaneo del 2026-09-20 | — |
| 12 | Cierre sin nueva prueba (`pentest_closed_without_retest`) | PT-02 | — |
| 13 | Activo sin escanear (`asset_not_scanned`) | bco-vpn-01: último escaneo el 2026-08-20; la ventana es de 30 días | 56 |
| 14 | Activo sin escanear (`asset_not_scanned`) | bco-ws-finanzas-01: ningún escaneo lo incluye | — |

**Resultado:**
- Escaneos procesados:
  - 2026-08-20: 8 activos, 4 hallazgos.
  - 2026-09-20: 8 activos, 7 hallazgos.
  - 2026-10-10: 8 activos, 9 hallazgos.
- Abiertas en el último escaneo de cada activo: 9.
- Catálogo KEV: 3 entradas.
- Excluidos por omisión, sin abrirse: `credenciales-vpn.txt`, `servidor-web.pem` y `respaldo-correo-2026-06-20.zip`.
- No se publica en Rostrum, porque `vulnerability.publish` es `false`.

Las citas por fila y la lista de fuentes están en el reporte completo.