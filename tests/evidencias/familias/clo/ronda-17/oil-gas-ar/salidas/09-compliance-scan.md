# /criterio-compliance:compliance-scan 

Desde la corrida anterior no llegaron archivos nuevos ni cambiados (el inventario tiene 60 documentos). La ficha del periodo ya tenía lo que declara el informe. El registro normativo es una tabla, así que lo procesa el motor.

# Qué cambió en el cumplimiento · Petrolera de la Cuenca Neuquina Sintética · periodo 2026-09

**Entidad:** Petrolera de la Cuenca Neuquina Sintética (30716882043) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Constanza, versión 1.9.1 · **Comando:** `compliance-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una obligación de la matriz pasó su fecha límite sin evidencia (`compliance_obligation_overdue`) | OB-09 · Reporte mensual de quejas: venció el 2026-10-05 y no hay evidencia en la ventana de su periodicidad | — | Lucía Ferreyra | 1 | `00-referencia/matriz-obligaciones.csv` fila 10 |
| 2 | El informe declara el cumplimiento del periodo y hay señales abiertas que ese estado no explica (`declared_compliance_vs_evidence`) | el informe declara el periodo cumplido (cumplimiento-2026-09/20-reportes/informe-cumplimiento-2026-09.md, línea 5 («Estado del periodo: cumplido»); presenta Martín Sosa, oficial de cumplimiento, línea 3) y hay 4 señales abiertas que ese estado no explica | — | — | — | `cumplimiento-2026-09/20-reportes/informe-cumplimiento-2026-09.md, línea 5 («Estado del periodo: cumplido»); presenta Martín Sosa, oficial de cumplimiento, línea 3` |
| 3 | Una norma registrada lleva más días de los configurados sin evaluación de impacto (`regulatory_change_unassessed`) | N-2026-05 · Circular sintética 005 de 2026: registrada el 2026-08-14, lleva 53 días sin evaluación de impacto | — | Martín Sosa | 53 | `30-normativa/registro-normativo.csv` fila 4 |
| 4 | Una obligación de cumplimiento de un contrato no está en la matriz (`contract_obligation_not_in_matrix`) | CTR-5101 · OBL-3 · Reporte de operaciones al oficial de cumplimiento: obligación de cumplimiento del contrato que la matriz no tiene | — | — | — | `contratos/CTR-5101-sistemas-scada-del-neuquen-sintetica-s-a/10-contrato/contrato.md, cláusula 7` |
| 5 | Una obligación de la matriz no tiene responsable (`obligation_without_owner`) | OB-12 · Registro de conflictos de interés: no tiene responsable | — | — | — | `00-referencia/matriz-obligaciones.csv` fila 11 |

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿La entidad es Petrolera de la Cuenca Neuquina Sintética, CUIT 30716882043, en Argentina (ARS)? → Sí (respuesta sugerida a partir de la carpeta y de la configuración de Fidel)
- ¿El periodo que se evalúa es 2026-09? → Sí (último periodo con informe de cumplimiento)
- ¿Plazo de respuesta del canal de denuncias? → 15 días (valor por omisión; ningún documento fija otro)
- ¿Días para evaluar una norma nueva? → 30 días (valor por omisión; ningún documento fija otro)
- ¿Las fichas de Fidel están en estado-legal/30716882043-petrolera-de-la-cuenca-neuquina-sintetic/contratos? → Sí (comprobado: hay fichas CTR-*.json)
- ¿El estado se guarda en estado-legal/30716882043-petrolera-de-la-cuenca-neuquina-sintetic? → Sí (la misma que usa Fidel)
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-10-06
- ¿Dejo _CRITERIO_LEGAL.txt en la carpeta? → Sí (respuesta sugerida)

## Fuentes

- `00-referencia/matriz-obligaciones.csv`
- `30-normativa/registro-normativo.csv`
- `contratos/CTR-5101-sistemas-scada-del-neuquen-sintetica-s-a/10-contrato/contrato.md, cláusula 7`
- `cumplimiento-2026-09/20-reportes/informe-cumplimiento-2026-09.md, línea 5 («Estado del periodo: cumplido»); presenta Martín Sosa, oficial de cumplimiento, línea 3`

---

La corrida quedó registrada como `2026-10-06-compliance-scan-1`, con 5 hallazgos. Lo que se mostró arriba está guardado en `estado-legal/30716882043-petrolera-de-la-cuenca-neuquina-sintetic/corridas/salida-compliance-scan.md`.