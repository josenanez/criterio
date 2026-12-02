# /criterio-finance:finance-setup finanzas/30717331598-operadora-de-vaca-muerta-sintetica

Soy Clara. Proceso los documentos de tu cierre y te muestro qué cuadra, qué no y qué no tiene soporte.

Como en esta prueba nadie contesta, tomé en cada pregunta la respuesta que sugieren los documentos:
- **Carpeta:** la única candidata, `finanzas/30717331598-operadora-de-vaca-muerta-sintetica`, que tiene `00-referencia/`, 9 periodos y un presupuesto.
- **Entidad:** Operadora de Vaca Muerta Sintética, CUIT 30717331598, Argentina, ARS.
- **Marco contable:** no lo sé. Ningún documento lo declara. Según F-26, la entidad elige entre NIIF, NIIF para las PYMES o las normas de la FACPCE.
- **Periodo:** 2026-09.
- **Cuentas que cruzan las facturas:** ventas 4135; compras 5135, 5145 y 5195; IVA generado y descontable 2408. Son las cuentas donde el mayor registra facturas del periodo.
- **Cuentas que se concilian contra auxiliar:** 1305 y 2205. **Bancos:** andino-17301 y pacifico-17302.
- **Checklist:** el de la organización. **Aprueba:** Sofía León. **Festivos:** ninguno a mano.
- **Dónde guardo lo que encuentro:** `estado-finanzas/30717331598-operadora-de-vaca-muerta-sintetica`.
- **Términos:** se mostraron y José Francisco Ñáñez los aceptó el 2026-10-06.
- **Marca:** dejé el archivo `_CRITERIO_FINANZAS.txt` en la carpeta.

## Listo — Operadora de Vaca Muerta Sintética (CUIT 30717331598)

**Lo que miré:** 63 archivos · periodos 2026-01 a 2026-09 y presupuesto-2026 · 0 fuera de la estructura
**Términos:** aceptados para la versión 1.8.0 (términos 1.6) · comprobante en `.criterio/terminos/aceptacion-criterio-finance-1.8.0-2026-10-06.md` y `.pdf`

El correo del 2026-10-05 dice que el cierre está «en curso». La tarea C-02 figura cumplida pero ningún documento la sostiene, y es la primera de la ruta crítica.

# Estado del cierre · Operadora de Vaca Muerta Sintética · periodo 2026-09

**Entidad:** Operadora de Vaca Muerta Sintética (30717331598) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `close-status`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una tarea figura cumplida y ningún documento la sostiene (`close_task_done_without_evidence`) | C-02 · Conciliar cada cuenta bancaria: figura cumplida y no hay soporte en 2026-09/40-soportes/ que empiece por C-02 | — | Andrés Paz | — | `00-referencia/checklist-cierre.xlsx` fila 3 |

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

(las 11 de arriba, con su respuesta)

## Fuentes

- `00-referencia/checklist-cierre.xlsx`

**Qué haría esto mejor:**
- **El soporte de C-02** en `2026-09/40-soportes/`.
- **El marco contable** que declare la entidad.
- **Los festivos** del calendario.

El cálculo encontró 7 señales en total. Seis no salen en este reporte:
- **Cuadre del mayor y del balance** (`/criterio-finance:ledger-check`): el mayor contra el balance (2) y el balance descuadrado (1).
- **Facturas** (`/criterio-finance:einvoice-check`): un registro sin factura electrónica (1).
- **Bancos** (`/criterio-finance:bank-reconcile`): un banco sin conciliar (1).
- **Auditoría** (`/criterio-finance:audit-pack`): un requerimiento del auditor sin respuesta (1).

**Cuándo vuelvo:** a diario durante la ventana del cierre; una vez por semana fuera de ella. **Sin reloj:** la tarea programada necesita un sí explícito y en esta prueba no lo hubo. Se corre a mano con `/criterio-finance:finance-wake`.

La corrida quedó registrada como `2026-10-06-finance-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.