# /criterio-finance:finance-setup finanzas/20770000018-gas-natural-del-cusco-sintetica

Soy Clara. Proceso los documentos de tu cierre y te muestro qué cuadra, qué no y qué no tiene soporte.

Encontré una sola carpeta de documentos: `finanzas/20770000018-gas-natural-del-cusco-sintetica`. Tiene `00-referencia/`, 9 periodos (de 2026-01 a 2026-09) y un presupuesto (presupuesto-2026). Trabajé sobre esa.

Como en esta prueba nadie responde, tomé la respuesta que sugieren los documentos para cada pregunta:
- **Entidad:** Gas Natural del Cusco (sintética), RUC 20770000018, Perú, PEN.
- **Marco contable:** NIIF, versión 2024 oficializada por el Consejo Normativo de Contabilidad (Res. 002-2024-EF/30, fuente F-15). Ningún documento de la carpeta lo dice, así que queda por confirmar.
- **Periodo:** 2026-09, el último que tiene `10-contabilidad/`.
- **Cuentas que cruzan las facturas:**
  - Ventas: 4135 (10 facturas).
  - Compras: 5135 (3), 5145 (2) y 5195 (2).
  - IGV: 2408, generado (10) y descontable (7).
- **Cuentas que se concilian:** 1305 y 2205. Ambas tienen auxiliar en 2026-08 y en 2026-09.
- **Cuentas bancarias que se esperan cada mes:** andino-17901 y pacifico-17902.
- **Checklist:** el de la organización, `00-referencia/checklist-cierre.csv`.
- **Quién aprueba el cierre:** Sofía León (Contraloría, tarea C-09). Los festivos no están en ningún documento, así que no los registré.
- **Dónde guardo el estado:** `estado-finanzas/20770000018`, fuera de la carpeta de documentos.
- **Términos (versión 1.6):** «Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal». Los aceptó José Francisco Ñáñez.
- **Marca:** dejé el archivo `_CRITERIO_FINANZAS.txt` en la carpeta.

El correo del 2026-10-05 dice que el cierre de septiembre está cerrado. Pero la conciliación bancaria (C-02) figura como cumplida y no tiene soporte, y hay señales abiertas en bancos y en facturas.

## Listo — Gas Natural del Cusco (sintética)

**Lo que miré:** 66 archivos · periodos 2026-01 a 2026-09 · presupuesto-2026 · 0 fuera de la estructura
**Términos:** aceptados para la versión 1.8.0 (términos 1.6) · comprobante en `.criterio/terminos/aceptacion-criterio-finance-1.8.0-2026-10-06.md` y `.pdf`

# Estado del cierre · Gas Natural del Cusco (sintética) · periodo 2026-09

**Entidad:** Gas Natural del Cusco (sintética) (20770000018) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `close-status`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una tarea figura cumplida y ningún documento la sostiene (`close_task_done_without_evidence`) | C-02 · Conciliar cada cuenta bancaria: figura cumplida y no hay soporte en 2026-09/40-soportes/ que empiece por C-02 | — | Andrés Paz | — | `00-referencia/checklist-cierre.csv` fila 3 |
| 2 | El cierre se reporta como cerrado y hay señales abiertas que ese estado no explica (`declared_close_vs_evidence`) | el cierre se reporta cerrado (2026-09/40-soportes/correo-estado-del-cierre.md, 2026-10-05) y hay 4 señales abiertas que ese estado no explica | — | — | — | `2026-09/40-soportes/correo-estado-del-cierre.md` |

## El resultado

**Estado declarado:** cerrado (`2026-09/40-soportes/correo-estado-del-cierre.md`, 2026-10-05) · **Avance con evidencia:** 42.31 % · **Avance declarado:** 53.85 % (ponderados por criticidad)

