# /criterio-finance:finance-setup finanzas/900000001-distribuidora-control

Terminé: Clara quedó instalada sobre Distribuidora Control (NIT 900000001) y el cierre de 2026-09 está calculado.

## Listo — Distribuidora Control

**Lo que miré:** 75 archivos, periodos 2026-01 a 2026-09, ninguno fuera de la estructura.
**Términos:** aceptados por José Francisco Ñáñez el 2026-10-06 para la versión 1.9.0. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-finance-1.9.0-2026-10-06.md` y en `.pdf`.

**Estado del cierre 2026-09** (el reporte completo está en `estado-finanzas/900000001-distribuidora-control/cierre/2026-09/reporte-close-status.md`):
- **Declarado:** "en curso", según el correo de Sofía León del 2026-10-05.
- **Avance:** 53,85 % con evidencia y 53,85 % declarado, ponderados por criticidad.
- **Tareas cumplidas con evidencia:** de C-01 a C-05.
- **Tareas en plazo:** C-06 y C-07.
- **Tareas bloqueadas:** C-08 y C-09.
- **Ruta crítica:** C-07 → C-08 → C-09.
- **Señales abiertas:** ninguna en lo que procesa este comando. Esto es solo close-status: no corrí los cruces de bancos, facturas ni mayor, así que no digo que el cierre esté limpio.
- **Checklist:** no está aprobado por una persona. El estado se calcula igual.

Nadie respondió preguntas, así que tomé estas respuestas de los documentos. Quedan en la ficha como sin confirmar con una persona:
- Marco contable: grupo 1 NIIF.
- Aprobador: Contralor.
- Cuentas para cruzar facturas: ventas 4135, compras 5135, 5145 y 5195, IVA 2408.
- Cuentas que se concilian: 1305 y 2205.
- Cuenta puente: 2905, a cargo de Marta Ríos.
- Bancos: andino-5301 y pacifico-5302.

**Qué haría falta para mejorarlo:**
- Que una persona apruebe el checklist.
- Confirmar el marco contable y el aprobador.
- Correr `bank-reconcile`, `ledger-check` y `einvoice-check`.

**Cuándo vuelvo:** sin reloj programado, porque nadie pudo confirmarlo en esta sesión. A mano se corre con `/criterio-finance:finance-wake`. Tampoco dejé el archivo `_CRITERIO_FINANZAS.txt` en la carpeta, porque nadie lo autorizó.

La corrida quedó registrada como `2026-10-06-finance-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.