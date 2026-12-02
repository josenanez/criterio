# /criterio-compliance:compliance-scan 

Los términos están vigentes: versión 1.6, aceptados por José Francisco Ñáñez el 2026-10-06. Ningún archivo es nuevo, cambió o se borró desde la corrida anterior, así que no había un documento escrito nuevo que pasar a la ficha.

# Qué cambió en el cumplimiento · Constructora del Valle de Sula Sintética · periodo 2026-09

**Entidad:** Constructora del Valle de Sula Sintética (08010005824631) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Constanza, versión 1.9.1 · **Comando:** `compliance-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una obligación de la matriz pasó su fecha límite sin evidencia (`compliance_obligation_overdue`) | OB-09 · Reporte mensual de quejas: venció el 2026-10-05 y no hay evidencia en la ventana de su periodicidad | — | Ingrid Paz | 1 | `00-referencia/matriz-obligaciones.csv` fila 10 |
| 2 | El informe declara el cumplimiento del periodo y hay señales abiertas que ese estado no explica (`declared_compliance_vs_evidence`) | el informe declara el periodo cumplido (cumplimiento-2026-09/20-reportes/informe-cumplimiento-2026-09.md, línea 5) y hay 4 señales abiertas que ese estado no explica | — | — | — | `cumplimiento-2026-09/20-reportes/informe-cumplimiento-2026-09.md, línea 5` |
| 3 | Una norma registrada lleva más días de los configurados sin evaluación de impacto (`regulatory_change_unassessed`) | N-2026-05 · Circular sintética 005 de 2026: registrada el 2026-08-14, lleva 53 días sin evaluación de impacto | — | Mario Bográn | 53 | `30-normativa/registro-normativo.csv` fila 4 |
| 4 | Una obligación de cumplimiento de un contrato no está en la matriz (`contract_obligation_not_in_matrix`) | CTR-5001 · OBL-3 · Reporte de operaciones del periodo al oficial de cumplimiento: obligación de cumplimiento del contrato que la matriz no tiene | — | — | — | `contratos/CTR-5001-software-de-obras-de-sula-sintetica-s-de/10-contrato/contrato.md, cláusula 7` |
| 5 | Una obligación de la matriz no tiene responsable (`obligation_without_owner`) | OB-12 · Registro de conflictos de interés: no tiene responsable | — | — | — | `00-referencia/matriz-obligaciones.csv` fila 11 |

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿La carpeta de la entidad es legal/08010005824631-constructora-del-valle-de-sula-sintetica (única candidata, ya marcada)? → Sí (respuesta sugerida, sesión de prueba sin interfaz)
- ¿Entidad y país: Constructora del Valle de Sula Sintética, RTN 08010005824631, Honduras (HNL)? → Sí (respuesta sugerida, tomada de la marca y de la configuración de Fidel)
- ¿Periodo que se evalúa: 2026-09? → Sí (respuesta sugerida: último periodo con informe)
- ¿Plazo de respuesta del canal de denuncias: 15 días? → Sí (respuesta sugerida: valor por omisión, ningún documento lo fija)
- ¿Días para evaluar una norma nueva: 30? → Sí (respuesta sugerida: valor por omisión, ningún documento lo fija)
- ¿Las fichas de Fidel están en estado-legal/08010005824631-constructora-del-valle-de-sula-sintetica/contratos? → Sí (comprobada: 6 fichas CTR-5001 a CTR-5006)
- ¿El estado se guarda en estado-legal/08010005824631-constructora-del-valle-de-sula-sintetica? → Sí (respuesta sugerida, la misma de Fidel)
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez

## Fuentes

- `00-referencia/matriz-obligaciones.csv`
- `30-normativa/registro-normativo.csv`
- `contratos/CTR-5001-software-de-obras-de-sula-sintetica-s-de/10-contrato/contrato.md, cláusula 7`
- `cumplimiento-2026-09/20-reportes/informe-cumplimiento-2026-09.md, línea 5`

---

La corrida quedó registrada como `2026-10-06-compliance-scan-1`. Lo mostrado está en `estado-legal/08010005824631-constructora-del-valle-de-sula-sintetica/corridas/salida-compliance-scan.md`.