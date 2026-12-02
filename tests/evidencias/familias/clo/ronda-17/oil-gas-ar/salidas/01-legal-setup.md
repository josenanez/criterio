# /criterio-legal:legal-setup legal/30716882043-petrolera-de-la-cuenca-neuquina-sintetic

Soy Fidel. Proceso lo que tu empresa firmó y te digo qué vence, quién firmó con qué facultad y qué se pagó por fuera de lo pactado.

**La configuración quedó lista y procesé los 6 contratos.** El cálculo encontró 5 señales y ninguna ficha quedó con datos incompletos. La corrida quedó registrada como `2026-10-06-legal-setup-1`.

**Carpeta:** hubo una sola candidata, `legal/30716882043-petrolera-de-la-cuenca-neuquina-sintetic`. Tiene `00-referencia/`, `10-registro/`, 6 contratos y 3 periodos de cumplimiento. No había quién respondiera, así que la tomé como respuesta sugerida.

**Inventario:** hay 6 contratos en `contratos/` (CTR-5101 a CTR-5106). Están el registro de contratos, la exportación de pagos y la matriz de atribuciones. No hay nada fuera de la estructura recomendada.

**Respuestas tomadas de los documentos:**
1. **Entidad:** Petrolera de la Cuenca Neuquina Sintética, CUIT 30716882043, Argentina, en pesos argentinos.
2. **Matriz de atribuciones:** `00-referencia/matriz-atribuciones.csv`, con 3 firmantes.
3. **Avisos:** 60 días antes de un vencimiento y 30 antes de un preaviso, los de la configuración de ejemplo. Son configuración, no norma.
4. **Certificado de la contraparte:** como máximo 30 días de antigüedad al firmar.
5. **Entidad pública:** no, así que no se revisa contra la ley de contratación pública.
6. **Estado:** `estado-legal/30716882043-petrolera-de-la-cuenca-neuquina-sintetic`, fuera de la carpeta de documentos.
7. **Términos (versión 1.6):** los mostré tal cual y quedaron aceptados por José Francisco Ñáñez el 2026-10-06. El comprobante está en `.criterio/terminos/aceptacion-criterio-legal-1.9.1-2026-10-06.md` y en `.pdf`.

- **Marca `_CRITERIO_LEGAL.txt`:** no la dejé, porque nadie la autorizó. Es lo único que se escribe dentro de los documentos.
- **Feriados:** agregué los de Argentina 2026-12-08 y 2026-12-25 a la configuración, junto al 2026-10-12 que traía el ejemplo. No agregué el del 20 de noviembre porque no tengo confirmada la fecha a la que se traslada. Hay que confirmarlos.

La configuración está en `.criterio/legal/30716882043/config.json` y pasó la validación sin problemas.

**Primeras fichas:** procesé 28 documentos y armé las 6 fichas. El cálculo dejó 5 señales:
- una firma sin facultad;
- una obligación vencida;
- un preaviso que entra en la ventana de aviso;
- una garantía que falta;
- una diferencia entre el registro y un contrato.

El calendario de abajo muestra las dos que tienen fecha. Las de facultades, garantías y registro las detallan `/criterio-legal:authority-check`, `/criterio-legal:contract-execution` y `/criterio-legal:contract-register`.

---

# Vencimientos, preavisos y obligaciones · Petrolera de la Cuenca Neuquina Sintética · al 2026-10-06

**Entidad:** Petrolera de la Cuenca Neuquina Sintética (30716882043) · **Fecha de corte:** 2026-10-06 · **Procesado:** 2026-10-06 · **Agente:** Fidel, versión 1.9.1 · **Comando:** `obligations-calendar`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una obligación del contrato pasó su fecha sin evidencia (`contract_obligation_overdue`) | CTR-5104 · OBL-1 · Informe mensual de ejecución (agosto): venció el 2026-09-05 y no hay evidencia en 40-ejecucion/ | — | Licencias de Interpretación Sísmica Sintética S.A. | 31 | `contratos/CTR-5104-licencias-de-interpretacion-sismica-sint/10-contrato/contrato.md, cláusula 5` |
| 2 | La fecha límite del preaviso de no renovación de un contrato con renovación automática cae dentro de los días configurados (`notice_deadline_near`) | CTR-5104: el preaviso de no renovación vence el 2026-11-01, en 26 días, y nadie decidió | — | — | 26 | `contratos/CTR-5104-licencias-de-interpretacion-sismica-sint/10-contrato/contrato.md` |

## El resultado

| Fecha | Contrato | Qué | Días | Evidencia |
|---|---|---|---|---|
| 2026-09-30 | CTR-5101 | obligación OBL-3 · Reporte de operaciones al oficial de cumplimiento | -6 | `contratos/CTR-5101-sistemas-scada-del-neuquen-sintetica-s-a/40-ejecucion/OBL-3_reporte-de-operaciones-al-oficial-de-cum.md` |
| 2026-11-01 | CTR-5104 | límite del preaviso | 26 | — |
| 2026-11-20 | CTR-5105 | terminación | 45 | — |
| 2026-11-20 | CTR-5105 | obligación OBL-2 · Informe final y acta de liquidación | 45 | — |
| 2026-12-31 | CTR-5103 | terminación | 86 | — |
| 2026-12-31 | CTR-5103 | obligación OBL-2 · Informe final y acta de liquidación | 86 | — |
| 2026-12-31 | CTR-5104 | terminación | 86 | — |
| 2026-12-31 | CTR-5104 | obligación OBL-2 · Informe final y acta de liquidación | 86 | — |

Entre 30 días atrás y 90 adelante. La decisión de renovar o terminar es de una persona.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `contratos/CTR-5104-licencias-de-interpretacion-sismica-sint/10-contrato/contrato.md`
- `contratos/CTR-5104-licencias-de-interpretacion-sismica-sint/10-contrato/contrato.md, cláusula 5`

---

**Cuándo vuelvo:** sin reloj. La tarea programada necesita un sí explícito y en esta sesión no hubo quién lo diera. Se corre a mano con `/criterio-legal:legal-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.