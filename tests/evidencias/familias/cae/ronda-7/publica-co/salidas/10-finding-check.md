# /criterio-audit-work:finding-check 

Los términos están vigentes. José Francisco Ñáñez ya los había aceptado el 2026-11-24, así que no hizo falta pedirlos de nuevo. El periodo es 2026-11, tomado de la configuración.

# Cada hallazgo y sus elementos · Instituto Departamental de Fomento Sintético · periodo 2026-11

**Entidad:** Instituto Departamental de Fomento Sintético (899999432) · **Fecha de corte:** 2026-11-24 · **Agente:** Justo, versión 1.5.0 · **Comando:** `finding-check`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Un hallazgo no tiene su causa raíz ni la razón por la que no se pudo identificar (normas 14.2 y 14.3) (`finding_element_missing`) | TR-01 · H-01 | `20-trabajos/TR-01_subsidios/PT-03.pdf` |
| 2 | La prioridad no es la que da la metodología para su impacto y su probabilidad (norma 14.3) (`rating_inconsistent`) | TR-01 · H-01: prioridad «Media»; con impacto 4 y probabilidad 4 la metodología da «alta» | `20-trabajos/TR-01_subsidios/PT-03.pdf` |

## El resultado

**Escala de la metodología:** alta desde 15, media desde 8, baja desde 1 (impacto por probabilidad).

| Trabajo | Hallazgo | Prioridad | La de la metodología | Le falta | Papeles |
|---|---|---|---|---|---|
| TR-01 | H-01 | Media | alta | la causa raíz ni la razón por la que no se pudo identificar | PT-03 |
| TR-01 | H-02 | Media | media | — | PT-09 |
| TR-02 | H-03 | Media | media | — | PT-02 |

La prioridad la pone el auditor: aquí solo se dice cuándo no es la que da la metodología.

**Lo que no se pudo procesar:** todo lo que llegó se procesó. **Preguntas que hizo:** ninguna en esta corrida.

**Fuentes:** `20-trabajos/TR-01_subsidios/PT-03.pdf` · Fuentes técnicas: F-01 (families/criterio-cae/FUENTES.es.md)

La corrida quedó registrada como `2026-11-24-finding-check-1`. El texto de arriba está en `corridas/salida-finding-check.md`. Es el reporte del motor, resumido sin cambiar ninguna cifra.