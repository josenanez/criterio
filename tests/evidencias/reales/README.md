<!-- generado por scripts/paquetes_reales.py desde tests/evidencias/reales/resumen.json; no se edita a mano -->
# Paquetes reales

[English](README.en.md)

Cada empresa que apoya las pruebas genera, desde sus sistemas, las exportaciones que pide la solicitud de su familia, anonimizadas por ella misma, y declara las situaciones que contienen: qué señal, en qué archivo y fila. Criterio procesa el paquete con todos los comandos de la familia y su resultado se compara con esa declaración. Aquí está solo el resumen; los archivos de la empresa y lo que el agente escribió sobre ellos no se publican, y ninguna empresa se nombra.

Fuente de todas las cifras: [resumen.json](resumen.json), que sale de la calificación de cada corrida contra la declaración de su empresa.

## Por familia

| Familia | Paquetes | Países | Industrias | Encontradas | Fuera de la declaración | Tokens |
|---|---:|---:|---:|---:|---:|---:|
| CDO | 10 | 10 | 8 | 460 de 460 | 10 | 58,67 M |
| CISO | 8 | 8 | 7 | 539 de 560 | 701 | 79,85 M |
| CMO | 13 | 13 | 9 | 390 de 390 | 40 | 69,77 M |
| **Total** | **31** | **13** | **13** | **1.389 de 1.410** | **751** | **208,29 M** |

## Por paquete

| Paquete | País | Industria | Encontradas | No encontradas | Fuera de la declaración | Tokens |
|---|---|---|---:|---|---:|---:|
| CDO-AR-03 | Argentina | energía | 46 de 46 | — | 1 | 6,05 M |
| CDO-CA-02 | Canadá | minería | 46 de 46 | — | 1 | 6,09 M |
| CDO-CR-05 | Costa Rica | cooperativas | 46 de 46 | — | 1 | 6,19 M |
| CDO-EC-08 | Ecuador | retail | 46 de 46 | — | 1 | 6,12 M |
| CDO-GT-04 | Guatemala | tecnología | 46 de 46 | — | 1 | 6,11 M |
| CDO-HN-06 | Honduras | seguros | 46 de 46 | — | 1 | 5,80 M |
| CDO-MX-10 | México | minería | 46 de 46 | — | 1 | 5,80 M |
| CDO-PE-09 | Perú | manufactura | 46 de 46 | — | 1 | 6,17 M |
| CDO-PY-07 | Paraguay | sector público | 46 de 46 | — | 1 | 5,16 M |
| CDO-US-01 | Estados Unidos | manufactura | 46 de 46 | — | 1 | 5,18 M |
| CISO-AR-04 | Argentina | cooperativas | 67 de 70 | `extortion_deadline_without_decision` (1), `intrusion_dwell_over_threshold` (2) | 86 | 9,70 M |
| CISO-CA-01 | Canadá | cooperativas | 70 de 70 | — | 87 | 11,49 M |
| CISO-CR-05 | Costa Rica | seguros | 67 de 70 | `extortion_deadline_without_decision` (1), `intrusion_dwell_over_threshold` (2) | 86 | 9,50 M |
| CISO-EC-02 | Ecuador | manufactura | 67 de 70 | `extortion_deadline_without_decision` (1), `intrusion_dwell_over_threshold` (2) | 94 | 9,53 M |
| CISO-HN-06 | Honduras | sector público | 67 de 70 | `extortion_deadline_without_decision` (1), `intrusion_dwell_over_threshold` (2) | 86 | 8,73 M |
| CISO-MX-03 | México | servicios | 67 de 70 | `extortion_deadline_without_decision` (1), `intrusion_dwell_over_threshold` (2) | 86 | 8,96 M |
| CISO-PY-07 | Paraguay | retail | 67 de 70 | `extortion_deadline_without_decision` (1), `intrusion_dwell_over_threshold` (2) | 86 | 9,77 M |
| CISO-US-01 | Estados Unidos | banca | 67 de 70 | `extortion_deadline_without_decision` (1), `intrusion_dwell_over_threshold` (2) | 90 | 12,17 M |
| CMO-AR-03 | Argentina | construcción | 30 de 30 | — | 2 | 5,35 M |
| CMO-BR-12 | Brasil | construcción | 30 de 30 | — | 2 | 5,38 M |
| CMO-CA-02 | Canadá | energía | 30 de 30 | — | 2 | 5,24 M |
| CMO-CL-10 | Chile | manufactura | 30 de 30 | — | 2 | 5,26 M |
| CMO-CR-05 | Costa Rica | tecnología | 30 de 30 | — | 2 | 5,36 M |
| CMO-EC-08 | Ecuador | cooperativas | 30 de 30 | — | 1 | 5,22 M |
| CMO-GT-04 | Guatemala | logística | 30 de 30 | — | 3 | 5,36 M |
| CMO-HN-06 | Honduras | salud | 30 de 30 | — | 2 | 5,20 M |
| CMO-MX-11 | México | energía | 30 de 30 | — | 3 | 5,30 M |
| CMO-PA-13 | Panamá | logística | 30 de 30 | — | 3 | 5,18 M |
| CMO-PE-09 | Perú | seguros | 30 de 30 | — | 3 | 5,65 M |
| CMO-PY-07 | Paraguay | servicios | 30 de 30 | — | 3 | 5,75 M |
| CMO-US-01 | Estados Unidos | cooperativas | 30 de 30 | — | 12 | 5,52 M |

## Lo declarado que no salió, y por qué

| Familia | Señal | Situaciones | Causa |
|---|---|---:|---|
| CISO | `extortion_deadline_without_decision` | 7 | la política de la empresa no fija el umbral; Criterio usó su valor por defecto y la situación queda por debajo |
| CISO | `intrusion_dwell_over_threshold` | 14 | la política de la empresa no fija el umbral; Criterio usó su valor por defecto y la situación queda por debajo |

## Lo que salió fuera de la declaración

Cada hallazgo cita su archivo y su fila, y vuelve a su empresa para que confirme si es real: la declaración se hace a mano y no siempre recoge todo lo que traen los datos.

| Familia | Señal | Hallazgos | Paquetes |
|---|---|---:|---:|
| CDO | `term_not_in_glossary` | 10 | 10 |
| CISO | `backup_gap_over_rpo` | 217 | 8 |
| CISO | `access_review_overdue` | 205 | 8 |
| CISO | `restore_test_overdue` | 193 | 8 |
| CISO | `vuln_past_sla` | 64 | 8 |
| CISO | `kev_past_due` | 16 | 8 |
| CISO | `control_evidence_stale` | 4 | 1 |
| CISO | `control_without_evidence` | 1 | 1 |
| CISO | `third_party_assessment_overdue` | 1 | 1 |
| CMO | `claim_without_substantiation` | 40 | 13 |
