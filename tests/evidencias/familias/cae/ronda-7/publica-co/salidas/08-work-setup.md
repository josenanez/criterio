# /criterio-audit-work:work-setup auditoria/899999432-instituto-departamental-de-fomento-sintetico

Soy Justo. Pongo cada hallazgo al lado de su criterio y de su papel, y cada informe al lado de sus papeles; no cambio prioridades ni firmo informes.

Justo quedó instalado para el Instituto Departamental de Fomento Sintético. Los términos están aceptados y salió el primer reporte: hay dos cosas que atender, las dos en el hallazgo H-01.

**Carpeta:** solo había una candidata y la tomé: `auditoria/899999432-instituto-departamental-de-fomento-sintetico` (tiene 00-referencia/, 10-plan/, 20-trabajos/ y 30-seguimiento/).

**Lo que respondí con los documentos** (es una sesión de prueba sin nadie que responda):
- **Entidad:** Instituto Departamental de Fomento Sintético, NIT 899999432, Colombia, en pesos colombianos (COP).
- **Periodo:** 2026-11.
- **Escala de prioridad:** Alta desde 15, Media desde 8 y Baja desde 1, multiplicando impacto por probabilidad. Sale de la metodología, sección «Escala de prioridad de los hallazgos».
- **Quién aprueba el plan:** el comité institucional de coordinación de control interno, según el estatuto.
- **Quién aprueba el programa y los papeles:** la metodología no lo dice. En los documentos de aprobación firma la jefa de auditoría.
- **Rostrum:** lo que encuentro no se publica ahí.
- **Dónde guardo lo que encuentro:** `estado-auditoria/899999432-instituto-departamental-de-fomento-sintetico`.
- **Marca de la carpeta:** no dejé `_CRITERIO_AUDITORIA.txt`, porque nadie dijo que sí.
- **Términos 1.6:** los mostré tal cual y José Francisco Ñáñez los aceptó el 2026-11-24. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-audit-work-1.5.0-2026-11-24.md` y en el `.pdf` del mismo nombre.

**Un archivo fuera de lugar:** `30-seguimiento/informe_contraloria_2026.pdf` iría en `20-trabajos/`. Es solo una sugerencia; no moví nada.

Procesé los 15 documentos de 20-trabajos/ y llevé a la ficha 2 trabajos con sus 3 hallazgos.

# Cada hallazgo y sus elementos · Instituto Departamental de Fomento Sintético · periodo 2026-11

**Entidad:** Instituto Departamental de Fomento Sintético (899999432) · **Fecha de corte:** 2026-11-24 · **Procesado:** 2026-11-24 · **Agente:** Justo, versión 1.5.0 · **Comando:** `finding-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un hallazgo no tiene su criterio, su condición, su efecto o su prioridad, o no tiene su causa raíz ni la razón por la que no se pudo identificar (normas 14.2 y 14.3) (`finding_element_missing`) | TR-01 · H-01: le falta la causa raíz ni la razón por la que no se pudo identificar (normas 14.2 y 14.3) | — | — | — | `20-trabajos/TR-01_subsidios/PT-03.pdf` |
| 2 | La prioridad de un hallazgo no es la que da la metodología para su impacto y su probabilidad (norma 14.3) (`rating_inconsistent`) | TR-01 · H-01: prioridad «Media»; con impacto 4 y probabilidad 4 la metodología da «alta» (norma 14.3) | — | — | — | `20-trabajos/TR-01_subsidios/PT-03.pdf` |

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

- `20-trabajos/TR-01_subsidios/PT-03.pdf`
- Fuentes técnicas: F-01 (families/criterio-cae/FUENTES.es.md)

El cálculo encontró 8 señales en total. Las que este reporte no muestra salen con otros tres comandos:
- `/criterio-audit-work:report-check` compara el informe con los papeles.
- `/criterio-audit-work:workpaper-check` revisa el programa, los papeles y su revisión.
- `/criterio-audit-work:objectivity-check` revisa a los auditores asignados frente a lo que tuvieron a su cargo.

**Cuándo vuelvo:** sin reloj, porque nadie dijo que sí a la tarea programada. Se corre a mano con `/criterio-audit-work:work-wake`.

La configuración quedó en `.criterio/trabajos/899999432/config.json` y la corrida quedó registrada como `2026-11-24-work-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.