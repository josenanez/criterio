# /criterio-audit-work:work-setup auditoria/MPB160512QR8-manufacturas-del-pacifico-sinteticas

Soy Justo. Pongo cada hallazgo al lado de su criterio y de su papel, y cada informe al lado de sus papeles; no cambio prioridades ni firmo informes.

**Carpeta:** encontré una sola, `auditoria/MPB160512QR8-manufacturas-del-pacifico-sinteticas`, con 00-referencia/, 10-plan/, 20-trabajos/ y 30-seguimiento/, y trabajé sobre ella. Tiene 27 documentos; ninguno está fuera de lugar ni es ilegible.

Nadie respondía en esta sesión, así que tomé como respuesta lo que ya había dejado el setup de Prudencia:

- **Entidad:** Manufacturas del Pacífico Sintéticas · MPB160512QR8 · MX · MXN.
- **Periodo:** 2026-11.
- **Escala de prioridad:** Alta desde 15, Media desde 8 y Baja desde 1. Cada nivel sale del impacto por la probabilidad, cada uno de 1 a 5. La fuente es `00-referencia/metodologia-de-auditoria.pdf`, p. 1, «Escala de prioridad de los hallazgos».
- **Quién aprueba el programa y los papeles:** la jefa de auditoría, según `aprobacion-del-programa.pdf` y el índice de papeles de cada trabajo. El plan lo aprueba el comité de auditoría (`estatuto-de-auditoria.pdf`, p. 1).
- **Publicar en Rostrum:** no (decisión 0014).
- **Dónde guardo lo que encuentro:** `estado-auditoria/MPB160512QR8-manufacturas-del-pacifico-sinteticas`.
- **Términos:**

  > Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

  José Francisco Ñáñez los aceptó el 2026-11-24. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-audit-work-1.3.0-2026-11-24.md` y en el `.pdf` del mismo nombre.
- **Marca `_CRITERIO_AUDITORIA.txt`:** no la dejé, porque nadie dio un sí explícito.

La configuración quedó en `.criterio/trabajos/MPB160512QR8/config.json`. Procesé los 15 documentos de `20-trabajos/` y llevé a la ficha 2 trabajos con 3 hallazgos.

El motor registró 8 señales en el periodo. Este reporte muestra solo las 2 que tocan a los hallazgos. Las otras 6 están en `/criterio-audit-work:workpaper-check`, `/criterio-audit-work:report-check` y `/criterio-audit-work:objectivity-check`.

# Cada hallazgo y sus elementos · Manufacturas del Pacífico Sintéticas · periodo 2026-11

**Entidad:** Manufacturas del Pacífico Sintéticas (MPB160512QR8) · **Fecha de corte:** 2026-11-24 · **Procesado:** 2026-11-24 · **Agente:** Justo, versión 1.3.0 · **Comando:** `finding-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un hallazgo no tiene su criterio, su condición, su efecto o su prioridad, o no tiene su causa raíz ni la razón por la que no se pudo identificar (normas 14.2 y 14.3) (`finding_element_missing`) | TR-01 · H-01: le falta la causa raíz ni la razón por la que no se pudo identificar (normas 14.2 y 14.3) | — | — | — | `20-trabajos/TR-01_inventarios-de-planta/PT-03.pdf` |
| 2 | La prioridad de un hallazgo no es la que da la metodología para su impacto y su probabilidad (norma 14.3) (`rating_inconsistent`) | TR-01 · H-01: prioridad «Media»; con impacto 4 y probabilidad 4 la metodología da «alta» (norma 14.3) | — | — | — | `20-trabajos/TR-01_inventarios-de-planta/PT-03.pdf` |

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

- `20-trabajos/TR-01_inventarios-de-planta/PT-03.pdf`
- Fuentes técnicas: F-01 (families/criterio-cae/FUENTES.es.md)

**Cuándo vuelvo:** sin reloj, porque nadie dio un sí explícito a la tarea programada. Para correrlo a mano: `/criterio-audit-work:work-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.