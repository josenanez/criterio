# /criterio-budget:forecast 

Términos vigentes (registrados a nombre de José Francisco Ñáñez, 2026-10-06). Corte 2026-09, con el motor llamado con `--today 2026-10-06`. Dos proyecciones calculadas, al ritmo y al plan, junto a la de cada área. Ninguna es la correcta por definición.

# Proyección al cierre del año · Gas Natural del Cusco (sintética) · presupuesto 2026, corte 2026-09

**Entidad:** Gas Natural del Cusco (sintética) (20770000018) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `forecast`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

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

**Al ritmo:** el ejecutado más el mayor entre el promedio mensual por los meses que faltan y lo comprometido. **Al plan:** el ejecutado más lo que falta del aprobado según su distribución mensual.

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

- Sin documentos citados.

---
Corrida registrada: `2026-10-06-forecast-1`, con 4 hallazgos según el motor. La salida quedó en `estado-finanzas/20770000018/corridas/salida-forecast.md`.

Una aclaración: en el reporte tal cual, copiado del motor, "Lo que hay que atender" dice "Nada abierto". La nota que pasé a la corrida habla de áreas sobre lo aprobado y de proyecciones vencidas, y el motor registró 4 hallazgos. Esa nota no sale del reporte. Yo no calculé nada que la respalde.