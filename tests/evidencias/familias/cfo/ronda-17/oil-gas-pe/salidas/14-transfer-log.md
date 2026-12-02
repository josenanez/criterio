# /criterio-budget:transfer-log 

Las tres actas de `40-actas/` ya estaban en la ficha, así que no registré nada nuevo. De las cuatro líneas que cambiaron entre la versión 1 y la 2, dos tienen acta y dos no: Operaciones · Transporte y Tecnología · Licencias.

# Traslados y sus actas · Gas Natural del Cusco (sintética) · presupuesto 2026, corte 2026-09

**Entidad:** Gas Natural del Cusco (sintética) (20770000018) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `transfer-log`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un traslado o una modificación no tiene el acta que lo aprueba (`transfer_without_approval`) | Operaciones · Transporte: cambió 24,000.00 entre la versión 1 y la 2 sin acta que lo apruebe | 24,000.00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` · `presupuesto-2026/10-aprobado/presupuesto-2026-v1-2026-01-15.xlsx` |
| 2 | Un traslado o una modificación no tiene el acta que lo aprueba (`transfer_without_approval`) | Tecnología · Licencias: cambió -24,000.00 entre la versión 1 y la 2 sin acta que lo apruebe | -24,000.00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` · `presupuesto-2026/10-aprobado/presupuesto-2026-v1-2026-01-15.xlsx` |

## El resultado

| Versión | Área | Línea | Valor | Tipo | Acta | Estado |
|---|---|---|---|---|---|---|
| `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` | Comercial | Eventos | 15,000.00 | traslado | `presupuesto-2026/40-actas/acta-05-traslado.docx` | con acta |
| `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` | Comercial | Publicidad | -15,000.00 | traslado | `presupuesto-2026/40-actas/acta-05-traslado.docx` | con acta |
| `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` | Operaciones | Transporte | 24,000.00 | traslado | — | sin acta |
| `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` | Tecnología | Licencias | -24,000.00 | traslado | — | sin acta |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Es esta la carpeta de la entidad? → Sí: la única candidata, marcada como Gas Natural del Cusco (sintética) · RUC 20770000018 (respuesta sugerida, sesión de prueba)
- ¿La entidad y el año presupuestal? → Gas Natural del Cusco (sintética), RUC 20770000018, año 2026, corte 2026-09 (tomado de la configuración de Clara y de los periodos de la carpeta)
- ¿Cuál es la versión aprobada? → La vigente es la más reciente de 10-aprobado/ (v2, 2026-06-30); la v1 la aprueba el acta 01 del 2026-01-20 y el acta 05 del 2026-06-28 aprueba el traslado (respuesta sugerida)
- ¿Las áreas y su responsable? → Áreas del mapeo: Administración, Comercial, Tecnología, Operaciones, Personal; ningún documento nombra responsables: no encontrado
- ¿El mapeo de cuentas a líneas? → 00-referencia/mapeo-presupuesto.csv
- ¿Los umbrales? → Los de config.example.json: desviación 10 %, comprometido 95 %, proyección vencida a los 45 días (configuración, no norma)
- ¿Las fechas del comité de presupuesto? → No hay fechas de comités futuros en los documentos; el último fue el 2026-09-10 (acta 06). Sin fechas
- ¿Dónde están las fichas de la familia PMO? → estado-pmo/records (encontré PRY-310.json)
- ¿Dónde guardo el estado? → estado-finanzas/20770000018, el mismo que fijó el setup de Clara
- ¿Acepta los términos? → Sí, José Francisco Ñáñez, 2026-10-06
- ¿Marco la carpeta? → Ya está marcada con _CRITERIO_FINANZAS.txt desde el 2026-10-06; no se vuelve a marcar

## Fuentes

- `presupuesto-2026/10-aprobado/presupuesto-2026-v1-2026-01-15.xlsx`
- `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`

---
Corrida registrada como `2026-10-06-transfer-log-1` (4 hallazgos). La salida quedó en `estado-finanzas/20770000018/corridas/salida-transfer-log.md`.