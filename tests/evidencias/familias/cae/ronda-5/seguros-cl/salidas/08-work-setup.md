# /criterio-audit-work:work-setup auditoria/96834567-2-seguros-cordillera-del-sur-sinteticos

Justo quedó listo para Seguros Cordillera del Sur Sintéticos. La configuración está en `.criterio/trabajos/96834567-2/config.json`, y el comprobante de los términos que aceptaste quedó en `.criterio/terminos/aceptacion-criterio-audit-work-1.2.0-2026-11-24.md` y `.pdf`. Procesé los 15 documentos de `20-trabajos/` y llevé TR-01 y TR-02 a la ficha `trabajos/2026-11/ficha.json`. El motor encontró 8 señales en el periodo: este reporte muestra las 2 de los hallazgos, y las otras salen en `workpaper-check`, `report-check` y `objectivity-check`.

# Cada hallazgo y sus elementos · Seguros Cordillera del Sur Sintéticos · periodo 2026-11

**Entidad:** Seguros Cordillera del Sur Sintéticos (96834567-2) · **Fecha de corte:** 2026-11-24 · **Procesado:** 2026-11-24 · **Agente:** Justo, versión 1.2.0 · **Comando:** `finding-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un hallazgo no tiene su criterio, su condición, su efecto o su prioridad, o no tiene su causa raíz ni la razón por la que no se pudo identificar (normas 14.2 y 14.3) (`finding_element_missing`) | TR-01 · H-01: le falta la causa raíz ni la razón por la que no se pudo identificar (normas 14.2 y 14.3) | — | — | — | `20-trabajos/TR-01_credito-comercial/PT-03.pdf` |
| 2 | La prioridad de un hallazgo no es la que da la metodología para su impacto y su probabilidad (norma 14.3) (`rating_inconsistent`) | TR-01 · H-01: prioridad «Media»; con impacto 4 y probabilidad 4 la metodología da «alta» (norma 14.3) | — | — | — | `20-trabajos/TR-01_credito-comercial/PT-03.pdf` |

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

- `20-trabajos/TR-01_credito-comercial/PT-03.pdf`
- Fuentes técnicas: F-01 (families/criterio-cae/FUENTES.es.md)

---

**El reloj:** para dejarlo programado hace falta un sí explícito, y en esta sesión de prueba nadie responde. No hay documento del que sacar esa respuesta, así que no creé ninguna tarea. Para correrlo a mano: `/criterio-audit-work:work-wake`.

**Cuándo vuelvo:** sin reloj.

La corrida quedó registrada como `2026-11-24-work-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.