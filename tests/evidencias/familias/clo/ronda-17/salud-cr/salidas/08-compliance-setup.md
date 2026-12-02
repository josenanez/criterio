# /criterio-compliance:compliance-setup legal/3101845126-hospital-metropolitano-de-la-meseta-sint

Soy Constanza. Pongo cada obligación de tu matriz al lado de su evidencia, todos los días y no solo el de la auditoría.

**Carpeta:** encontré una sola candidata, `legal/3101845126-hospital-metropolitano-de-la-meseta-sint`. Ya tenía la marca `_CRITERIO_LEGAL.txt` (Hospital Metropolitano de la Meseta Sintético, cédula jurídica 3101845126). Tiene `00-referencia/`, `10-registro/`, `20-politicas/`, `30-normativa/` y `40-canal/`, además de 6 contratos y 3 periodos de cumplimiento. Tomé la respuesta sugerida: sí, esa carpeta.

Procesé 63 documentos. La estructura está completa y no hay nada fuera de lugar ni ilegible. La matriz tiene 12 obligaciones (OB-01 a OB-12) y a OB-12 le falta el responsable.

**Respuestas que tomé de los documentos:**
- **Entidad:** Hospital Metropolitano de la Meseta Sintético, 3101845126, Costa Rica, en colones (CRC).
- **Periodo:** 2026-09, el último que tiene informe de cumplimiento.
- **Plazos:** 15 días para responder en el canal de denuncias y 30 días para evaluar una norma nueva, iguales a la configuración de Fidel.
- **Fichas de Fidel:** están en `estado-legal/3101845126-hospital-metropolitano-de-la-meseta-sint/contratos` (CTR-4901 a CTR-4906). Comprobé que existen.
- **Dónde guardo lo que encuentro:** en `estado-legal/3101845126-hospital-metropolitano-de-la-meseta-sint`.
- **Marca:** la carpeta ya estaba marcada, así que no la volví a marcar.

**Términos (versión 1.6):**
> Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

