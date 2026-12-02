# /criterio-budget:budget-committee-pack 

Paquete del comité con 4 señales y 1 compromiso del comité anterior, que sigue abierto y sin evidencia. El paquete no recomienda la decisión: la toma el comité.

# Paquete del comité de presupuesto · Gas Natural del Cusco (sintética) · presupuesto 2026, corte 2026-09

**Entidad:** Gas Natural del Cusco (sintética) (20770000018) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `budget-committee-pack`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El área se reporta dentro del presupuesto y los números no lo sostienen (`declared_vs_evidence`) | Administración se reporta dentro del presupuesto (presupuesto-2026/30-proyecciones/correo-administracion.md) y 1 línea(s) no lo sostienen: Servicios públicos | 20,250.00 | — | — | `presupuesto-2026/30-proyecciones/correo-administracion.md` |
| 2 | Un traslado o una modificación no tiene el acta que lo aprueba (`transfer_without_approval`) | Operaciones · Transporte: cambió 24,000.00 entre la versión 1 y la 2 sin acta que lo apruebe | 24,000.00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` · `presupuesto-2026/10-aprobado/presupuesto-2026-v1-2026-01-15.xlsx` |
| 3 | Un traslado o una modificación no tiene el acta que lo aprueba (`transfer_without_approval`) | Tecnología · Licencias: cambió -24,000.00 entre la versión 1 y la 2 sin acta que lo apruebe | -24,000.00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` · `presupuesto-2026/10-aprobado/presupuesto-2026-v1-2026-01-15.xlsx` |
| 4 | Lo ejecutado al corte se aparta del presupuesto más del porcentaje configurado (`variance_over_threshold`) | Administración · Servicios públicos: ejecutado 155,250.00 contra 135,000.00 aprobado al corte (+15.0 %) | 20,250.00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` fila 2 · `2026-01/10-contabilidad/libro-mayor.xlsx` fila 2 · `2026-02/10-contabilidad/libro-mayor.xlsx` fila 2 |

## El resultado

Los puntos de decisión son las señales de arriba. Cada una lleva su cifra y su cita; quién decide lo dice el acta del comité.

| Compromiso del comité anterior | Responsable | Estado | Evidencia |
|---|---|---|---|
| Administración revisa el contrato de vigilancia antes del próximo comité | Administración | abierto | — |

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

- `2026-01/10-contabilidad/libro-mayor.xlsx`
- `2026-02/10-contabilidad/libro-mayor.xlsx`
- `presupuesto-2026/10-aprobado/presupuesto-2026-v1-2026-01-15.xlsx`
- `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`
- `presupuesto-2026/30-proyecciones/correo-administracion.md`

---
Corrida registrada: `2026-10-06-budget-committee-pack-1` (4 hallazgos). Salida guardada en `estado-finanzas/20770000018/corridas/salida-budget-committee-pack.md`.