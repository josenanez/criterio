# /criterio-audit-work:finding-check 

Los términos (versión 1.6) ya estaban vigentes con aceptación registrada, así que no hubo que mostrarlos ni registrar la aceptación de nuevo. Con la fecha de prueba 2026-11-24, `finding-check` encontró dos señales sobre el mismo hallazgo.

## Cada hallazgo y sus elementos · Generadora Hidroeléctrica de Chiriquí Sintética · periodo 2026-11

**Escala de la metodología:** alta desde 15, media desde 8, baja desde 1 (impacto por probabilidad).

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | `finding_element_missing` | TR-01 · H-01: le falta la causa raíz o la razón por la que no se pudo identificar (normas 14.2 y 14.3) | `20-trabajos/TR-01_inventarios-de-la-central/PT-03.pdf` |
| 2 | `rating_inconsistent` | TR-01 · H-01: prioridad «Media»; con impacto 4 y probabilidad 4 la metodología da «alta» (norma 14.3) | `20-trabajos/TR-01_inventarios-de-la-central/PT-03.pdf` |

| Trabajo | Hallazgo | Prioridad | La de la metodología | Le falta | Papeles |
|---|---|---|---|---|---|
| TR-01 | H-01 | Media | alta | la causa raíz o la razón por la que no se pudo identificar | PT-03 |
| TR-01 | H-02 | Media | media | — | PT-09 |
| TR-02 | H-03 | Media | media | — | PT-02 |

La prioridad la pone el auditor. Aquí solo se dice cuándo no coincide con la que da la metodología. Todo lo que llegó se procesó y no hubo preguntas.

La corrida quedó registrada como `2026-11-24-finding-check-1`. La salida completa está en `estado-auditoria/155756789-2-2016-generadora-hidroelectrica-de-chiriqui-sintetica/corridas/salida-finding-check.md`.

**Una corrección al reporte.** El motor escribió «la causa raíz ni la razón…» en la señal 1 y en la tabla. Es una errata de redacción del motor. Escribí aquí «o» y dejé el archivo guardado con el texto del motor, tal cual salió.