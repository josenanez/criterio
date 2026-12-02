# /criterio-compliance:compliance-setup legal/30716882043-petrolera-de-la-cuenca-neuquina-sintetic

Soy Constanza. Pongo cada obligación de tu matriz al lado de su evidencia, todos los días y no solo el de la auditoría.

**Carpeta:** encontré una sola candidata, `legal/30716882043-petrolera-de-la-cuenca-neuquina-sintetic`. Tiene `00-referencia/`, `10-registro/`, `20-politicas/`, `30-normativa/` y `40-canal/`, 6 contratos y 3 periodos de cumplimiento (2026-07, 2026-08 y 2026-09). Tomé esa, que era la respuesta sugerida. Procesé 60 documentos y ninguno estaba fuera de lugar ni ilegible.

**Matriz:** procesé `00-referencia/matriz-obligaciones.csv`, que tiene 10 obligaciones (OB-01 a OB-09 y OB-12). A OB-12 le falta el responsable y no lo completé.

**Preguntas** (tomé la respuesta sugerida en cada una):
1. **Entidad:** Petrolera de la Cuenca Neuquina Sintética, CUIT 30716882043, Argentina, en pesos argentinos. Es la misma que ya tiene configurada Fidel.
2. **Periodo:** 2026-09, el último con informe de cumplimiento.
3. **Plazo de respuesta del canal de denuncias:** 15 días. Es el valor por omisión, porque ningún documento fija otro.
4. **Días para evaluar una norma nueva:** 30 días, también por omisión.
5. **Fichas de Fidel:** están en `estado-legal/30716882043-petrolera-de-la-cuenca-neuquina-sintetic/contratos`. Comprobé que la carpeta existe y tiene fichas.
6. **Dónde guardo lo que encuentro:** en `estado-legal/30716882043-petrolera-de-la-cuenca-neuquina-sintetic`.
7. **Términos 1.6:**
   > Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

   Los aceptó José Francisco Ñáñez el 2026-10-06.
8. **Marca `_CRITERIO_LEGAL.txt` en la carpeta:** sí.

**Listo:**
- **Configuración:** `.criterio/cumplimiento/30716882043/config.json`.
- **Comprobante de los términos:** `.criterio/terminos/aceptacion-criterio-compliance-1.9.1-2026-10-06.md` y su `.pdf`.
- **Marca:** quedó en la carpeta de documentos.

El informe de septiembre declara el periodo «cumplido». Lo registré en la ficha del periodo con su cita, separado de lo que muestra la evidencia. El cálculo también encontró una norma sin evaluar que este reporte no incluye; la ves con `/criterio-compliance:regulatory-watch`.

# Estado del cumplimiento · Petrolera de la Cuenca Neuquina Sintética · periodo 2026-09

**Entidad:** Petrolera de la Cuenca Neuquina Sintética (30716882043) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Constanza, versión 1.9.1 · **Comando:** `compliance-status`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una obligación de la matriz pasó su fecha límite sin evidencia (`compliance_obligation_overdue`) | OB-09 · Reporte mensual de quejas: venció el 2026-10-05 y no hay evidencia en la ventana de su periodicidad | — | Lucía Ferreyra | 1 | `00-referencia/matriz-obligaciones.csv` fila 10 |
| 2 | El informe declara el cumplimiento del periodo y hay señales abiertas que ese estado no explica (`declared_compliance_vs_evidence`) | el informe declara el periodo cumplido (cumplimiento-2026-09/20-reportes/informe-cumplimiento-2026-09.md, línea 5 («Estado del periodo: cumplido»); presenta Martín Sosa, oficial de cumplimiento, línea 3) y hay 4 señales abiertas que ese estado no explica | — | — | — | `cumplimiento-2026-09/20-reportes/informe-cumplimiento-2026-09.md, línea 5 («Estado del periodo: cumplido»); presenta Martín Sosa, oficial de cumplimiento, línea 3` |
| 3 | Una obligación de cumplimiento de un contrato no está en la matriz (`contract_obligation_not_in_matrix`) | CTR-5101 · OBL-3 · Reporte de operaciones al oficial de cumplimiento: obligación de cumplimiento del contrato que la matriz no tiene | — | — | — | `contratos/CTR-5101-sistemas-scada-del-neuquen-sintetica-s-a/10-contrato/contrato.md, cláusula 7` |
| 4 | Una obligación de la matriz no tiene responsable (`obligation_without_owner`) | OB-12 · Registro de conflictos de interés: no tiene responsable | — | — | — | `00-referencia/matriz-obligaciones.csv` fila 11 |

