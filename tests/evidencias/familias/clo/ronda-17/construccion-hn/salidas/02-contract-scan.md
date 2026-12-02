# /criterio-legal:contract-scan 

El inventario marcó todos los documentos como nuevos porque no había un inventario anterior guardado. Revisé cada ficha del setup contra su contrato, otrosí, póliza y certificado: coinciden con los documentos y no las cambié. El motor no encontró problemas en las fichas.

# Qué cambió en los contratos · Constructora del Valle de Sula Sintética · al 2026-10-06

**Entidad:** Constructora del Valle de Sula Sintética (08010005824631) · **Fecha de corte:** 2026-10-06 · **Procesado:** 2026-10-06 · **Agente:** Fidel, versión 1.9.1 · **Comando:** `contract-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Quien firmó por la entidad no tenía facultad por el tipo o el monto según la matriz de atribuciones (`signed_without_authority`) | CTR-5001: Ingrid Paz firmó por 10,400,000.00 y la matriz de atribuciones no le da facultad para ese tipo y monto | 10,400,000.00 | — | — | `contratos/CTR-5001-software-de-obras-de-sula-sintetica-s-de/10-contrato/contrato.md` · `00-referencia/matriz-atribuciones.csv` fila 2 |
| 2 | Lo pagado supera el valor del contrato más sus otrosíes (`payments_over_value`) | CTR-5002: pagado 6,890,000.01 contra un valor de 6,500,000.00 con sus otrosíes | 390,000.01 | — | — | `10-registro/pagos-2026-09-30.csv` fila 6 · `10-registro/pagos-2026-09-30.csv` fila 7 · `contratos/CTR-5002-cementos-y-aceros-del-norte-sintetica-s/10-contrato/contrato.md` |
| 3 | Pasó la fecha límite del preaviso de un contrato con renovación automática sin una decisión registrada (`renewal_notice_missed`) | CTR-5001: el preaviso venció el 2026-10-01 sin decisión; el contrato se prorroga en sus términos el 2026-10-31 | — | — | 5 | `contratos/CTR-5001-software-de-obras-de-sula-sintetica-s-de/10-contrato/contrato.md` |
| 4 | La póliza aportada vence antes de lo que exige el contrato (`guarantee_expires_early`) | CTR-5001: la póliza de cumplimiento vence el 2026-12-31 y el contrato la exige hasta el 2027-02-28 | — | — | 59 | `contratos/CTR-5001-software-de-obras-de-sula-sintetica-s-de/20-garantias/poliza-cumplimiento.md` |
| 5 | Una obligación del contrato pasó su fecha sin evidencia (`contract_obligation_overdue`) | CTR-5004 · OBL-1 · Informe mensual de ejecución (agosto): venció el 2026-09-05 y no hay evidencia en 40-ejecucion/ | — | Licencias de Diseño Estructural Sintética, S. A. | 31 | `contratos/CTR-5004-licencias-de-diseno-estructural-sintetic/10-contrato/contrato.md, cláusula 5` |

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/matriz-atribuciones.csv`
- `10-registro/pagos-2026-09-30.csv`
- `contratos/CTR-5001-software-de-obras-de-sula-sintetica-s-de/10-contrato/contrato.md`
- `contratos/CTR-5001-software-de-obras-de-sula-sintetica-s-de/20-garantias/poliza-cumplimiento.md`
- `contratos/CTR-5002-cementos-y-aceros-del-norte-sintetica-s/10-contrato/contrato.md`
- `contratos/CTR-5004-licencias-de-diseno-estructural-sintetic/10-contrato/contrato.md, cláusula 5`

---

La corrida quedó registrada como `2026-10-06-contract-scan-1`. Lo mostrado está guardado en `estado-legal/08010005824631-constructora-del-valle-de-sula-sintetica/corridas/salida-contract-scan.md`.