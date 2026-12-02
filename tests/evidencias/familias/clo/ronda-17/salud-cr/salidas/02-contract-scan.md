# /criterio-legal:contract-scan 

Los términos siguen vigentes (versión 1.6, aceptados por José Francisco Ñáñez el 2026-10-06). No había un inventario anterior con qué comparar, así que los 63 documentos salieron como nuevos. Revisé las seis fichas contra sus contratos, otrosíes, pólizas y certificados, y todas coinciden; no hubo que corregir nada.

# Qué cambió en los contratos · Hospital Metropolitano de la Meseta Sintético · al 2026-10-06

**Entidad:** Hospital Metropolitano de la Meseta Sintético (3101845126) · **Fecha de corte:** 2026-10-06 · **Procesado:** 2026-10-06 · **Agente:** Fidel, versión 1.9.1 · **Comando:** `contract-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Quien firmó por la entidad no tenía facultad por el tipo o el monto según la matriz de atribuciones (`signed_without_authority`) | CTR-4902 · OT-1: Rodrigo Brenes firmó el otrosí que lleva el contrato a 286.000.000,00 sin facultad para ese monto | 182.000.000,00 | — | — | `contratos/CTR-4902-suministros-medicos-de-heredia-sintetica/10-contrato/otrosi-1.md` |
| 2 | Lo pagado supera el valor del contrato más sus otrosíes (`payments_over_value`) | CTR-4902: pagado 303.159.999,99 contra un valor de 286.000.000,00 con sus otrosíes | 17.159.999,99 | — | — | `10-registro/pagos-2026-09-30.csv` fila 6 · `10-registro/pagos-2026-09-30.csv` fila 7 · `contratos/CTR-4902-suministros-medicos-de-heredia-sintetica/10-contrato/contrato.md` |
| 3 | Pasó la fecha límite del preaviso de un contrato con renovación automática sin una decisión registrada (`renewal_notice_missed`) | CTR-4901: el preaviso venció el 2026-10-01 sin decisión; el contrato se prorroga en sus términos el 2026-10-31 | — | — | 5 | `contratos/CTR-4901-sistemas-de-historia-clinica-del-valle-s/10-contrato/contrato.md` |
| 4 | Una obligación del contrato pasó su fecha sin evidencia (`contract_obligation_overdue`) | CTR-4904 · OBL-1 · Informe mensual de ejecución (el de agosto): venció el 2026-09-05 y no hay evidencia en 40-ejecucion/ | — | Licencias de Imagenología Sintética S.A. | 31 | `contratos/CTR-4904-licencias-de-imagenologia-sintetica-s-a/10-contrato/contrato.md, cláusula 5` |
| 5 | El contrato exige una garantía y no hay póliza aportada (`guarantee_missing`) | CTR-4903: exige la garantía de calidad y no hay póliza aportada en 20-garantias/ | — | — | — | `contratos/CTR-4903-inmobiliaria-sabana-norte-sintetica-s-a/10-contrato/contrato.md, cláusula 9` |

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-registro/pagos-2026-09-30.csv`
- `contratos/CTR-4901-sistemas-de-historia-clinica-del-valle-s/10-contrato/contrato.md`
- `contratos/CTR-4902-suministros-medicos-de-heredia-sintetica/10-contrato/contrato.md`
- `contratos/CTR-4902-suministros-medicos-de-heredia-sintetica/10-contrato/otrosi-1.md`
- `contratos/CTR-4903-inmobiliaria-sabana-norte-sintetica-s-a/10-contrato/contrato.md, cláusula 9`
- `contratos/CTR-4904-licencias-de-imagenologia-sintetica-s-a/10-contrato/contrato.md, cláusula 5`

---

La corrida quedó registrada como `2026-10-06-contract-scan-1`. Lo que se mostró arriba quedó en `estado-legal/3101845126-hospital-metropolitano-de-la-meseta-sint/corridas/salida-contract-scan.md`.