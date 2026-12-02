# /criterio-legal:contract-scan 

Es la primera vez que corre contract-scan en esta entidad. Como no había un inventario anterior con qué comparar, todos los documentos aparecen como nuevos.

Revisé contra sus documentos las seis fichas de contrato que dejó `legal-setup` y coinciden, así que no corregí ninguna. El motor no señaló datos faltantes en las fichas.

# Qué cambió en los contratos · Petrolera de la Cuenca Neuquina Sintética · al 2026-10-06

**Entidad:** Petrolera de la Cuenca Neuquina Sintética (30716882043) · **Fecha de corte:** 2026-10-06 · **Procesado:** 2026-10-06 · **Agente:** Fidel, versión 1.9.1 · **Comando:** `contract-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Quien firmó por la entidad no tenía facultad por el tipo o el monto según la matriz de atribuciones (`signed_without_authority`) | CTR-5101: Lucía Ferreyra firmó por 96.000.000,00 y la matriz de atribuciones no le da facultad para ese tipo y monto | 96.000.000,00 | — | — | `contratos/CTR-5101-sistemas-scada-del-neuquen-sintetica-s-a/10-contrato/contrato.md` · `00-referencia/matriz-atribuciones.csv` fila 2 |
| 2 | Una obligación del contrato pasó su fecha sin evidencia (`contract_obligation_overdue`) | CTR-5104 · OBL-1 · Informe mensual de ejecución (agosto): venció el 2026-09-05 y no hay evidencia en 40-ejecucion/ | — | Licencias de Interpretación Sísmica Sintética S.A. | 31 | `contratos/CTR-5104-licencias-de-interpretacion-sismica-sint/10-contrato/contrato.md, cláusula 5` |
| 3 | La fecha límite del preaviso de no renovación de un contrato con renovación automática cae dentro de los días configurados (`notice_deadline_near`) | CTR-5104: el preaviso de no renovación vence el 2026-11-01, en 26 días, y nadie decidió | — | — | 26 | `contratos/CTR-5104-licencias-de-interpretacion-sismica-sint/10-contrato/contrato.md` |
| 4 | El contrato exige una garantía y no hay póliza aportada (`guarantee_missing`) | CTR-5103: exige la garantía de calidad y no hay póliza aportada en 20-garantias/ | — | — | — | `contratos/CTR-5103-equipos-de-perforacion-del-sur-sintetica/10-contrato/contrato.md, cláusula 9` |
| 5 | El valor o las fechas del registro no son los del documento (`register_differs_from_contract`) | CTR-5102: valor 72.000.000,00 en el registro y 60.000.000,00 en el documento | — | — | — | `10-registro/registro-contratos.csv` fila 3 · `contratos/CTR-5102-insumos-de-perforacion-patagonicos-sinte/10-contrato/contrato.md` |

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/matriz-atribuciones.csv`
- `10-registro/registro-contratos.csv`
- `contratos/CTR-5101-sistemas-scada-del-neuquen-sintetica-s-a/10-contrato/contrato.md`
- `contratos/CTR-5102-insumos-de-perforacion-patagonicos-sinte/10-contrato/contrato.md`
- `contratos/CTR-5103-equipos-de-perforacion-del-sur-sintetica/10-contrato/contrato.md, cláusula 9`
- `contratos/CTR-5104-licencias-de-interpretacion-sismica-sint/10-contrato/contrato.md`
- `contratos/CTR-5104-licencias-de-interpretacion-sismica-sint/10-contrato/contrato.md, cláusula 5`

---

La corrida quedó registrada como `2026-10-06-contract-scan-1`, con la salida en `estado-legal/30716882043-petrolera-de-la-cuenca-neuquina-sintetic/corridas/salida-contract-scan.md`.