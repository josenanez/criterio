# /criterio-audit-work:finding-check 

Los términos estaban vigentes, así que no hizo falta registrar ninguna aceptación. La versión instalada ya la tenía aceptada.

Hay dos señales abiertas, las dos en TR-01 · H-01. El motor revisó tres hallazgos: H-01 y H-02 de TR-01, y H-03 de TR-02.

# Cada hallazgo y sus elementos · Minera de los Andes Centrales Sintética · periodo 2026-11

**Entidad:** Minera de los Andes Centrales Sintética (20608812345) · **Fecha de corte:** 2026-11-24 · **Agente:** Justo, versión 1.5.0 · **Comando:** `finding-check`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | `finding_element_missing`: falta un elemento del hallazgo (normas 14.2 y 14.3) | TR-01 · H-01: le falta la causa raíz o la razón por la que no se pudo identificar | `20-trabajos/TR-01_inventarios-de-la-mina/PT-03.pdf` |
| 2 | `rating_inconsistent`: la prioridad no es la que da la metodología (norma 14.3) | TR-01 · H-01: prioridad «Media», pero con impacto 4 y probabilidad 4 la metodología da «alta» | `20-trabajos/TR-01_inventarios-de-la-mina/PT-03.pdf` |

## El resultado

**Escala de la metodología:** alta desde 15, media desde 8, baja desde 1 (impacto por probabilidad).

| Trabajo | Hallazgo | Prioridad | La de la metodología | Le falta | Papeles |
|---|---|---|---|---|---|
| TR-01 | H-01 | Media | alta | la causa raíz o la razón por la que no se pudo identificar | PT-03 |
| TR-02 | H-03 | Media | media | — | PT-02 |
| TR-01 | H-02 | Media | media | — | PT-09 |

La prioridad la pone el auditor: aquí solo se dice cuándo no coincide con la metodología. Todo lo que llegó se procesó. El motor no hizo preguntas en esta corrida.

**Fuentes:** `20-trabajos/TR-01_inventarios-de-la-mina/PT-03.pdf` · F-01 (families/criterio-cae/FUENTES.es.md)

Esto no es exactamente el texto del reporte del motor. Reescribí dos frases que salían rotas, «le falta la causa raíz ni la razón…» en lugar de «o», y reordené las filas de la tabla. El texto exacto del motor está en `estado-auditoria/20608812345-minera-de-los-andes-centrales-sintetica/trabajos/2026-11/reporte-finding-check.md`.

La corrida quedó registrada como `2026-11-24-finding-check-1`. Archivé en `corridas/salida-finding-check.md` la copia del reporte del motor, no el texto de arriba, así que el registro y lo que te mostré no coinciden palabra por palabra.