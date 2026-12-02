# /criterio-finance:finance-setup finanzas/88845274-8-transportes-del-chaco-sinteticos

Clara quedó instalada para Transportes del Chaco (sintéticos) y el primer estado del cierre de septiembre está listo. El correo del 2026-10-05 dice que septiembre está cerrado, pero el motor encontró 4 señales abiertas que ese estado no explica.

Como no había nadie para responder, tomé cada respuesta de los documentos:
1. **Entidad:** Transportes del Chaco (sintéticos), RUC 88845274-8, Paraguay, en guaraníes (PYG).
2. **Marco contable:** las normas nacionales del Consejo de Contadores Públicos del Paraguay (F-42). Solo lo registré.
3. **Periodo:** 2026-09, el último con `10-contabilidad/`.
4. **Cuentas de las facturas, según el mayor:** ventas 4135 (9 facturas); compras 5135 (3), 5145 (2) y 5195 (2); IVA generado 2408 (9); IVA descontable 2408 (7).
5. **Conciliación:** las cuentas 1305 y 2205 se concilian contra su auxiliar. Los bancos esperados cada mes son andino-16301 y pacifico-16302.
6. **Checklist:** el de la organización, `00-referencia/checklist-cierre.xlsx`.
7. **Quién aprueba:** Sofía León (tarea C-09). No hay festivos en los documentos.
8. **Estado:** se guarda en `estado-finanzas/88845274-8-transportes-del-chaco-sinteticos`.
9. **Términos 1.6:** los mostré y quedaron aceptados por José Francisco Ñáñez el 2026-10-06.

Dejé la marca `_CRITERIO_FINANZAS.txt` en la carpeta. Esa respuesta la elegí yo, porque la prueba no la indicaba.

## Listo — Transportes del Chaco (sintéticos)

**Lo que miré:** 66 archivos · periodos 2026-01 a 2026-09 · 0 fuera de la estructura
**Términos:** aceptados para la versión 1.8.0 (términos 1.6) · comprobante en `.criterio/terminos/aceptacion-criterio-finance-1.8.0-2026-10-06.md` y `.pdf`

Además de esas 4 señales, las tres tareas de la ruta crítica (C-07 → C-08 → C-09) siguen sin cumplirse.

# Estado del cierre · Transportes del Chaco (sintéticos) · periodo 2026-09

**Entidad:** Transportes del Chaco (sintéticos) (88845274-8) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `close-status`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El cierre se reporta como cerrado y hay señales abiertas que ese estado no explica (`declared_close_vs_evidence`) | el cierre se reporta cerrado (2026-09/40-soportes/correo-estado-del-cierre.md, 2026-10-05) y hay 4 señales abiertas que ese estado no explica | — | — | — | `2026-09/40-soportes/correo-estado-del-cierre.md` |

## El resultado

**Estado declarado:** cerrado (`2026-09/40-soportes/correo-estado-del-cierre.md`, 2026-10-05) · **Avance con evidencia:** 53,85 % · **Avance declarado:** 53,85 % (ponderados por criticidad)

| Id | Tarea | Responsable | Vence | Criticidad | Estado | Evidencia |
|---|---|---|---|---|---|---|
| C-08 | Revisar el cierre y sus soportes | Sofía León | 2026-10-08 | alta | bloqueada por otra (C-07) | — |
| C-09 | Aprobar el cierre del periodo | Sofía León | 2026-10-09 | alta | bloqueada por otra (C-08) | — |
| C-06 | Preparar los papeles de trabajo de impuestos | Elena Cruz | 2026-10-07 | alta | en plazo | — |
| C-07 | Cuadrar el balance de comprobación | Lucía Mora | 2026-10-07 | alta | en plazo | — |
| C-01 | Cerrar los módulos de ventas, compras e inventarios | Lucía Mora | 2026-10-01 | alta | cumplida con evidencia | `2026-09/40-soportes/C-01-soporte.pdf` |
| C-02 | Conciliar cada cuenta bancaria | Andrés Paz | 2026-10-02 | alta | cumplida con evidencia | `2026-09/40-soportes/C-02-soporte.md` |
| C-03 | Cruzar las facturas emitidas con las ventas | Lucía Mora | 2026-10-02 | alta | cumplida con evidencia | `2026-09/40-soportes/C-03-soporte.md` |
| C-04 | Conciliar cartera contra su auxiliar | Marta Ríos | 2026-10-05 | alta | cumplida con evidencia | `2026-09/40-soportes/C-04-soporte.pdf` |
| C-05 | Registrar provisiones y causaciones | Jorge Vela | 2026-10-05 | media | cumplida con evidencia | `2026-09/40-soportes/C-05-soporte.pdf` |

**Ruta crítica del cierre:** C-07 → C-08 → C-09

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

*(Las 11 preguntas de la configuración con su respuesta; están completas en la ficha y en el registro de la corrida.)*

## Fuentes

- `2026-09/40-soportes/correo-estado-del-cierre.md`

**Qué falta para que esto sea mejor:**
- **Las 4 señales abiertas** son 2 cuentas bancarias sin conciliar, 1 factura electrónica sin registro en la contabilidad y 1 factura fuera de su timbrado. Se ven en detalle con `/criterio-finance:bank-reconcile` y `/criterio-finance:einvoice-check`.
- **El checklist** pide «Soporte firmado» en cada tarea, pero no dice dónde está ese soporte.
- **El calendario** no tiene cargados los festivos de Paraguay.

**Cuándo vuelvo:** sin reloj. Nadie confirmó la tarea programada en esta prueba; se corre a mano con `/criterio-finance:finance-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.

---
Cómo quedó esta corrida:
- **Configuración:** está en `.criterio/finanzas/88845274-8/config.json`.
- **Industria:** en la configuración puse `logistica`. No está entre las industrias del checklist recomendado, pero como se usa el checklist de la organización, la revisión no lo marcó.
- **Corrida registrada:** quedó como `2026-10-06-finance-setup-1`, y lo que se mostró está en `estado-finanzas/88845274-8-transportes-del-chaco-sinteticos/corridas/salida-finance-setup.md`.