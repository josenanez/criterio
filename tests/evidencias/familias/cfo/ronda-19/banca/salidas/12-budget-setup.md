# /criterio-budget:budget-setup finanzas/900123456-banco-andino

## Listo: Banco Andino, presupuesto 2026

**Lo que miré:** 2 versiones del presupuesto, contabilidad de 9 periodos (2026-01 a 2026-09) y 3 actas.
**Versión aprobada:** la 2, que es la más reciente de `10-aprobado/`. El acta 01 aprueba la versión 1 (2026-01-20). El acta 05 traslada 3.000.000 de Publicidad a Eventos (2026-06-28).
**Términos:** José Francisco Ñáñez los aceptó para esta prueba, versión 2.0.0 (términos 1.6). El comprobante en Markdown y PDF quedó en `.criterio/terminos/`.

En lugar de las preguntas, tomé las respuestas sugeridas de los documentos:
- **Mapeo de cuentas:** viene de `00-referencia/mapeo-presupuesto.csv`.
- **Umbrales:** los del ejemplo (desviación 10 %, comprometido 95 %, proyección vencida 45 días).
- **Fichas de proyectos:** las encontré en `estado-pmo/records`.
- **Estado:** queda en `estado-finanzas/900123456-banco-andino`.

Dos cosas que decidí:
- **Fechas del comité:** ningún documento las trae, así que quedó vacío en la configuración.
- **Marca `_CRITERIO_FINANZAS.txt`:** no la dejé. Es lo único que se escribe dentro de los documentos y nadie la autorizó.

El motor calculó **7 señales**. El reporte (`reporte-variance-report.md`) muestra tres:
1. **Administración · Servicios públicos** va 15,0 % sobre lo aprobado al corte: ejecutó 31.050.000,00 contra 27.000.000,00. El correo del 2026-10-01 dice que el área va dentro del presupuesto y los números no lo sostienen.
2. **PRY-310:** la ficha del proyecto dice 64.800.000,00 y el área tiene asignado 72.000.000,00.
3. Las demás líneas están entre -3 % y 0 %.

Las otras cuatro señales no están en ese reporte, solo en el conteo del motor. Son un traslado sin acta (`transfer_without_approval`: 2) y dos de inversión (`capex_without_approval` y `capex_over_approved`: 1 cada una). El conteo suma 7 con las tres del reporte.

**Archivos:**
- La configuración está en `.criterio/presupuesto/900123456/config.json`.
- La ficha con las actas está en `estado-finanzas/900123456-banco-andino/presupuesto/2026/ficha.json`.
- Lo que te mostré quedó en `corridas/salida-budget-setup.md`, y la corrida quedó registrada como `2026-10-06-budget-setup-1`.

Quedó **sin reloj**: no hay quien confirme la hora en esta sesión. Se corre a mano con `/criterio-budget:budget-wake`.

**Cuándo vuelvo:** cuando llegue la contabilidad de un mes nuevo, antes de cada comité y una vez por semana por los compromisos.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.