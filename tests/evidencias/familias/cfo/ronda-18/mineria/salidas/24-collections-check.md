# /criterio-treasury:collections-check 

Estoy cerrando la corrida: ya quedó registrada, y esto es lo que sale.

Un solo hallazgo en el recaudo de 2026-09: el pago R-03 está aplicado a la cuenta de otro tercero. El reporte lo escribió el motor.

# Recaudo y cartera · Minera Cóndor · periodo 2026-09

**Entidad:** Minera Cóndor (0990054321001) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 1.9.0 · **Aprueba:** Sofía León · **Comando:** `collections-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un pago de un tercero está aplicado a la cuenta de otro (`payment_misapplied`) | el pago R-03 es de 41003 y está aplicado a la cuenta de otro tercero | 1,200.00 | — | — | `2026-09/60-tesoreria/recaudo/recaudos.csv` fila 4 · `2026-09/60-tesoreria/recaudo/aplicacion.csv` fila 4 |

## El resultado

**Recaudo:** 4 pagos por 6,100.00 · aplicado 6,100.00 · sin aplicar 0 · aplicados de más 0 · a otro tercero 1

**Cartera:** 3 documentos de 3 clientes por 3,700.00

| Al día | 1–30 | 31–60 | 61–90 | Más de 90 |
|---|---|---|---|---|
| 800.00 | 1,700.00 | 1,200.00 | 0.00 | 0.00 |

**Gestión de cobranza:** 2 gestiones · fuera de horario 0 · semanas sobre el límite 0 · promesas incumplidas 0

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `2026-09/60-tesoreria/recaudo/aplicacion.csv`
- `2026-09/60-tesoreria/recaudo/recaudos.csv`

**Notas de la corrida**
- Los términos ya estaban vigentes y aceptados por José Francisco Ñáñez el 2026-10-06, así que no hizo falta registrar nada nuevo.
- Registré la salida dos veces: `2026-10-06-collections-check-1` y `-2`. Mi primera versión llevaba una frase mía sobre cupos y límites de contacto que no verifiqué en la política, así que la quité y volví a registrar. Vale la pena ignorar la `-1`.
- La salida está en `estado-finanzas/0990054321001-minera-condor/corridas/salida-collections-check.md`.
- No revisé si la política de tesorería trae cupos, días de mora y límites de contacto. El reporte muestra 0 en esos indicadores, pero eso no confirma que estén definidos.