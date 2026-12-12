---
name: breach-response
description: "Detectar tarde y contener a propósito: cuánto tiempo estuvo adentro el atacante antes de la detección, el alcance de los datos robados, una amenaza de publicación con fecha contra la decisión del comité de crisis, y los servicios restringidos para contener contra su plan de continuidad. Úsalo al revisar una intrusión con robo de datos o extorsión. Permanencia, robo de datos, extorsión, contención. Dwell time, exfiltration scope, extortion deadline, containment."
---

# Detectar tarde, contener a propósito

Todo sale de los incidentes de la ficha del periodo de Amparo, extraídos con **incident-record**, y del calendario de continuidad de `00-referencia/`.

| Lo que encuentra | Señal |
|---|---|
| Entre la primera evidencia de la intrusión y su detección pasaron más días que `incident.dwell_days` (30 por omisión) | `intrusion_dwell_over_threshold` |
| Un incidente con robo de datos cuyas categorías y volumen siguen sin determinar después de `incident.scope_days` (10 por omisión) | `exfiltration_scope_undetermined` |
| Una amenaza de publicación con fecha sin una decisión registrada del comité de crisis, o registrada después de la fecha, cuando faltan `incident.extortion_alert_days` (7 por omisión) o la fecha ya pasó | `extortion_deadline_without_decision` |
| Un servicio restringido o apagado para contener el incidente que no tiene plan de continuidad en el calendario | `containment_without_continuity_plan` |

El alcance es el que determinó la organización; sin él no se pueden hacer las notificaciones que dependen de él, por eso su ausencia es una señal.

## Lo que no se hace

No se dice nada sobre pagar o no pagar, sobre qué debe decidir el comité ni sobre cuánto se llevaron: el motor muestra lo que le falta a la ficha, con su cita, y la decisión es del comité de crisis.
