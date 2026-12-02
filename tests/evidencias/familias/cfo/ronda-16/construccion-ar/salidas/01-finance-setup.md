# /criterio-finance:finance-setup finanzas/30715660438-constructora-del-parana-sintetica

Clara quedó instalada sobre la Constructora del Paraná. Según la evidencia, el cierre de septiembre está en curso, igual que lo declaró el correo de Sofía León del 2026-10-05. Lo que lo detiene es la tarea C-05, que venció sin evidencia y bloquea el resto de la ruta crítica.

Hay un dato que ningún documento trae: el marco contable. Lo dejé registrado «por confirmar» entre las tres opciones de F-26 (NIIF, NIIF para las PYMES o normas de la FACPCE). La carpeta no quedó marcada con `_CRITERIO_FINANZAS.txt` y no se creó la tarea diaria, porque nadie dio el sí en esta prueba.

## Listo — Constructora del Paraná (sintética)

**Lo que miré:** 64 archivos · periodos 2026-01 a 2026-09 y presupuesto-2026 · 0 fuera de la estructura
**Términos:** aceptados para la versión 1.8.0 (términos 1.6) por José Francisco Ñáñez · comprobante en `.criterio/terminos/aceptacion-criterio-finance-1.8.0-2026-10-06.md` y `.pdf`

Este reporte solo cubre las tareas del checklist. Lo que se encontró en facturas, bancos, conciliaciones y auditoría lo muestran `/criterio-finance:einvoice-check`, `/criterio-finance:bank-reconcile`, `/criterio-finance:account-reconcile` y `/criterio-finance:audit-pack`.

# Estado del cierre · Constructora del Paraná (sintética) · periodo 2026-09

**Entidad:** Constructora del Paraná (sintética) (30715660438) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `close-status`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una tarea del checklist pasó su fecha y no tiene evidencia (`close_task_overdue`) | C-05 · Registrar provisiones y causaciones: venció el 2026-10-05 y no tiene evidencia | — | Jorge Vela | 1 | `00-referencia/checklist-cierre.xlsx` fila 6 |

## El resultado

**Estado declarado:** en curso (`2026-09/40-soportes/correo-estado-del-cierre.md`, 2026-10-05) · **Avance con evidencia:** 46,15 % · **Avance declarado:** 46,15 % (ponderados por criticidad)

| Id | Tarea | Responsable | Vence | Criticidad | Estado | Evidencia |
|---|---|---|---|---|---|---|
| C-07 | Cuadrar el balance de comprobación | Lucía Mora | 2026-10-07 | alta | bloqueada por otra (C-05) | — |
| C-08 | Revisar el cierre y sus soportes | Sofía León | 2026-10-08 | alta | bloqueada por otra (C-07) | — |
| C-09 | Aprobar el cierre del periodo | Sofía León | 2026-10-09 | alta | bloqueada por otra (C-08) | — |
| C-06 | Preparar los papeles de trabajo de impuestos | Elena Cruz | 2026-10-07 | alta | en plazo | — |
| C-01 | Cerrar los módulos de ventas, compras e inventarios | Lucía Mora | 2026-10-01 | alta | cumplida con evidencia | `2026-09/40-soportes/C-01-soporte.pdf` |
| C-02 | Conciliar cada cuenta bancaria | Andrés Paz | 2026-10-02 | alta | cumplida con evidencia | `2026-09/40-soportes/C-02-soporte.pdf` |
| C-03 | Cruzar las facturas emitidas con las ventas | Lucía Mora | 2026-10-02 | alta | cumplida con evidencia | `2026-09/40-soportes/C-03-soporte.md` |
| C-04 | Conciliar cartera contra su auxiliar | Marta Ríos | 2026-10-05 | alta | cumplida con evidencia | `2026-09/40-soportes/C-04-soporte.md` |
| C-05 | Registrar provisiones y causaciones | Jorge Vela | 2026-10-05 | media | vencida | — |

**Ruta crítica del cierre:** C-05 → C-07 → C-08 → C-09

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la carpeta de la entidad? → finanzas/30715660438-constructora-del-parana-sintetica (única candidata)
- ¿Cuál es la entidad, su identificación, país y moneda? → Constructora del Paraná (sintética), CUIT 30715660438, Argentina, ARS
- ¿Qué marco contable aplica la entidad? → No sé: no consta en los documentos; por confirmar entre NIIF, NIIF para las PYMES o normas de la FACPCE (F-26)
- ¿Cuál es el periodo que se está cerrando? → 2026-09
- ¿Qué cuentas cruzan las facturas? → Ventas 4135; compras 5135, 5145, 5195; IVA generado 2408; IVA descontable 2408 (las que sostienen las facturas del periodo)
- ¿Qué cuentas se concilian contra auxiliar y qué cuentas bancarias se esperan? → 1305 y 2205; andino-15701 y pacifico-15702
- ¿Qué checklist se usa? → El de la organización: 00-referencia/checklist-cierre.xlsx
- ¿Quién aprueba el cierre y qué festivos hay? → Sofía León (C-09); festivos: no los tiene a mano
- ¿Dónde se guarda el estado? → estado-finanzas/30715660438-constructora-del-parana-sintetica
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-10-06

## Fuentes

- `00-referencia/checklist-cierre.xlsx`

**Qué haría mejor este estado:**
- El marco contable de la entidad.
- Los festivos de Argentina, para contar bien los días hábiles. Sin ellos, el cálculo de vencimientos cuenta todos los días de lunes a viernes.
- Una evidencia esperada para cada tarea, más precisa que «Soporte firmado».

**Cuándo vuelvo:** no hay tarea programada. Se corre a mano con `/criterio-finance:finance-wake`: a diario durante la ventana del cierre y una vez por semana fuera de ella.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.

---

La configuración quedó en `.criterio/finanzas/30715660438/config.json`, la ficha del cierre en `estado-finanzas/30715660438-constructora-del-parana-sintetica/cierre/2026-09/ficha.json`, y la corrida registrada como `2026-10-06-finance-setup-1`.