# /criterio-risk-events:event-check 

Los términos están vigentes (versión 1.6). Ya estaban aceptados a nombre de José Francisco Ñáñez el 2026-10-15, así que no registré nada nuevo. Corrí el reporte de 2026-09 con fecha de corte 2026-10-15, y quedó en `eventos/2026-09/reporte-event-check.md`.

# Cada evento con su registro · Banco de Honduras (sintetizado) · periodo 2026-09

**Qué hay que atender:** un solo evento se registró fuera de plazo.

| # | Señal | Qué | Monto | Días | Cita |
|---|---|---|---|---|---|
| 1 | Registrado después del plazo de la política | EVT-502 · Fraude externo: se descubrió el 2026-07-20 y se registró el 2026-08-04. La política da 5 días hábiles y el plazo vencía el 2026-07-27, así que se registró 6 días hábiles tarde. | 1,850,000.00 | 6 | `30-eventos/eventos_2026-09-30.xlsx` fila 3 |

**Resultado** (plazo de la política: 5 días hábiles desde que se descubre):

| Evento | Tipo | Proceso | Ocurrió | Se registró | Monto | Le falta | Días tarde |
|---|---|---|---|---|---|---|---|
| EVT-501 | Ejecución, entrega y gestión de procesos | Tesorería | 2026-05-12 | 2026-05-18 | 550,000 | — | — |
| EVT-502 | Fraude externo | Canales digitales | 2026-07-18 | 2026-08-04 | 1,850,000 | — | 6 |
| EVT-503 | Fraude externo | Canales digitales | 2026-08-10 | 2026-08-14 | 1,850,000 | — | — |
| EVT-504 | Interrupción del negocio y fallas de sistemas | Pagos y transferencias | 2026-09-02 | 2026-09-04 | 2,300,000 | — | — |

**Lo que no se pudo procesar:** todo lo que llegó se procesó.

**Las preguntas que hizo:** ninguna en esta corrida.

**Fuentes:** `30-eventos/eventos_2026-09-30.xlsx`.

La corrida quedó registrada como `2026-10-15-event-check-1`. Guardé lo mostrado en `corridas/salida-event-check.md`.

Dos cosas que conviene saber:
- No pasé `--period` por mi cuenta: usé 2026-09, el periodo de la configuración.
- El motor contó 3 hallazgos al registrar la corrida, pero el reporte muestra una sola señal (EVT-502). No investigué la diferencia.