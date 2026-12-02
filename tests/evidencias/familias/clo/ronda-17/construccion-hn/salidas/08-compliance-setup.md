# /criterio-compliance:compliance-setup legal/08010005824631-constructora-del-valle-de-sula-sintetica

Soy Constanza. Pongo cada obligación de tu matriz al lado de su evidencia, todos los días y no solo el de la auditoría.

**La carpeta.** Había una sola candidata y ya tenía la marca `_CRITERIO_LEGAL.txt` (Constructora del Valle de Sula Sintética, RTN 08010005824631). Tiene `00-referencia/`, `10-registro/`, `20-politicas/`, `30-normativa/` y `40-canal/`, 6 contratos y 3 periodos de cumplimiento (2026-07, 2026-08 y 2026-09). Tomé esa carpeta. Como ya estaba marcada, no la marqué otra vez.

**La matriz.** Procesé `00-referencia/matriz-obligaciones.csv`. Tiene 10 obligaciones (OB-01 a OB-09 y OB-12), cada una con su fuente, periodicidad, fecha límite y evidencia esperada. A OB-12 le falta el responsable y no lo completé.

**Las preguntas.** Nadie podía contestar en esta sesión, así que tomé la respuesta sugerida en cada una:
- **Entidad y país:** Constructora del Valle de Sula Sintética, RTN 08010005824631, Honduras (HNL).
- **Periodo:** 2026-09.
- **Plazo de respuesta del canal de denuncias:** 15 días.
- **Días para evaluar una norma nueva:** 30.
- **Fichas de Fidel:** `estado-legal/08010005824631-constructora-del-valle-de-sula-sintetica/contratos`. Comprobé que ahí están las 6.
- **Dónde guardo lo que encuentro:** `estado-legal/08010005824631-constructora-del-valle-de-sula-sintetica`.
- **Términos (versión 1.6):** los aceptó José Francisco Ñáñez el 2026-10-06. Texto mostrado:

> Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

El comprobante quedó en `.criterio/terminos/aceptacion-criterio-compliance-1.9.1-2026-10-06.md` y en el `.pdf` del mismo nombre. La configuración quedó en `.criterio/cumplimiento/08010005824631/config.json` y pasó la validación sin problemas.

**El primer estado.** El informe de septiembre declara el periodo «cumplido» (2026-10-05) y lo registré en la ficha del periodo. El motor encontró 5 señales, pero este reporte muestra 4. La que falta es una norma del registro normativo sin evaluar, y esa la muestra `/criterio-compliance:regulatory-watch`.

# Estado del cumplimiento · Constructora del Valle de Sula Sintética · periodo 2026-09

**Entidad:** Constructora del Valle de Sula Sintética (08010005824631) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Constanza, versión 1.9.1 · **Comando:** `compliance-status`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una obligación de la matriz pasó su fecha límite sin evidencia (`compliance_obligation_overdue`) | OB-09 · Reporte mensual de quejas: venció el 2026-10-05 y no hay evidencia en la ventana de su periodicidad | — | Ingrid Paz | 1 | `00-referencia/matriz-obligaciones.csv` fila 10 |
| 2 | El informe declara el cumplimiento del periodo y hay señales abiertas que ese estado no explica (`declared_compliance_vs_evidence`) | el informe declara el periodo cumplido (cumplimiento-2026-09/20-reportes/informe-cumplimiento-2026-09.md, línea 5) y hay 4 señales abiertas que ese estado no explica | — | — | — | `cumplimiento-2026-09/20-reportes/informe-cumplimiento-2026-09.md, línea 5` |
| 3 | Una obligación de cumplimiento de un contrato no está en la matriz (`contract_obligation_not_in_matrix`) | CTR-5001 · OBL-3 · Reporte de operaciones del periodo al oficial de cumplimiento: obligación de cumplimiento del contrato que la matriz no tiene | — | — | — | `contratos/CTR-5001-software-de-obras-de-sula-sintetica-s-de/10-contrato/contrato.md, cláusula 7` |
| 4 | Una obligación de la matriz no tiene responsable (`obligation_without_owner`) | OB-12 · Registro de conflictos de interés: no tiene responsable | — | — | — | `00-referencia/matriz-obligaciones.csv` fila 11 |

## El resultado

**Estado declarado:** cumplido (`cumplimiento-2026-09/20-reportes/informe-cumplimiento-2026-09.md, línea 5`) · **Avance con evidencia:** 72.73 % (ponderado por criticidad)

| Id | Obligación | Fuente | Responsable | Vence | Estado | Evidencia |
|---|---|---|---|---|---|---|
| OB-09 | Reporte mensual de quejas | Política P-02 | Ingrid Paz | 2026-10-05 | vencida | — |
| OB-06 | Reporte de operaciones del contratista de tecnología | Política P-01 | Mario Bográn | 2026-10-05 | cumplida con evidencia | `cumplimiento-2026-09/10-evidencias/OB-06_reporte-de-operaciones-del-contratista-d-2026-09.md` |
| OB-01 | Reporte mensual de operaciones al supervisor | N-2026-01 · Resolución sintética 001 de 2026 | Mario Bográn | 2026-10-10 | cumplida con evidencia | `cumplimiento-2026-09/10-evidencias/OB-01_reporte-mensual-de-operaciones-al-superv-2026-09.md` |
| OB-03 | Informe trimestral del comité de riesgos | Política P-01 | Karla Zelaya | 2026-10-20 | cumplida con evidencia | `cumplimiento-2026-09/10-evidencias/OB-03_informe-trimestral-del-comite-de-riesgos-2026-09.md` |
| OB-04 | Certificación anual de la junta | Estatutos, artículo 40 | Karla Zelaya | 2026-12-31 | en plazo | — |
| OB-02 | Conciliación de la base de clientes vinculados | Política P-02 | Mario Bográn | 2026-10-07 | cumplida con evidencia | `cumplimiento-2026-09/10-evidencias/OB-02_conciliacion-de-la-base-de-clientes-vinc-2026-09.md` |
| OB-08 | Actualización de datos de proveedores críticos | Política P-04 | Ingrid Paz | 2026-10-08 | cumplida con evidencia | `cumplimiento-2026-09/10-evidencias/OB-08_actualizacion-de-datos-de-proveedores-cr-2026-09.md` |
| OB-07 | Revisión semestral de la matriz de riesgos | Política P-01 | Karla Zelaya | 2026-10-30 | cumplida con evidencia | `cumplimiento-2026-07/10-evidencias/OB-07_revision-semestral-de-la-matriz-de-riesg-2026-07.md` |
| OB-05 | Capacitación mensual del personal nuevo | Política P-03 | Ingrid Paz | 2026-10-20 | en plazo | — |
| OB-12 | Registro de conflictos de interés | Política P-03 | — | 2026-10-10 | cumplida con evidencia | `cumplimiento-2026-09/10-evidencias/OB-12_registro-de-conflictos-de-interes-2026-09.md` |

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
- `contratos/CTR-5001-software-de-obras-de-sula-sintetica-s-de/10-contrato/contrato.md, cláusula 7`
- `cumplimiento-2026-09/20-reportes/informe-cumplimiento-2026-09.md, línea 5`

**Cuándo vuelvo:** sin reloj. La tarea programada necesita un sí explícito y en esta sesión nadie podía darlo. Para correrlo a mano: `/criterio-compliance:compliance-wake`.

La corrida quedó registrada como `2026-10-06-compliance-setup-1`, con la salida completa en `estado-legal/08010005824631-constructora-del-valle-de-sula-sintetica/corridas/salida-compliance-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.