# /criterio-compliance:due-diligence 

Los términos (v1.6) ya estaban vigentes con la aceptación registrada (2.0.0), así que no hizo falta registrar otra. El reporte de debida diligencia de Banco Andino salió sin errores.

# La debida diligencia · Banco Andino · periodo 2026-10

**Entidad:** Banco Andino (900123456) · **Fecha de corte:** 2026-10-31 · **Procesado:** 2026-10-06 · **Agente:** Constanza, versión 2.0.0 · **Comando:** `due-diligence`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una persona expuesta políticamente no tiene la aprobación que pide la política (`pep_without_approval`) | Proveedor Cuatro (800001043) es una persona expuesta políticamente y no tiene la aprobación que pide la política | — | — | — | `50-diligencia/terceros.csv` fila 5 |
| 2 | Un tercero no se actualizó en el plazo que la política da a su riesgo (`kyc_update_overdue`) | Cliente Corporativo Uno (800001040), riesgo alto: la última actualización es del 2024-06-30 y la política la pide cada 12 meses | — | — | 463 | `50-diligencia/terceros.csv` fila 2 |

## El resultado

**Terceros:** 4 (alto: 1, bajo: 1, medio: 2) · **Personas expuestas políticamente:** 2 · **Alertas abiertas:** 2

Sin opinión jurídica ni calificación del tercero: los plazos son los que fijó la organización, y la decisión de vincular, mantener o reportar es de la persona.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-diligencia/terceros.csv`

La corrida quedó registrada como `2026-10-06-due-diligence-1`, con 7 hallazgos según el motor. La salida está en `estado-legal/900123456-banco-andino/corridas/salida-due-diligence.md`.