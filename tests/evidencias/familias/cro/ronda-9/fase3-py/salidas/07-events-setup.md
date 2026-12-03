# /criterio-risk-events:events-setup riesgos/9400000004-banco-de-paraguay-sintetizado

Soy Casandra. Pongo cada indicador clave al lado de su umbral y cada evento de pérdida al lado de su registro y de la matriz; no califico riesgos ni cierro eventos.

**Carpeta:** encontré una sola, `riesgos/9400000004-banco-de-paraguay-sintetizado`, que tiene las cinco subcarpetas: `00-marco/`, `10-exposicion/`, `20-indicadores/`, `30-eventos/` y `40-actas/`. La tomé. Hay 13 documentos nuevos y ninguno está fuera de lugar ni sin poder procesarse.

**Respuestas que tomé (las sugeridas):**
- **Entidad:** Banco de Paraguay (sintetizado), identificación fiscal 9400000004 (sintética), PY, PYG.
- **Periodo cerrado:** 2026-09.
- **Plazo para registrar un evento:** según la política de riesgo operacional, son 5 días hábiles desde que se descubre. Los feriados de la política son 2026-08-15 y 2026-09-29, y toda la base es de 2026.
- **Eventos repetidos:** la ventana es de 30 días calendario y tienen que coincidir el proceso, la causa y la categoría de Basilea (`repeat_window_days: 30`, `repeat_same_cause: true`).
- **Rostrum:** sí se publica.
- **Estado:** `estado-riesgos/9400000004-banco-de-paraguay-sintetizado`.
- **Marca `_CRITERIO_RIESGOS.txt`:** sí, ya está en la carpeta.
- **Términos 1.6:** los mostré tal cual. Los aceptó José Francisco Ñáñez el 2026-10-15.
  - El comprobante está en `.criterio/terminos/aceptacion-criterio-risk-events-1.7.1-2026-10-15.md` y en `.pdf`.

**Configuración:** `.criterio/eventos/9400000004/config.json`.

**Actas:** en el acta de 2026-09-30 (punto 2), el comité acordó para KRI-41 el despliegue de biometría conductual, con compromiso al 2026-11-30. Ya está en la ficha. El acta de 2026-06-30 no trae acciones sobre indicadores. El cálculo encontró además un evento registrado tarde y un evento repetido; los ve `/criterio-risk-events:event-check` y `/criterio-risk-events:pattern-check`.

---

# Cada indicador contra su umbral · Banco de Paraguay (sintetizado) · periodo 2026-09

**Entidad:** Banco de Paraguay (sintetizado) (9400000004) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Casandra, versión 1.7.1 · **Comando:** `kri-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un indicador clave está en su umbral de alerta o de límite y no tiene acción registrada (`kri_alert_without_action`) | KRI-42 · Minutos indisponibilidad pagos: dio 145 en 2026-09, en su zona de alerta (120), y no hay una acción registrada en la tabla de acciones ni en un acta | — | VP Operaciones | — | `00-marco/indicadores_2026-09-30.xlsx` fila 3 · `20-indicadores/valores_2026-09-30.xlsx` fila 6 |

## El resultado

| Indicador | Sentido | Alerta | Límite | Valor del periodo | Zona | Acción |
|---|---|---|---|---|---|---|
| KRI-41 · Monto fraude externo digital | mayor es peor | 665,000,000 | 840,000,000 | 1,036,000,000 | límite | sí |
| KRI-42 · Minutos indisponibilidad pagos | mayor es peor | 120 | 180 | 145 | alerta | no |
| KRI-43 · Tasa de reprocesos manuales | mayor es peor | 1.5 | 3 | 1.2 | normal | no |

Los umbrales los fija el marco de apetito de la organización.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/indicadores_2026-09-30.xlsx`
- `20-indicadores/valores_2026-09-30.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

---

**Cuándo vuelvo:** sin reloj. La tarea programada pide un sí explícito y en una sesión sin nadie presente no lo hubo. Para correrlo a mano: `/criterio-risk-events:events-wake`.

La corrida quedó registrada como `2026-10-15-events-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.