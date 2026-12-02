# /criterio-audit-work:work-setup auditoria/20608812345-minera-de-los-andes-centrales-sintetica

Soy Justo. Pongo cada hallazgo al lado de su criterio y de su papel, y cada informe al lado de sus papeles. No cambio prioridades ni firmo informes.

**Carpeta:** encontré una sola candidata y la tomé, que era la respuesta sugerida:
1. `auditoria/20608812345-minera-de-los-andes-centrales-sintetica`: tiene 00-referencia/, 10-plan/, 20-trabajos/, 30-seguimiento/

**Respuestas:** tomé las del setup de Prudencia para esta entidad, revisadas contra `00-referencia/`:
- **Entidad:** Minera de los Andes Centrales Sintética, RUC 20608812345, Perú (PEN). Periodo 2026-11.
- **Escala de prioridad:** sale de la metodología, sección «Escala de prioridad de los hallazgos». Alta desde 15, Media desde 8 y Baja desde 1, con impacto × probabilidad de 1 a 5.
- **Aprobaciones:**
  - El plan y sus cambios los aprueba el comité de auditoría, según el estatuto.
  - El programa lo aprueba la jefa de auditoría, según los documentos de aprobación de TR-01 y TR-02.
  - **Ni el estatuto ni la metodología dicen quién aprueba los papeles**, así que lo dejé sin dato.
- **Rostrum:** no se publica.
- **Estado:** `estado-auditoria/20608812345-minera-de-los-andes-centrales-sintetica`.
- **Marca `_CRITERIO_AUDITORIA.txt`:** no la dejé, igual que en el setup de Prudencia.

**Términos (versión 1.6):**
> Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

Quedaron aceptados por José Francisco Ñáñez el 2026-11-24. El comprobante está en `.criterio/terminos/aceptacion-criterio-audit-work-1.5.0-2026-11-24.md` y en el `.pdf` del mismo nombre. La configuración quedó en `.criterio/trabajos/20608812345/config.json`.

Procesé `20-trabajos/` (TR-01 Inventarios de la mina y TR-02 Ciberseguridad) y llevé sus hallazgos a la ficha de 2026-11. **En H-01 los papeles no traen la causa ni explican por qué no se identificó. Además, la prioridad que puso el auditor no es la que da la metodología.** Esa decisión es del auditor. El motor levantó otras señales sobre papeles, informes y asignaciones: las muestran `/criterio-audit-work:workpaper-check`, `/criterio-audit-work:report-check` y `/criterio-audit-work:objectivity-check`.

---

# Cada hallazgo y sus elementos · Minera de los Andes Centrales Sintética · periodo 2026-11

**Entidad:** Minera de los Andes Centrales Sintética (20608812345) · **Fecha de corte:** 2026-11-24 · **Procesado:** 2026-11-24 · **Agente:** Justo, versión 1.5.0 · **Comando:** `finding-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un hallazgo no tiene su criterio, su condición, su efecto o su prioridad, o no tiene su causa raíz ni la razón por la que no se pudo identificar (normas 14.2 y 14.3) (`finding_element_missing`) | TR-01 · H-01: le falta la causa raíz ni la razón por la que no se pudo identificar (normas 14.2 y 14.3) | — | — | — | `20-trabajos/TR-01_inventarios-de-la-mina/PT-03.pdf` |
| 2 | La prioridad de un hallazgo no es la que da la metodología para su impacto y su probabilidad (norma 14.3) (`rating_inconsistent`) | TR-01 · H-01: prioridad «Media»; con impacto 4 y probabilidad 4 la metodología da «alta» (norma 14.3) | — | — | — | `20-trabajos/TR-01_inventarios-de-la-mina/PT-03.pdf` |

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

- `20-trabajos/TR-01_inventarios-de-la-mina/PT-03.pdf`
- Fuentes técnicas: F-01 (families/criterio-cae/FUENTES.es.md)

---

**Cuándo vuelvo:** sin reloj, porque en esta sesión nadie dio un sí explícito para programar la tarea. A mano se corre con `/criterio-audit-work:work-wake`.

La corrida quedó registrada como `2026-11-24-work-setup-1`. Lo que se mostró está en `estado-auditoria/20608812345-minera-de-los-andes-centrales-sintetica/corridas/salida-work-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.