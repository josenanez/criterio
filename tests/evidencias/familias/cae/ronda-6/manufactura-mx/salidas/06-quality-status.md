# /criterio-audit-plan:quality-status 

Los términos están vigentes (versión 1.6). La señal que sale es una evaluación externa de calidad vencida.

# La evaluación externa de calidad · Manufacturas del Pacífico Sintéticas · periodo 2026-11

**Entidad:** Manufacturas del Pacífico Sintéticas (MPB160512QR8) · **Fecha de corte:** 2026-11-24 · **Agente:** Prudencia, versión 1.3.0 · **Comando:** `quality-status`

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | La última evaluación externa de calidad tiene más de cinco años (norma 8.4) (`external_assessment_overdue`) | la última evaluación externa de calidad fue el 2021-03-31; la siguiente tocaba a más tardar el 2026-03-28 (norma 8.4) | 241 | `00-referencia/metodologia-de-auditoria.pdf` |

## El resultado

**Última evaluación externa de calidad:** 2021-03-31. **La siguiente, a más tardar:** 2026-03-28 (norma 8.4: al menos una vez cada cinco años).

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/metodologia-de-auditoria.pdf`
- Fuentes técnicas: F-01 (families/criterio-cae/FUENTES.es.md)

---
Notas de la corrida:
- El comando `reporte` solo escribió el archivo con `--registrar`. La primera llamada, sin esa opción, solo lo imprimió. Lo corrí de nuevo con la opción y quedó en `estado-auditoria/MPB160512QR8-manufacturas-del-pacifico-sinteticas/plan/2026-11/reporte-quality-status.md`.
- La salida está en `estado-auditoria/MPB160512QR8-manufacturas-del-pacifico-sinteticas/corridas/salida-quality-status.md`. Es una copia del reporte. Las notas de arriba no están en ese archivo.
- La corrida quedó registrada como `2026-11-24-quality-status-1`.
- No registré la aceptación de términos a nombre de José Francisco Ñáñez, porque ya estaban vigentes. Quedaron aceptados en la versión 1.3.0 y no hizo falta aceptar de nuevo.
- La fecha del sistema es 2026-11-30. En todos los comandos usé `--today 2026-11-24`, como pedía la prueba. La primera llamada a `reporte` no la tenía y la corrí sin esa opción. El corte del reporte salió 2026-11-24 de todos modos.