José Francisco Ñáñez los aceptó el 2026-10-06. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-compliance-1.9.1-2026-10-06.md` y en el `.pdf` del mismo nombre. La configuración quedó en `.criterio/cumplimiento/3101845126/config.json`.

El informe de septiembre declara el periodo «con observaciones», y el motor encontró 5 señales:

---

# Estado del cumplimiento · Hospital Metropolitano de la Meseta Sintético · periodo 2026-09

**Entidad:** Hospital Metropolitano de la Meseta Sintético (3101845126) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Constanza, versión 1.9.1 · **Comando:** `compliance-status`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una obligación de la matriz pasó su fecha límite sin evidencia (`compliance_obligation_overdue`) | OB-09 · Reporte mensual de quejas: venció el 2026-10-05 y no hay evidencia en la ventana de su periodicidad | — | Natalia Campos | 1 | `00-referencia/matriz-obligaciones.csv` fila 10 |
| 2 | Una obligación figura cumplida y ninguna evidencia la sostiene (`compliance_done_without_evidence`) | OB-10 · Declaración mensual de origen de fondos: figura cumplida y no hay evidencia que empiece por OB-10 | — | Rodrigo Brenes | — | `00-referencia/matriz-obligaciones.csv` fila 11 |
| 3 | Una obligación de cumplimiento de un contrato no está en la matriz (`contract_obligation_not_in_matrix`) | CTR-4901 · OBL-3 · Reporte de operaciones al oficial de cumplimiento: obligación de cumplimiento del contrato que la matriz no tiene | — | — | — | `contratos/CTR-4901-sistemas-de-historia-clinica-del-valle-s/10-contrato/contrato.md, cláusula 7` |
| 4 | La evidencia más reciente de una obligación periódica es de antes de su ventana (`compliance_evidence_stale`) | OB-11 · Monitoreo mensual de listas restrictivas: la última evidencia es de 2026-07; el ciclo anterior no tiene | — | Natalia Campos | — | `00-referencia/matriz-obligaciones.csv` fila 12 |
| 5 | Una obligación de la matriz no tiene responsable (`obligation_without_owner`) | OB-12 · Registro de conflictos de interés: no tiene responsable | — | — | — | `00-referencia/matriz-obligaciones.csv` fila 13 |

## El resultado

**Estado declarado:** con observaciones (`cumplimiento-2026-09/20-reportes/informe-cumplimiento-2026-09.md, «Estado del periodo»`) · **Avance con evidencia:** 61,54 % (ponderado por criticidad)

| Id | Obligación | Fuente | Responsable | Vence | Estado | Evidencia |
|---|---|---|---|---|---|---|
| OB-09 | Reporte mensual de quejas | Política P-02 | Natalia Campos | 2026-10-05 | vencida | — |
| OB-06 | Reporte de operaciones del contratista de tecnología | Política P-01 | Rodrigo Brenes | 2026-10-05 | cumplida con evidencia | `cumplimiento-2026-09/10-evidencias/OB-06_reporte-de-operaciones-del-contratista-d-2026-09.md` |
| OB-01 | Reporte mensual de operaciones al supervisor | N-2026-01 · Resolución sintética 001 de 2026 | Rodrigo Brenes | 2026-10-10 | cumplida con evidencia | `cumplimiento-2026-09/10-evidencias/OB-01_reporte-mensual-de-operaciones-al-superv-2026-09.md` |
| OB-03 | Informe trimestral del comité de riesgos | Política P-01 | Valeria Montero | 2026-10-20 | cumplida con evidencia | `cumplimiento-2026-09/10-evidencias/OB-03_informe-trimestral-del-comite-de-riesgos-2026-09.md` |
| OB-10 | Declaración mensual de origen de fondos | Política P-04 | Rodrigo Brenes | 2026-10-25 | cumplida sin evidencia | — |
| OB-11 | Monitoreo mensual de listas restrictivas | Política P-04 | Natalia Campos | 2026-10-25 | en plazo | — |
| OB-04 | Certificación anual de la junta | Estatutos, artículo 40 | Valeria Montero | 2026-12-31 | en plazo | — |
| OB-02 | Conciliación de la base de clientes vinculados | Política P-02 | Rodrigo Brenes | 2026-10-07 | cumplida con evidencia | `cumplimiento-2026-09/10-evidencias/OB-02_conciliacion-de-la-base-de-clientes-vinc-2026-09.md` |
| OB-08 | Actualización de datos de proveedores críticos | Política P-04 | Natalia Campos | 2026-10-08 | cumplida con evidencia | `cumplimiento-2026-09/10-evidencias/OB-08_actualizacion-de-datos-de-proveedores-cr-2026-09.md` |
| OB-07 | Revisión semestral de la matriz de riesgos | Política P-01 | Valeria Montero | 2026-10-30 | cumplida con evidencia | `cumplimiento-2026-07/10-evidencias/OB-07_revision-semestral-de-la-matriz-de-riesg-2026-07.md` |
| OB-05 | Capacitación mensual del personal nuevo | Política P-03 | Natalia Campos | 2026-10-20 | en plazo | — |
| OB-12 | Registro de conflictos de interés | Política P-03 | — | 2026-10-10 | cumplida con evidencia | `cumplimiento-2026-09/10-evidencias/OB-12_registro-de-conflictos-de-interes-2026-09.md` |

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

**Cuándo vuelvo:** sin reloj. La tarea programada necesita un sí explícito y en esta sesión nadie respondió, así que no la creé. Para correrla a mano: `/criterio-compliance:compliance-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.

_La salida quedó guardada en `estado-legal/3101845126-hospital-metropolitano-de-la-meseta-sint/corridas/salida-compliance-setup.md` y la corrida quedó registrada como `2026-10-06-compliance-setup-1`._