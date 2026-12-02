# /criterio-finance:finance-setup finanzas/3101778341-generadora-eolica-de-guanacaste-sintetica

## Listo: Generadora Eólica de Guanacaste (sintética)

**Lo que miré:** 64 archivos · periodos 2026-01, 2026-02, 2026-03, 2026-04, 2026-05, 2026-06, 2026-07, 2026-08, 2026-09 · 0 fuera de la estructura
**Términos:** aceptados para la versión 1.8.0 (términos 1.6) · comprobante en `.criterio/terminos/aceptacion-criterio-finance-1.8.0-2026-10-06.md` y `.pdf`

El correo de Sofía León del 2026-10-05 declara el cierre «en curso», y eso coincide con la evidencia. Lo que no cuadra es C-02: figura cumplida y no tiene soporte, y es la primera tarea de la ruta crítica.

# Estado del cierre · Generadora Eólica de Guanacaste (sintética) · periodo 2026-09

**Entidad:** Generadora Eólica de Guanacaste (sintética) (3101778341) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `close-status`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una tarea figura cumplida y ningún documento la sostiene (`close_task_done_without_evidence`) | C-02 · Conciliar cada cuenta bancaria: figura cumplida y no hay soporte en 2026-09/40-soportes/ que empiece por C-02 | — | Andrés Paz | — | `00-referencia/checklist-cierre.csv` fila 3 |

## El resultado

**Estado declarado:** en curso (`2026-09/40-soportes/correo-estado-del-cierre.md`, 2026-10-05) · **Avance con evidencia:** 42,31 % · **Avance declarado:** 53,85 % (ponderados por criticidad)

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
| C-05 | Registrar provisiones y causaciones | Jorge Vela | 2026-10-05 | media | cumplida con evidencia | `2026-09/40-soportes/C-05-soporte.pdf` |

**Ruta crítica del cierre:** C-02 → C-07 → C-08 → C-09

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Es esta la carpeta de la entidad? → Sí: finanzas/3101778341-generadora-eolica-de-guanacaste-sintetica (única candidata)
- ¿Nombre, identificación fiscal, país y moneda de la entidad? → Generadora Eólica de Guanacaste (sintética), cédula jurídica 3101778341, Costa Rica, CRC
- ¿Qué marco contable aplica? → NIIF para las PYMES o NIIF completas (F-36); ningún documento dice cuál: a confirmar
- ¿Cuál es el periodo que se está cerrando? → 2026-09
- ¿Qué cuentas cruzan las facturas? → Ventas 4135; compras 5135, 5145, 5195; IVA generado 2408; IVA descontable 2408 (las que sostienen las facturas del periodo)
- ¿Qué cuentas se concilian contra auxiliar y qué bancos se esperan? → 1305 y 2205; andino-16701 y pacifico-16702
- ¿Qué checklist se usa? → El de la organización: 00-referencia/checklist-cierre.csv
- ¿Quién aprueba el cierre y qué festivos hay? → Sofía León (Contraloría, tarea C-09); festivos: no se tienen a mano
- ¿Dónde se guarda el estado? → estado-finanzas/3101778341-generadora-eolica-de-guanacaste-sintetica
- ¿Acepta los términos? → Sí, José Francisco Ñáñez, 2026-10-06
- ¿Se marca la carpeta con _CRITERIO_FINANZAS.txt? → Sí

## Fuentes

- `00-referencia/checklist-cierre.csv`

**Lo que falta para que esto sea mejor:**
- El soporte de C-02 (la conciliación bancaria) en `2026-09/40-soportes/`, con un nombre que empiece por `C-02`.
- El marco contable: si son las NIIF completas o las NIIF para las PYMES (F-36).
- Los festivos de Costa Rica del calendario del cierre, para que los días hábiles los descuenten.
- Además del checklist, el motor levantó otras 7 señales (cuadre del mayor y del balance, facturas, bancos, partidas). Están en `/criterio-finance:ledger-check`, `/criterio-finance:einvoice-check` y `/criterio-finance:bank-reconcile`.

**Cuándo vuelvo:** a diario durante la ventana del cierre y una vez por semana fuera de ella. Sin reloj: en esta prueba nadie dio el sí. A mano se corre con `/criterio-finance:finance-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.

---

La configuración quedó en `.criterio/finanzas/3101778341/config.json`. Esta corrida quedó registrada como `2026-10-06-finance-setup-1`.