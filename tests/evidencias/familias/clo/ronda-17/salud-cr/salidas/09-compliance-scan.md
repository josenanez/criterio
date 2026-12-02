# /criterio-compliance:compliance-scan 

No llegó ningún archivo nuevo ni cambiado desde la última vez, así que no hubo nada nuevo que pasar a la ficha. Esto es lo que sigue abierto en el periodo:

# Qué cambió en el cumplimiento · Hospital Metropolitano de la Meseta Sintético · periodo 2026-09

**Entidad:** Hospital Metropolitano de la Meseta Sintético (3101845126) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Constanza, versión 1.9.1 · **Comando:** `compliance-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una obligación de la matriz pasó su fecha límite sin evidencia (`compliance_obligation_overdue`) | OB-09 · Reporte mensual de quejas: venció el 2026-10-05 y no hay evidencia en la ventana de su periodicidad | — | Natalia Campos | 1 | `00-referencia/matriz-obligaciones.csv` fila 10 |
| 2 | Una obligación figura cumplida y ninguna evidencia la sostiene (`compliance_done_without_evidence`) | OB-10 · Declaración mensual de origen de fondos: figura cumplida y no hay evidencia que empiece por OB-10 | — | Rodrigo Brenes | — | `00-referencia/matriz-obligaciones.csv` fila 11 |
| 3 | Una obligación de cumplimiento de un contrato no está en la matriz (`contract_obligation_not_in_matrix`) | CTR-4901 · OBL-3 · Reporte de operaciones al oficial de cumplimiento: obligación de cumplimiento del contrato que la matriz no tiene | — | — | — | `contratos/CTR-4901-sistemas-de-historia-clinica-del-valle-s/10-contrato/contrato.md, cláusula 7` |
| 4 | La evidencia más reciente de una obligación periódica es de antes de su ventana (`compliance_evidence_stale`) | OB-11 · Monitoreo mensual de listas restrictivas: la última evidencia es de 2026-07; el ciclo anterior no tiene | — | Natalia Campos | — | `00-referencia/matriz-obligaciones.csv` fila 12 |
| 5 | Una obligación de la matriz no tiene responsable (`obligation_without_owner`) | OB-12 · Registro de conflictos de interés: no tiene responsable | — | — | — | `00-referencia/matriz-obligaciones.csv` fila 13 |

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Trabajo sobre la carpeta legal/3101845126-hospital-metropolitano-de-la-meseta-sint (la marcada con _CRITERIO_LEGAL.txt)? → Sí (respuesta sugerida, sesión de prueba sin interfaz)
- ¿La entidad es Hospital Metropolitano de la Meseta Sintético, cédula jurídica 3101845126, Costa Rica (CRC)? → Sí, según la marca de la carpeta y la configuración de Fidel (respuesta sugerida)
- ¿El periodo que se evalúa es 2026-09? → Sí: es el último periodo con informe de cumplimiento (respuesta sugerida)
- ¿Plazo de respuesta del canal de denuncias: 15 días? → Sí, el valor por omisión, igual al de la configuración de Fidel (respuesta sugerida)
- ¿Días para evaluar una norma nueva: 30? → Sí, el valor por omisión, igual al de la configuración de Fidel (respuesta sugerida)
- ¿Las fichas de Fidel están en estado-legal/3101845126-hospital-metropolitano-de-la-meseta-sint/contratos? → Sí: allí están CTR-4901 a CTR-4906 (respuesta sugerida)
- ¿Guardo lo que encuentro en estado-legal/3101845126-hospital-metropolitano-de-la-meseta-sint? → Sí, el mismo estado compartido con Fidel (respuesta sugerida)
- ¿Acepta los términos 1.6 de Criterio para Constanza? → Sí, José Francisco Ñáñez, 2026-10-06

## Fuentes

- `00-referencia/matriz-obligaciones.csv`
- `contratos/CTR-4901-sistemas-de-historia-clinica-del-valle-s/10-contrato/contrato.md, cláusula 7`

---

La corrida quedó registrada como `2026-10-06-compliance-scan-1`. Lo que se le mostró a la persona está en `<espacio>/estado-legal/3101845126-hospital-metropolitano-de-la-meseta-sint/corridas/salida-compliance-scan.md`.