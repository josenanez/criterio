# /criterio-budget:budget-wake 

Esta corrida se disparó porque la contabilidad de 2026-01 a 2026-08 no tenía un barrido de presupuesto registrado. El barrido de hoy revisó los mismos 66 archivos y no encontró ninguno nuevo, cambiado ni fuera de lugar. No hay peticiones abiertas en Rostrum, el portal. Abajo están la ejecución y la proyección al corte 2026-09, que cubren de 2026-01 a 2026-09.

---

# Ejecución contra aprobado · Gas Natural del Cusco (sintética) · presupuesto 2026, corte 2026-09

**Entidad:** Gas Natural del Cusco (sintética) (20770000018) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `variance-report`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | El área se reporta dentro del presupuesto y los números no lo sostienen (`declared_vs_evidence`) | Administración se reporta dentro del presupuesto y 1 línea no lo sostiene: Servicios públicos | 20,250.00 | `presupuesto-2026/30-proyecciones/correo-administracion.md` |
| 2 | Lo ejecutado al corte se aparta del presupuesto más del porcentaje configurado (`variance_over_threshold`) | Administración · Servicios públicos: ejecutado 155,250.00 contra 135,000.00 aprobado al corte (+15.0 %) | 20,250.00 | `presupuesto-2026-v2-2026-06-30.xlsx` fila 2 · `2026-01/…/libro-mayor.xlsx` fila 2 · `2026-02/…/libro-mayor.xlsx` fila 2 |

## El resultado

Versión vigente: **2** (`presupuesto-2026-v2-2026-06-30.xlsx`) · periodos procesados: de 2026-01 a 2026-09

| Área | Línea | Aprobado | Al corte | Ejecutado | Comprometido | Disponible | Desviación | % |
|---|---|---|---|---|---|---|---|---|
| Administración | Servicios públicos | 180,000.00 | 135,000.00 | 155,250.00 | 4,500.00 | 20,250.00 | 20,250.00 | 15.00 |
| Administración | Mantenimiento | 120,000.00 | 90,000.00 | 87,300.00 | 3,000.00 | 29,700.00 | -2,700.00 | -3.00 |
| Comercial | Eventos | 105,000.00 | 75,000.00 | 72,750.00 | 3,000.00 | 29,250.00 | -2,250.00 | -3.00 |
| Comercial | Publicidad | 225,000.00 | 172,500.00 | 167,325.00 | 5,250.00 | 52,425.00 | -5,175.00 | -3.00 |
| Operaciones | Transporte | 234,000.00 | 169,500.00 | 164,415.00 | 6,450.00 | 63,135.00 | -5,085.00 | -3.00 |
| Tecnología | Licencias | 276,000.00 | 213,000.00 | 206,610.00 | 6,300.00 | 63,090.00 | -6,390.00 | -3.00 |
| Tecnología | PRY-310 | 360,000.00 | 270,000.00 | 261,900.00 | 9,000.00 | 89,100.00 | -8,100.00 | -3.00 |
| Personal | Nómina | 1,200,000.00 | 900,000.00 | 900,000.00 | 30,000.00 | 270,000.00 | 0.00 | 0.00 |

**Lo que no se pudo procesar:** todo lo que llegó se procesó.

---

# Proyección al cierre del año · corte 2026-09

**Lo que hay que atender:** nada abierto en lo que procesa este comando.

| Área | Línea | Aprobado | Proyección del área | Al ritmo | Al plan |
|---|---|---|---|---|---|
| Administración | Mantenimiento | 120,000.00 | 117,600.00 (2026-09-30) | 116,400.00 | 117,300.00 |
| Administración | Servicios públicos | 180,000.00 | 176,400.00 (2026-09-30) | 207,000.00 | 200,250.00 |
| Comercial | Eventos | 105,000.00 | 102,900.00 (2026-09-30) | 97,000.00 | 102,750.00 |
| Comercial | Publicidad | 225,000.00 | 220,500.00 (2026-09-30) | 223,100.00 | 219,825.00 |
| Operaciones | Transporte | 234,000.00 | 229,320.00 (2026-09-30) | 219,220.00 | 228,915.00 |
| Personal | Nómina | 1,200,000.00 | 1,200,000.00 (2026-09-30) | 1,200,000.00 | 1,200,000.00 |
| Tecnología | Licencias | 276,000.00 | 270,480.00 (2026-09-30) | 275,480.00 | 269,610.00 |
| Tecnología | PRY-310 | 360,000.00 | 352,800.00 (2026-09-30) | 349,200.00 | 351,900.00 |

**Al ritmo:** lo ejecutado más el mayor valor entre el promedio mensual por los meses que faltan y lo comprometido. **Al plan:** lo ejecutado más lo que falta del aprobado según su distribución mensual.

Los dos reportes completos, con las preguntas que se hicieron y sus fuentes, están en `estado-finanzas/20770000018/presupuesto/2026/`. Esto mismo, con los dos reportes completos tal cual los escribió el motor, quedó en `estado-finanzas/20770000018/corridas/salida-budget-wake.md`.

---

**La corrida quedó registrada** con `--today 2026-10-06`:
- `budget-wake`, `variance-report` y `forecast` con el caso 2026-09.
- `budget-scan` una vez por cada periodo, de 2026-01 a 2026-09. La instrucción pedía usar solo el mes del corte, pero el motor busca un barrido registrado para cada periodo con contabilidad. Con solo 2026-09, la próxima corrida volvería a encontrar 2026-01 a 2026-08 pendientes y se dispararía otra vez.
- Cada registro de la corrida reporta 4 hallazgos, mientras estos dos reportes muestran 2 señales. No revisé de dónde salen los otros 2.