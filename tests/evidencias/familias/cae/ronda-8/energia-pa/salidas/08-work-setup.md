# /criterio-audit-work:work-setup auditoria/155756789-2-2016-generadora-hidroelectrica-de-chiriqui-sintetica

Justo quedó configurado para la Generadora Hidroeléctrica de Chiriquí Sintética (RUC 155756789-2-2016), y ya corrió la primera revisión de hallazgos del periodo 2026-11.

- **Configuración:** quedó en `.criterio/trabajos/155756789-2-2016/config.json`. Tomé la escala de prioridad de la metodología: alta desde 15, media desde 8 y baja desde 1, multiplicando impacto por probabilidad. El estatuto y la metodología no dicen quién aprueba el programa y los papeles, así que eso lo tomo del documento de aprobación de cada trabajo.
- **Términos:** quedan aceptados por José Francisco Ñáñez el 2026-11-24. El comprobante está en `.criterio/terminos/aceptacion-criterio-audit-work-1.5.0-2026-11-24.md` y en `.pdf`.
- **Ficha:** ya tiene 2 trabajos (TR-01 y TR-02) y 3 hallazgos.

Crucé los 3 hallazgos con la escala de la metodología. A H-01 le falta la causa, y su prioridad no es la que da la metodología. Las otras señales del periodo salen en `/criterio-audit-work:workpaper-check`, `/criterio-audit-work:report-check` y `/criterio-audit-work:objectivity-check`.

# Cada hallazgo y sus elementos · Generadora Hidroeléctrica de Chiriquí Sintética · periodo 2026-11

**Entidad:** Generadora Hidroeléctrica de Chiriquí Sintética (155756789-2-2016) · **Fecha de corte:** 2026-11-24 · **Procesado:** 2026-11-24 · **Agente:** Justo, versión 1.5.0 · **Comando:** `finding-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un hallazgo no tiene su criterio, su condición, su efecto o su prioridad, o no tiene su causa raíz ni la razón por la que no se pudo identificar (normas 14.2 y 14.3) (`finding_element_missing`) | TR-01 · H-01: le falta la causa raíz ni la razón por la que no se pudo identificar (normas 14.2 y 14.3) | — | — | — | `20-trabajos/TR-01_inventarios-de-la-central/PT-03.pdf` |
| 2 | La prioridad de un hallazgo no es la que da la metodología para su impacto y su probabilidad (norma 14.3) (`rating_inconsistent`) | TR-01 · H-01: prioridad «Media»; con impacto 4 y probabilidad 4 la metodología da «alta» (norma 14.3) | — | — | — | `20-trabajos/TR-01_inventarios-de-la-central/PT-03.pdf` |

## El resultado

**Escala de la metodología:** alta desde 15, media desde 8, baja desde 1 (impacto por probabilidad).

| Trabajo | Hallazgo | Prioridad | La de la metodología | Le falta | Papeles |
|---|---|---|---|---|---|
| TR-01 | H-01 | Media | alta | la causa raíz ni la razón por la que no se pudo identificar | PT-03 |
| TR-01 | H-02 | Media | media | — | PT-09 |
| TR-02 | H-03 | Media | media | — | PT-02 |

La prioridad la pone el auditor: aquí se dice cuándo no es la que da la metodología.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-trabajos/TR-01_inventarios-de-la-central/PT-03.pdf`
- Fuentes técnicas: F-01 (families/criterio-cae/FUENTES.es.md)

---

**Revisión diaria:** no creé la tarea programada de los días hábiles a las 7:00, porque en esta prueba nadie dio un sí explícito. Para correrla a mano: `/criterio-audit-work:work-wake`.

**Cuándo vuelvo:** sin reloj.

La corrida quedó registrada como `2026-11-24-work-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.