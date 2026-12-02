# /criterio-budget:forecast 

Términos vigentes (versión 1.6), aceptados por José Francisco Ñáñez el 2026-10-06. Las proyecciones al ritmo y al plan las calcula el motor. Ninguna es la correcta por definición: la decisión de cuál usar es de una persona.

# Proyección al cierre del año · Generadora Eólica de Guanacaste (sintética) · presupuesto 2026, corte 2026-09

**Entidad:** Generadora Eólica de Guanacaste (sintética) (3101778341) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `forecast`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La proyección del área no se actualizó en los días configurados (`forecast_stale`) | Operaciones · Transporte: la proyección del área es del 2026-07-15, hace 83 días | — | — | 83 | `presupuesto-2026/30-proyecciones/proyeccion-operaciones-2026-07-15.csv` fila 2 |

## El resultado

| Área | Línea | Aprobado | Proyección del área | Al ritmo | Al plan |
|---|---|---|---|---|---|
| Administración | Mantenimiento | 21.600.000,00 | 21.168.000,00 (2026-09-30) | 20.952.000,00 | 21.114.000,00 |
| Administración | Servicios públicos | 32.400.000,00 | 31.752.000,00 (2026-09-30) | 31.428.000,00 | 31.671.000,00 |
| Comercial | Eventos | 18.900.000,00 | 18.522.000,00 (2026-09-30) | 17.460.000,00 | 18.495.000,00 |
| Comercial | Publicidad | 40.500.000,00 | 39.690.000,00 (2026-09-30) | 40.158.000,00 | 39.568.500,00 |
| Operaciones | Transporte | 42.120.000,00 | 41.277.600,00 (2026-07-15) | 46.782.000,00 | 46.696.500,00 |
| Personal | Nómina | 216.000.000,00 | 216.000.000,00 (2026-09-30) | 216.000.000,00 | 216.000.000,00 |
| Tecnología | Licencias | 49.680.000,00 | 48.686.400,00 (2026-09-30) | 49.586.400,00 | 48.529.800,00 |
| Tecnología | PRY-310 | 64.800.000,00 | 63.504.000,00 (2026-09-30) | 62.856.000,00 | 63.342.000,00 |

**Al ritmo:** el ejecutado más el mayor entre el promedio mensual por los meses que faltan y lo comprometido. **Al plan:** el ejecutado más lo que falta del aprobado según su distribución mensual.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿La entidad y el año presupuestal? → Generadora Eólica de Guanacaste (sintética), cédula jurídica 3101778341; presupuesto 2026 (sugerida desde la marca de la carpeta y presupuesto-2026/)
- ¿La versión aprobada y su acta? → Rige la más reciente de 10-aprobado/, la v2 del 2026-06-30, que nace del traslado del acta 05; la v1 la aprueba el acta 01 del 2026-01-20 (sugerida)
- ¿Las áreas y su responsable? → Administración, Comercial, Tecnología, Operaciones y Personal, según el mapeo; ningún documento nombra responsables: no encontrado (sugerida)
- ¿El mapeo de cuentas a líneas? → 00-referencia/mapeo-presupuesto.csv (sugerida)
- ¿Los umbrales? → Desviación 10 %, comprometido 95 %, proyección vencida a los 45 días, los del ejemplo; son configuración, no norma (sugerida)
- ¿Las fechas del comité de presupuesto? → Ninguna fecha futura en los documentos; el último comité fue el 2026-09-10 (acta 06): sin fechas (sugerida)
- ¿Dónde están las fichas PMO? → estado-pmo/records, con PRY-310.json, que cruza con la línea Tecnología · PRY-310 (sugerida)
- ¿Dónde guardo lo que voy encontrando? → estado-finanzas/3101778341-generadora-eolica-de-guanacaste-sintetica, el mismo estado que ya usa Clara (sugerida)
- ¿Acepta los términos? → Sí, José Francisco Ñáñez, 2026-10-06
- ¿Dejo la marca en la carpeta? → Ya está marcada desde el 2026-10-06; no se vuelve a marcar

## Fuentes

- `presupuesto-2026/30-proyecciones/proyeccion-operaciones-2026-07-15.csv`

---
La corrida quedó registrada como `2026-10-06-forecast-1` (4 hallazgos), con la salida completa en `corridas/salida-forecast.md`.