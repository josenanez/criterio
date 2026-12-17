# /criterio-finance:close-status 

# Estado del cierre · Aseguradora del Pacífico Central (sintética) · periodo 2026-09

**Entidad:** Aseguradora del Pacífico Central (sintética) (3101516239) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 2.4.2 · **Aprueba:** Gerencia financiera · **Comando:** `close-status`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una tarea figura cumplida y ningún documento la sostiene (`close_task_done_without_evidence`) | C-02 · Conciliar cada cuenta bancaria: figura cumplida y no hay soporte en 2026-09/40-soportes/ que empiece por C-02 | — | Andrés Paz | — | `00-referencia/checklist-cierre.csv` fila 3 |

## El resultado

**Estado declarado:** en curso (`2026-09/40-soportes/correo-estado-del-cierre.md`, 2026-10-05) · **Avance con evidencia:** 42,31 % · **Avance declarado:** 53,85 % (ponderados por criticidad)

El checklist no está aprobado: el estado se calcula, y una persona tiene que aprobarlo antes de darlo por bueno.

| Id | Tarea | Responsable | Vence | Criticidad | Estado | Evidencia |
|---|---|---|---|---|---|---|
| C-02 | Conciliar cada cuenta bancaria | Andrés Paz | 2026-10-02 | alta | cumplida sin evidencia | — |
| C-07 | Cuadrar el balance de comprobación | Lucía Mora | 2026-10-07 | alta | bloqueada por otra (C-02) | — |
| C-08 | Revisar el cierre y sus soportes | Sofía León | 2026-10-08 | alta | bloqueada por otra (C-07) | — |
| C-09 | Aprobar el cierre del periodo | Sofía León | 2026-10-09 | alta | bloqueada por otra (C-08) | — |
| C-06 | Preparar los papeles de trabajo de impuestos | Elena Cruz | 2026-10-07 | alta | en plazo | — |
| C-01 | Cerrar los módulos de ventas, compras e inventarios | Lucía Mora | 2026-10-01 | alta | cumplida con evidencia | `2026-09/40-soportes/C-01-soporte.pdf` |
| C-03 | Cruzar las facturas emitidas con las ventas | Lucía Mora | 2026-10-02 | alta | cumplida con evidencia | `2026-09/40-soportes/C-03-soporte.pdf` |
| C-04 | Conciliar cartera contra su auxiliar | Marta Ríos | 2026-10-05 | alta | cumplida con evidencia | `2026-09/40-soportes/C-04-soporte.pdf` |
| C-05 | Registrar provisiones y causaciones | Jorge Vela | 2026-10-05 | media | cumplida con evidencia | `2026-09/40-soportes/C-05-soporte.pdf` |

**Ruta crítica del cierre:** C-02 → C-07 → C-08 → C-09

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es el periodo que se está cerrando? → 2026-09 (el último con 10-contabilidad/)
- ¿Qué cuentas cruzan las facturas? → Las que salen de los datos: ventas 4135, compras 5135/5145/5195, IVA 2408
- ¿Qué cuentas se concilian contra auxiliar y cuáles son puente? → 1305, 2205 y 2905 (con auxiliar en el periodo); puente: 2905
- ¿El checklist está aprobado? → No: se usa el de la organización y queda sin aprobar hasta que una persona lo apruebe
- ¿Quién aprueba el cierre? → Gerencia financiera (no hay un nombre en los documentos)
- ¿Se deja la marca _CRITERIO_FINANZAS.txt? → No: sesión sin interfaz, no se escribe dentro de los documentos

## Fuentes

- `00-referencia/checklist-cierre.csv`

---
Dos puntos sobre cómo corrió:

- **Términos:** ya estaban vigentes y aceptados, versión instalada 2.4.2, así que no registré ninguna aceptación nueva.
- **Declaración del paso 1:** no registré ninguna. El reporte ya trae el estado declarado «en curso», tomado del correo del 2026-10-05, y esta sesión no recibió otra declaración.

La salida quedó en `estado-finanzas/3101516239-aseguradora-del-pacifico-central-sintetica/corridas/salida-close-status.md`. El motor registró la corrida como `2026-10-06-close-status-1`. Por la nota que le pasé, son 4 de 9 tareas con evidencia y 1 señal abierta.