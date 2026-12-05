# /criterio-finance:finance-setup finanzas/0990054321001-minera-condor

## Listo — Minera Cóndor

**Lo que miré:** 71 archivos · periodos 2026-01 a 2026-09 y presupuesto-2026 · ninguno fuera de la estructura.
**Términos:** José Francisco Ñáñez los aceptó para la versión 1.9.0 (términos 1.6). El comprobante está en `.criterio/terminos/aceptacion-criterio-finance-1.9.0-2026-10-06.md` y `.pdf`.

Nadie respondió, así que tomé la respuesta sugerida en las 9 preguntas:
- **Entidad:** Minera Cóndor, Ecuador, USD. El nombre sale de la carpeta; el XML de las facturas dice «Proveedor».
- **Marco:** NIIF de la Superintendencia de Compañías. No sé si son completas o para las Pymes.
- **Cuentas de facturas:** ventas 4135; compras 5135, 5145 y 5195; IVA 2408.
- **Cuentas que se concilian:** 1305, 2205 y 2905, con 2905 como puente.
- **Bancos:** andino-4101 y pacifico-4102.
- **Aprueba:** Sofía León.
- **Festivos:** ninguno.
- **Marca de la carpeta:** no dejé `_CRITERIO_FINANZAS.txt`.

# Estado del cierre · Minera Cóndor · periodo 2026-09

**Declarado:** en curso (correo de Sofía León, 2026-10-05).
**Avance con evidencia:** 34.62 %. **Avance declarado:** 46.15 %, ponderados por criticidad.
El checklist no está aprobado: una persona tiene que aprobarlo antes de darlo por bueno.

**Lo que hay que atender**

| Tarea | Responsable | Señal |
|---|---|---|
| C-02 · Conciliar cada cuenta bancaria | Andrés Paz | Figura cumplida y no hay soporte en `2026-09/40-soportes/` |
| C-05 · Registrar provisiones y causaciones | Jorge Vela | Venció el 2026-10-05 y no tiene evidencia (1 día) |

**Ruta crítica del cierre:** C-02 → C-07 → C-08 → C-09. C-07, C-08 y C-09 están bloqueadas por C-02 y C-05.

| Tarea | Estado |
|---|---|
| C-01, C-03, C-04 | cumplidas con evidencia |
| C-06 | en plazo |

**Lo que no se pudo procesar:** nada. Todo lo que llegó se procesó.

**Qué falta para mejorar esto:**
- El soporte de C-02 y el de C-05.
- Que alguien apruebe el checklist.
- Confirmar el marco y los festivos.

El cálculo levantó 9 señales en total. Este reporte muestra solo las del checklist. Las otras son bancos sin conciliar, un saldo contrario a su naturaleza, una factura sin registrar, una partida vencida en 2905 y R-09 sin respuesta. Cada una se detalla con `bank-reconcile`, `einvoice-check`, `ledger-check` y `ops-reconcile`.

**Cuándo vuelvo:** sin reloj, porque no se pidió en esta prueba. A mano: `/criterio-finance:finance-wake`.

La configuración quedó en `.criterio/finanzas/0990054321001/config.json`. El reporte quedó en `estado-finanzas/0990054321001-minera-condor/cierre/2026-09/reporte-close-status.md`. La corrida quedó registrada como `2026-10-06-finance-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.