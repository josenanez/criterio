# /criterio-finance:finance-setup finanzas/3101516239-aseguradora-del-pacifico-central-sintetica

## Listo — Aseguradora del Pacífico Central (sintética)

**Lo que miré:** 72 archivos, periodos 2026-01 a 2026-09 y `presupuesto-2026`. Ninguno quedó fuera de la estructura.

**Términos:** José Francisco Ñáñez los aceptó el 2026-10-06 para la versión 2.4.2. El comprobante está en `.criterio/terminos/aceptacion-criterio-finance-2.4.2-2026-10-06.md` y en el `.pdf` del mismo nombre.

**Estado del cierre 2026-09:**
- **Declarado:** "en curso", según el correo de Sofía León del 2026-10-05.
- **Avance:** 42,31 % con evidencia, contra 53,85 % declarado.
- **Por atender:** C-02 (conciliar cada cuenta bancaria, Andrés Paz) figura cumplida y no hay soporte en `40-soportes/`.
- **Ruta crítica:** C-02 → C-07 → C-08 → C-09. Mientras C-02 no tenga soporte, las otras tres siguen bloqueadas.
- **Checklist:** no está aprobado. Una persona tiene que aprobarlo antes de darlo por bueno.

Nadie respondió preguntas, así que tomé la respuesta sugerida por los documentos en cada una:
- **Entidad:** NIT 3101516239, país CR, moneda CRC.
- **Marco:** NIIF (CONASSIF/SUGESE). No encontré `FUENTES.es.md`, así que no pude citar la fuente.
- **Cuentas de facturas:** ventas 4135, compras 5135/5145/5195 e IVA 2408, tomadas del motor.
- **Conciliación:** 1305, 2205 y 2905, con 2905 como cuenta puente.
- **Bancos:** andino-17301 y pacifico-17302.
- **Aprobador:** Gerencia financiera, porque ningún documento nombra a una persona.
- **Marca:** no dejé `_CRITERIO_FINANZAS.txt`, para no escribir dentro de los documentos.
- **Festivos:** no cargué ninguno.
- **Reloj:** sin reloj. A mano: `/criterio-finance:finance-wake`.

**Para mejorar:** falta el soporte de C-02 y la aprobación del checklist por una persona.

**Dónde quedó todo:**
- Configuración: `.criterio/finanzas/3101516239/config.json`.
- Ficha y reporte: `estado-finanzas/3101516239-aseguradora-del-pacifico-central-sintetica/cierre/2026-09/`.
- Corrida registrada: `2026-10-06-finance-setup-1`, con 8 hallazgos.