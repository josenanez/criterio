# /criterio-budget:transfer-log 

De los cuatro cambios entre la versión 1 y la 2 del presupuesto, dos tienen acta (el traslado del acta 05) y dos no tienen ninguna. No quedó ningún acta sin cambio aplicado.

# Traslados y sus actas · Constructora del Paraná (sintética) · presupuesto 2026, corte 2026-09

**Entidad:** Constructora del Paraná (sintética) (30715660438) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `transfer-log`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un traslado o una modificación no tiene el acta que lo aprueba (`transfer_without_approval`) | Operaciones · Transporte: cambió 12.000.000,00 entre la versión 1 y la 2 sin acta que lo apruebe | 12.000.000,00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` · `presupuesto-2026/10-aprobado/presupuesto-2026-v1-2026-01-15.csv` |
| 2 | Un traslado o una modificación no tiene el acta que lo aprueba (`transfer_without_approval`) | Tecnología · Licencias: cambió -12.000.000,00 entre la versión 1 y la 2 sin acta que lo apruebe | -12.000.000,00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` · `presupuesto-2026/10-aprobado/presupuesto-2026-v1-2026-01-15.csv` |

## El resultado

| Versión | Área | Línea | Valor | Tipo | Acta | Estado |
|---|---|---|---|---|---|---|
| `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` | Comercial | Eventos | 7.500.000,00 | traslado | `presupuesto-2026/40-actas/acta-05-traslado.md` | con acta |
| `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` | Comercial | Publicidad | -7.500.000,00 | traslado | `presupuesto-2026/40-actas/acta-05-traslado.md` | con acta |
| `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` | Operaciones | Transporte | 12.000.000,00 | traslado | — | sin acta |
| `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` | Tecnología | Licencias | -12.000.000,00 | traslado | — | sin acta |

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

- `presupuesto-2026/10-aprobado/presupuesto-2026-v1-2026-01-15.csv`
- `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`

---
Los términos ya estaban vigentes (versión 1.6, aceptados por José Francisco Ñáñez el 2026-10-06). La ficha ya traía registradas las tres actas, así que no hubo que agregar movimientos. La corrida quedó registrada como `2026-10-06-transfer-log-1`, con su salida en `estado-finanzas/30715660438-constructora-del-parana-sintetica/corridas/salida-transfer-log.md`.