| Id | Tarea | Responsable | Vence | Criticidad | Estado | Evidencia |
|---|---|---|---|---|---|---|
| C-02 | Conciliar cada cuenta bancaria | Andrés Paz | 2026-10-02 | alta | cumplida sin evidencia | — |
| C-07 | Cuadrar el balance de comprobación | Lucía Mora | 2026-10-07 | alta | bloqueada por otra (C-02) | — |
| C-08 | Revisar el cierre y sus soportes | Sofía León | 2026-10-08 | alta | bloqueada por otra (C-07) | — |
| C-09 | Aprobar el cierre del periodo | Sofía León | 2026-10-09 | alta | bloqueada por otra (C-08) | — |
| C-06 | Preparar los papeles de trabajo de impuestos | Elena Cruz | 2026-10-07 | alta | en plazo | — |
| C-01 | Cerrar los módulos de ventas, compras e inventarios | Lucía Mora | 2026-10-01 | alta | cumplida con evidencia | `2026-09/40-soportes/C-01-soporte.md` |
| C-03 | Cruzar las facturas emitidas con las ventas | Lucía Mora | 2026-10-02 | alta | cumplida con evidencia | `2026-09/40-soportes/C-03-soporte.pdf` |
| C-04 | Conciliar cartera contra su auxiliar | Marta Ríos | 2026-10-05 | alta | cumplida con evidencia | `2026-09/40-soportes/C-04-soporte.pdf` |
| C-05 | Registrar provisiones y causaciones | Jorge Vela | 2026-10-05 | media | cumplida con evidencia | `2026-09/40-soportes/C-05-soporte.pdf` |

**Ruta crítica del cierre:** C-02 → C-07 → C-08 → C-09

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la carpeta de la entidad? → La única candidata: finanzas/20770000018-gas-natural-del-cusco-sintetica
- ¿Cuál es la entidad? → Gas Natural del Cusco (sintética), RUC 20770000018, Perú, PEN
- ¿Cuál es el marco contable? → NIIF, versión 2024 oficializada por el Consejo Normativo de Contabilidad (Res. 002-2024-EF/30, F-15); ningún documento de la carpeta lo dice, se tomó la respuesta sugerida
- ¿Cuál es el periodo que se está cerrando? → 2026-09, el último con 10-contabilidad/
- ¿Qué cuentas cruzan las facturas? → Ventas 4135; compras 5135, 5145, 5195; IGV generado y descontable 2408, las que sostienen las facturas del periodo
- ¿Qué cuentas se concilian y qué cuentas bancarias se esperan? → 1305 y 2205, con auxiliar en 2026-08 y 2026-09; bancos andino-17901 y pacifico-17902
- ¿Qué checklist se usa? → El de la organización, 00-referencia/checklist-cierre.csv
- ¿Quién aprueba el cierre y qué festivos hay? → Sofía León (Contraloría, tarea C-09 del checklist); festivos: no sé
- ¿Dónde se guarda el estado? → estado-finanzas/20770000018
- ¿Acepta los términos? → Sí, José Francisco Ñáñez, versión de términos 1.6, 2026-10-06
- ¿Se deja la marca _CRITERIO_FINANZAS.txt? → Sí

## Fuentes

- `00-referencia/checklist-cierre.csv`
- `2026-09/40-soportes/correo-estado-del-cierre.md`

**Qué falta para que esto sea mejor:**
- **El soporte de C-02** en `2026-09/40-soportes/`. Hasta que llegue, la conciliación bancaria frena la ruta crítica C-02 → C-07 → C-08 → C-09.
- **Las otras tres señales abiertas:** una en bancos (`bank_unreconciled`) y dos en facturas (`einvoice_duplicate`, `einvoice_amount_mismatch`). Su detalle sale con `/criterio-finance:bank-reconcile` y `/criterio-finance:einvoice-check`.
- **Los auxiliares de 1305 y 2205 anteriores a 2026-08:** no están en la carpeta.
- **Los festivos:** no se registraron, así que los vencimientos se calculan sin ellos.
- **El marco contable:** falta confirmarlo, porque ningún documento lo dice.

**Cuándo vuelvo:** a diario durante la ventana del cierre y una vez por semana fuera de ella. No dejé tarea programada porque nadie dio el sí. Se corre a mano con `/criterio-finance:finance-wake`.

La configuración quedó en `.criterio/finanzas/20770000018/config.json` y la corrida quedó registrada como `2026-10-06-finance-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.