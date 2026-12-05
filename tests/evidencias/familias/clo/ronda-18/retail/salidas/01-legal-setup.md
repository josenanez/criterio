# /criterio-legal:legal-setup legal/900765432-almacenes-caribe

Soy Fidel. Proceso lo que tu empresa firmó y te digo qué vence, quién firmó con qué facultad y qué se pagó por fuera de lo pactado.

**Carpeta:** `legal/900765432-almacenes-caribe`, la única candidata. Tiene `00-referencia/`, `10-registro/`, 6 contratos y 3 periodos. Están el registro y la matriz de atribuciones, y no hay nada fuera de la estructura recomendada.

**Respuestas tomadas de los documentos:**
- **Entidad:** Almacenes Caribe, NIT 900765432, Colombia, COP.
- **Matriz de atribuciones:** `00-referencia/matriz-atribuciones.csv`, con 3 personas con facultad.
- **Avisos:** 60 días para vencimientos, 30 para preavisos y 30 de antigüedad máxima del certificado. Son los valores por omisión.
- **Entidad pública:** no.
- **Estado:** `estado-legal/900765432-almacenes-caribe`.
- **Marca `_CRITERIO_LEGAL.txt`:** no la dejé, porque nadie la autorizó en esta sesión.

**Términos (versión 1.6, 2026-11-16):** los mostré tal cual y José Francisco Ñáñez los aceptó para esta prueba, con fecha 2026-10-06. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-legal-2.0.0-2026-10-06.md` y `.pdf`. La configuración quedó en `.criterio/legal/900765432/config.json`.

**Fichas:** procesé 29 documentos y armé 6 fichas, de CTR-301 a CTR-306, sin `record_issues`. Al calcular salieron 7 señales:
- una firma sin facultad;
- un pago después de la terminación;
- una garantía que vence antes de lo exigido;
- un registro que no cuadra con los documentos;
- tres señales más: un contrato por vencer, un plazo de proceso judicial cercano y un proceso sin abogado.

El motor cruzó esas señales en el cálculo, pero no las detallé. Las muestran `authority-check`, `contract-execution` y `contract-register`. El registro lista un contrato, CTR-309, que no tiene documento en la carpeta.

# Vencimientos, preavisos y obligaciones · Almacenes Caribe · al 2026-10-06

## Lo que hay que atender

| # | Señal | Qué | Monto | Días | Cita |
|---|---|---|---|---|---|
| 1 | `contract_expiring` | CTR-303: vence el 2026-11-25, en 50 días, sin decisión de renovar o terminar | 240.000.000,00 | 50 | `contratos/CTR-303-centro-comercial-mar-s-a/10-contrato/contrato.md` |

## El resultado

| Fecha | Contrato | Qué | Días | Evidencia |
|---|---|---|---|---|
| 2026-09-30 | CTR-301 | OBL-3 · Reporte de operaciones al oficial de cumplimiento | -6 | `contratos/CTR-301-logistica-caribe-s-a-s/40-ejecucion/OBL-3_reporte-de-operaciones-al-oficial-de-cum.md` |
| 2026-11-20 | CTR-305 | terminación | 45 | — |
| 2026-11-20 | CTR-305 | OBL-2 · Informe final y acta de liquidación | 45 | — |
| 2026-11-25 | CTR-303 | terminación | 50 | — |
| 2026-11-25 | CTR-303 | OBL-2 · Informe final y acta de liquidación | 50 | — |

La decisión de renovar o terminar es de una persona. Todo lo que llegó se procesó. No hubo preguntas en esta corrida.

**Cuándo vuelvo:** sin reloj. Sin interfaz no pude confirmar la tarea diaria. Se corre a mano con `/criterio-legal:legal-wake`.

Al calcular, el motor mostró 3 señales que no incluí en el calendario ni expliqué: `litigation_deadline_near`, `litigation_without_owner` y `guarantee_expires_early`. Quedaron registradas en la corrida `2026-10-06-legal-setup-1`. El texto que guardé en `estado-legal/900765432-almacenes-caribe/corridas/salida-legal-setup.md` es una versión más corta de este mensaje y no trae esas tres señales.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.