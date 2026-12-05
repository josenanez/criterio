# /criterio-finance:finance-setup finanzas/20710000019-banco-ribera

Clara quedó instalada sobre Banco Ribera (RUC 20710000019), pero el cierre de 2026-09 no está cerrado, aunque el correo del 2026-10-05 de Sofía León dice que sí. El correo declara cerrado y el motor encuentra 7 señales abiertas.

## Lo que miré
- **Archivos:** 76 archivos, ninguno fuera de la estructura. Hay 9 periodos (2026-01 a 2026-09) y el presupuesto 2026.
- **Términos:** José Francisco Ñáñez aceptó la versión 1.9.0 (términos 1.6) el 2026-10-06. Los comprobantes quedaron en `.criterio/terminos/aceptacion-criterio-finance-1.9.0-2026-10-06.md` y `.pdf`.
- **Configuración:** `.criterio/finanzas/20710000019/config.json`.
- **Estado:** `estado-finanzas/20710000019-banco-ribera`.

## Estado del cierre
- **Avance:** 42.31 % con evidencia contra 53.85 % declarado.
- **C-02 (conciliar cada cuenta bancaria):** figura cumplida, pero no hay ningún soporte en `2026-09/40-soportes/` que empiece por C-02. Responsable: Andrés Paz.
- **Ruta crítica:** C-02 → C-07 → C-08 → C-09. C-07, C-08 y C-09 quedan bloqueadas por C-02.
- **Checklist:** no está aprobado. Los documentos no traen ninguna aprobación, así que lo dejé como no aprobado.

## Cosas que debes revisar
- **Archivo no procesado:** `2026-09/10-contabilidad/auxiliares/2905-por-aplicar.csv`, porque la cuenta 2905 no está en el balance del periodo. El reporte dice «Todo lo que llegó se procesó», pero `compute` contó 1 archivo no procesado. Decide si 2905 debe seguir en `reconcile`.
- **Marco contable:** ningún documento lo dice. Lo registré como NIIF 2024 del CNC (F-15), por confirmar el marco prudencial de la SBS para un banco.
- **Festivos:** quedó la lista vacía, porque no hay calendario en los documentos.
- **Entidad:** el nombre, el RUC, el país y la moneda salen de la carpeta y de los XML, no los confirmó una persona.
- **Marca y reloj:** no dejé `_CRITERIO_FINANZAS.txt` en la carpeta ni creé la tarea programada, porque nadie dio un sí. El comando se corre a mano con `/criterio-finance:finance-wake`.

El reporte completo está en `estado-finanzas/20710000019-banco-ribera/cierre/2026-09/reporte-close-status.md`. Lo que te mostré y la corrida registrada (`2026-10-06-finance-setup-1`) están en `corridas/salida-finance-setup.md`.

Para que quede mejor faltan el soporte de C-02, el marco contable confirmado, los festivos de Perú y la aprobación del checklist.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.