## El resultado

**Estado declarado:** cumplido (`cumplimiento-2026-09/20-reportes/informe-cumplimiento-2026-09.md, línea 5 («Estado del periodo: cumplido»); presenta Martín Sosa, oficial de cumplimiento, línea 3`) · **Avance con evidencia:** 72,73 % (ponderado por criticidad)

| Id | Obligación | Fuente | Responsable | Vence | Estado | Evidencia |
|---|---|---|---|---|---|---|
| OB-09 | Reporte mensual de quejas | Política P-02 | Lucía Ferreyra | 2026-10-05 | vencida | — |
| OB-06 | Reporte de operaciones del contratista de tecnología | Política P-01 | Martín Sosa | 2026-10-05 | cumplida con evidencia | `cumplimiento-2026-09/10-evidencias/OB-06_reporte-de-operaciones-del-contratista-d-2026-09.md` |
| OB-01 | Reporte mensual de operaciones al supervisor | N-2026-01 · Resolución sintética 001 de 2026 | Martín Sosa | 2026-10-10 | cumplida con evidencia | `cumplimiento-2026-09/10-evidencias/OB-01_reporte-mensual-de-operaciones-al-superv-2026-09.md` |
| OB-03 | Informe trimestral del comité de riesgos | Política P-01 | Florencia Acosta | 2026-10-20 | cumplida con evidencia | `cumplimiento-2026-09/10-evidencias/OB-03_informe-trimestral-del-comite-de-riesgos-2026-09.md` |
| OB-04 | Certificación anual de la junta | Estatutos, artículo 40 | Florencia Acosta | 2026-12-31 | en plazo | — |
| OB-02 | Conciliación de la base de clientes vinculados | Política P-02 | Martín Sosa | 2026-10-07 | cumplida con evidencia | `cumplimiento-2026-09/10-evidencias/OB-02_conciliacion-de-la-base-de-clientes-vinc-2026-09.md` |
| OB-08 | Actualización de datos de proveedores críticos | Política P-04 | Lucía Ferreyra | 2026-10-08 | cumplida con evidencia | `cumplimiento-2026-09/10-evidencias/OB-08_actualizacion-de-datos-de-proveedores-cr-2026-09.md` |
| OB-07 | Revisión semestral de la matriz de riesgos | Política P-01 | Florencia Acosta | 2026-10-30 | cumplida con evidencia | `cumplimiento-2026-07/10-evidencias/OB-07_revision-semestral-de-la-matriz-de-riesg-2026-07.md` |
| OB-05 | Capacitación mensual del personal nuevo | Política P-03 | Lucía Ferreyra | 2026-10-20 | en plazo | — |
| OB-12 | Registro de conflictos de interés | Política P-03 | — | 2026-10-10 | cumplida con evidencia | `cumplimiento-2026-09/10-evidencias/OB-12_registro-de-conflictos-de-interes-2026-09.md` |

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
- `contratos/CTR-5101-sistemas-scada-del-neuquen-sintetica-s-a/10-contrato/contrato.md, cláusula 7`
- `cumplimiento-2026-09/20-reportes/informe-cumplimiento-2026-09.md, línea 5 («Estado del periodo: cumplido»); presenta Martín Sosa, oficial de cumplimiento, línea 3`

---

**El reloj:** podía programar que Constanza revise sola lo que toca cada día hábil a las 7:00. Crear esa tarea exige un sí explícito y en esta prueba nadie puede darlo, así que no la creé. Para correrla a mano: `/criterio-compliance:compliance-wake`.

**Cuándo vuelvo:** sin reloj.

La corrida quedó registrada como `2026-10-06-compliance-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.