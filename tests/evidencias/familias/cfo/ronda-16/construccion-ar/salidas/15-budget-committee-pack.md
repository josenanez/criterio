# /criterio-budget:budget-committee-pack 

El compromiso del comité anterior ya estaba en la ficha y no hay documento que pruebe su cumplimiento, así que sigue abierto. El paquete presenta cada punto con su cifra y su cita. No recomienda la decisión, que es del comité.

# Paquete del comité de presupuesto · Constructora del Paraná (sintética) · presupuesto 2026, corte 2026-09

**Entidad:** Constructora del Paraná (sintética) (30715660438) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `budget-committee-pack`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un traslado o una modificación no tiene el acta que lo aprueba (`transfer_without_approval`) | Operaciones · Transporte: cambió 12.000.000,00 entre la versión 1 y la 2 sin acta que lo apruebe | 12.000.000,00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` · `presupuesto-2026/10-aprobado/presupuesto-2026-v1-2026-01-15.csv` |
| 2 | Un traslado o una modificación no tiene el acta que lo aprueba (`transfer_without_approval`) | Tecnología · Licencias: cambió -12.000.000,00 entre la versión 1 y la 2 sin acta que lo apruebe | -12.000.000,00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` · `presupuesto-2026/10-aprobado/presupuesto-2026-v1-2026-01-15.csv` |
| 3 | El informe usa una versión del presupuesto distinta de la aprobada (`budget_version_mismatch`) | presupuesto-2026/30-proyecciones/proyeccion-comercial-2026-09-30.csv: Comercial · Eventos usa la versión 1 y la aprobada es la 2 | — | — | — | `presupuesto-2026/30-proyecciones/proyeccion-comercial-2026-09-30.csv` fila 3 |
| 4 | El informe usa una versión del presupuesto distinta de la aprobada (`budget_version_mismatch`) | presupuesto-2026/30-proyecciones/proyeccion-comercial-2026-09-30.csv: Comercial · Publicidad usa la versión 1 y la aprobada es la 2 | — | — | — | `presupuesto-2026/30-proyecciones/proyeccion-comercial-2026-09-30.csv` fila 2 |
| 5 | Ejecutado más comprometido se acerca a lo aprobado sin holgura (`committed_near_approved`) | Administración · Mantenimiento: ejecutado más comprometido es 96,0 % de lo aprobado en el año | -2.375.000,00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` fila 3 · `2026-01/10-contabilidad/libro-mayor.csv` fila 4 · `2026-02/10-contabilidad/libro-mayor.csv` fila 4 |

## El resultado

Los puntos de decisión son las señales de arriba. Cada una lleva su cifra y su cita; quién decide lo dice el acta del comité.

| Compromiso del comité anterior | Responsable | Estado | Evidencia |
|---|---|---|---|
| Revisar el contrato de vigilancia antes del próximo comité | Administración | abierto | — |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la entidad y el año presupuestal? → Constructora del Paraná (sintética), CUIT 30715660438, presupuesto 2026, corte 2026-09 (sugerida desde la configuración de Clara y el inventario)
- ¿Cuál es la versión aprobada? → La más reciente de 10-aprobado/ (v2, 2026-06-30); el acta 01 del 2026-01-20 aprueba la versión 1 y el acta 05 aprueba un traslado (sugerida desde los documentos)
- ¿Las áreas y su responsable? → Áreas del mapeo: Administración, Comercial, Tecnología, Operaciones, Personal; responsables: no sé (no están en los documentos)
- ¿El mapeo de cuentas a líneas? → 00-referencia/mapeo-presupuesto.csv
- ¿Los umbrales? → Los de config.example.json: desviación 10 %, comprometido 95 %, proyección vencida 45 días
- ¿Las fechas del comité de presupuesto? → No sé: ningún documento las trae
- ¿Dónde están las fichas de proyectos PMO? → estado-pmo/records (PRY-310.json)
- ¿Dónde guardo el estado? → estado-finanzas/30715660438-constructora-del-parana-sintetica
- ¿Dejo la marca _CRITERIO_FINANZAS.txt? → No (sesión sin interfaz; nadie la autorizó)

## Fuentes

- `2026-01/10-contabilidad/libro-mayor.csv`
- `2026-02/10-contabilidad/libro-mayor.csv`
- `presupuesto-2026/10-aprobado/presupuesto-2026-v1-2026-01-15.csv`
- `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`
- `presupuesto-2026/30-proyecciones/proyeccion-comercial-2026-09-30.csv`

La corrida quedó registrada como `2026-10-06-budget-committee-pack-1`, con 5 hallazgos. La salida completa está en `estado-finanzas/30715660438-constructora-del-parana-sintetica/corridas/salida-budget-committee-pack.md`.

Dos cosas que debes saber de esta ejecución:
- **Términos:** ya estaban vigentes, con la aceptación de José Francisco Ñáñez del 2026-10-06 (versión 1.6). No hizo falta registrarla de nuevo.
- **Fecha:** la configuración no trae fechas de comité y ningún documento las da. Por eso el paquete no indica cuándo es el próximo.