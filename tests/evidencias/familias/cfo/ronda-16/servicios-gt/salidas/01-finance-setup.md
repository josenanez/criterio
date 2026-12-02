# /criterio-finance:finance-setup finanzas/71452362-consultores-del-pacifico-guatemalteco-sinteticos

Soy Clara. Proceso los documentos de tu cierre y te muestro qué cuadra, qué no y qué no tiene soporte.

Nadie respondía en esta sesión, así que tomé la respuesta sugerida en cada pregunta:
- **Carpeta:** la única candidata, `finanzas/71452362-consultores-del-pacifico-guatemalteco-sinteticos`. Tiene `00-referencia/`, nueve periodos y un presupuesto.
- **Entidad:** Consultores del Pacífico Guatemalteco (sintéticos), NIT 71452362, Guatemala, quetzales (GTQ).
- **Marco contable:** NIIF para las PYMES, según el perfil de Guatemala (F-33). Solo queda registrado.
- **Periodo:** 2026-09, el último con `10-contabilidad/`.
- **Cuentas que cruzan las facturas** (las que sostienen las facturas del periodo):
  - ventas 4135 (9 facturas)
  - compras 5135 (3), 5145 (2) y 5195 (2)
  - IVA generado 2408 (9) e IVA descontable 2408 (7)
- **Cuentas que se concilian contra auxiliar:** 1305 y 2205. Cuentas bancarias que se esperan: andino-15101 y pacifico-15102.
- **Checklist:** el de la organización, `00-referencia/checklist-cierre.csv`.
- **Quién aprueba:** Sofía León (tarea C-09 del checklist). No se dieron festivos.
- **Estado:** `estado-finanzas/71452362-consultores-del-pacifico-guatemalteco-sinteticos`.
- **Términos (versión 1.6):** aceptados por José Francisco Ñáñez el 2026-10-06.
- **Marca `_CRITERIO_FINANZAS.txt`:** nadie dijo que sí, así que no la dejé.
- **Reloj:** nadie dijo que sí, así que no programé la tarea diaria. Se corre a mano con `/criterio-finance:finance-wake`.

## Listo — Consultores del Pacífico Guatemalteco (sintéticos)

**Lo que miré:** 65 archivos · periodos 2026-01 a 2026-09 y presupuesto-2026 · 0 fuera de la estructura
**Términos:** aceptados para la versión 1.8.0 (términos 1.6) · comprobante en `.criterio/terminos/aceptacion-criterio-finance-1.8.0-2026-10-06.md` y `.pdf`

El correo de Sofía León dice que el cierre está «cerrado». Pero C-02, la conciliación de las cuentas bancarias, figura cumplida y ningún documento la sostiene. C-02 bloquea C-07, C-08 y C-09.

# Estado del cierre · Consultores del Pacífico Guatemalteco (sintéticos) · periodo 2026-09

**Entidad:** Consultores del Pacífico Guatemalteco (sintéticos) (71452362) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `close-status`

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
| C-04 | Conciliar cartera contra su auxiliar | Marta Ríos | 2026-10-05 | alta | cumplida con evidencia | `2026-09/40-soportes/C-04-soporte.md` |
| C-05 | Registrar provisiones y causaciones | Jorge Vela | 2026-10-05 | media | cumplida con evidencia | `2026-09/40-soportes/C-05-soporte.md` |

**Ruta crítica del cierre:** C-02 → C-07 → C-08 → C-09

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Es esta la carpeta de la entidad? → Sí: la única candidata, con 00-referencia/ y nueve periodos (sin respuesta; se tomó la sugerida)
- ¿Cuál es la entidad? → Consultores del Pacífico Guatemalteco (sintéticos), NIT 71452362, Guatemala, GTQ (del nombre de la carpeta y del NITEmisor de la FEL)
- ¿Qué marco contable adoptó la entidad? → NIIF para las PYMES, según el perfil de Guatemala (F-33); sin respuesta, se tomó la sugerida
- ¿Cuál es el periodo que se está cerrando? → 2026-09, el último con 10-contabilidad/
- ¿Qué cuentas cruzan las facturas? → Ventas 4135; compras 5135, 5145, 5195; IVA generado 2408; IVA descontable 2408 (las que sostienen las facturas del periodo)
- ¿Qué cuentas se concilian contra auxiliar y qué cuentas bancarias se esperan? → 1305 y 2205; bancos andino-15101 y pacifico-15102
- ¿Qué checklist se usa? → El de la organización, 00-referencia/checklist-cierre.csv
- ¿Quién aprueba el cierre y qué festivos hay? → Sofía León (C-09 del checklist); festivos: no se dieron
- ¿Dónde se guarda el estado? → estado-finanzas/71452362-consultores-del-pacifico-guatemalteco-sinteticos
- ¿Acepta los términos? → Sí, José Francisco Ñáñez, 2026-10-06
- ¿Se marca la carpeta con _CRITERIO_FINANZAS.txt? → Sin respuesta explícita: no se marcó

## Fuentes

- `00-referencia/checklist-cierre.csv`
- `2026-09/40-soportes/correo-estado-del-cierre.md`

**Qué falta para que esto sea mejor:** el soporte de C-02 en `2026-09/40-soportes/` y los festivos del calendario. Los auxiliares de 1305 y 2205 sí están.

**Cuándo vuelvo:** a diario durante la ventana del cierre; una vez por semana fuera de ella. Sin reloj.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.

---

La corrida quedó registrada como `2026-10-06-finance-setup-1`. Después de registrarla, quité de `salida-finance-setup.md` una afirmación que el motor no respaldaba: que el extracto de pacifico-15102 había llegado en PDF y que la conciliación bancaria todavía no corría. Puede que la copia guardada en el registro de la corrida todavía la tenga.

La configuración quedó en `.criterio/finanzas/71452362/config.json`.