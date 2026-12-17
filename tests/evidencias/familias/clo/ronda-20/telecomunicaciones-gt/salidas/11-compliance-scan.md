# /criterio-compliance:compliance-scan 

Sin archivos nuevos, cambiados ni borrados desde la corrida anterior (63 documentos). El registro normativo es una tabla y la procesa el motor, así que no había boletín que extraer. La pregunta de la marca `_CRITERIO_LEGAL.txt` se respondió No. La de plazos de debida diligencia quedó sin respuesta.

Los términos (v1.6) ya estaban vigentes y aceptados, así que no hubo que registrar nada.

# Qué cambió en el cumplimiento · Operador de Telecomunicaciones del Altiplano Sintético · periodo 2026-09

**Entidad:** Operador de Telecomunicaciones del Altiplano Sintético (6638401K) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Constanza, versión 2.2.3 · **Comando:** `compliance-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una obligación de la matriz pasó su fecha límite sin evidencia (`compliance_obligation_overdue`) | OB-09 · Reporte mensual de quejas: venció el 2026-10-05 y no hay evidencia en la ventana de su periodicidad | — | Mónica Ralda | 1 | `00-referencia/matriz-obligaciones.csv` fila 10 |
| 2 | Una obligación figura cumplida y ninguna evidencia la sostiene (`compliance_done_without_evidence`) | OB-10 · Declaración mensual de origen de fondos: figura cumplida y no hay evidencia que empiece por OB-10 | — | Luis Pérez Ajú | — | `00-referencia/matriz-obligaciones.csv` fila 11 |
| 3 | Una obligación de cumplimiento de un contrato no está en la matriz (`contract_obligation_not_in_matrix`) | CTR-5201 · OBL-3 · Reporte de operaciones del periodo al oficial de cumplimiento: obligación de cumplimiento del contrato que la matriz no tiene | — | — | — | `contratos/CTR-5201-torres-y-sitios-de-guatemala-sintetica-s/10-contrato/contrato.md, cláusula 7` |
| 4 | La evidencia más reciente de una obligación periódica es de antes de su ventana (`compliance_evidence_stale`) | OB-11 · Monitoreo mensual de listas restrictivas: la última evidencia es de 2026-07; el ciclo anterior no tiene | — | Mónica Ralda | — | `00-referencia/matriz-obligaciones.csv` fila 12 |
| 5 | Una obligación de la matriz no tiene responsable (`obligation_without_owner`) | OB-12 · Registro de conflictos de interés: no tiene responsable | — | — | — | `00-referencia/matriz-obligaciones.csv` fila 13 |

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Dejo la marca _CRITERIO_LEGAL.txt en la carpeta de documentos? → No (sesión de prueba sin interfaz; no se escribe dentro de los documentos sin un sí)
- ¿Qué plazos de debida diligencia se configuran? → None

## Fuentes

- `00-referencia/matriz-obligaciones.csv`
- `contratos/CTR-5201-torres-y-sitios-de-guatemala-sintetica-s/10-contrato/contrato.md, cláusula 7`

La corrida quedó registrada como `2026-10-06-compliance-scan-1` con 5 hallazgos. La salida está en `estado-legal/6638401K-operador-de-telecomunicaciones-del-altip/corridas/salida-compliance-scan.md`.