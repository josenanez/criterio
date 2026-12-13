# /criterio-resilience:breach-check 

Esta es la salida de `breach-check` para el periodo 2026-10, con corte al 2026-10-15. El caso es INC-BCO-103, y tiene cuatro señales abiertas.

Los términos (versión 1.6) ya estaban vigentes con aceptación registrada en la versión instalada, así que no registré una aceptación nueva.

# Detectar tarde y contener · Banco Cordillera (sintético) · periodo 2026-10

**Entidad:** Banco Cordillera (sintético) (901555123) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 2.5.0 · **Comando:** `breach-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un incidente con robo de datos sigue sin las categorías y el volumen de lo extraído después del plazo (`exfiltration_scope_undetermined`) | INC-BCO-103: robo de datos detectado el 2026-09-22 y, 23 días después, sin las categorías y el volumen de lo extraído | — | — | 13 | `70-incidentes/INC-BCO-103_informe.docx, línea de tiempo` |
| 2 | Una amenaza de publicación con fecha no tiene una decisión registrada del comité de crisis antes de esa fecha (`extortion_deadline_without_decision`) | INC-BCO-103: amenaza de publicación con fecha del 2026-10-19 y sin decisión registrada del comité de crisis | — | — | — | `70-incidentes/INC-BCO-103_informe.docx, línea de tiempo` · `70-incidentes/INC-BCO-103_amenaza-publicacion.pdf` |
| 3 | Entre la primera evidencia de la intrusión y su detección pasaron más días que el umbral (`intrusion_dwell_over_threshold`) | INC-BCO-103: la primera evidencia de la intrusión es del 2026-07-08 y se detectó el 2026-09-22, 76 días después; el umbral es de 30 | — | — | 46 | `70-incidentes/INC-BCO-103_informe.docx, línea de tiempo` · `70-incidentes/INC-BCO-103_forense.pdf` |
| 4 | Un servicio restringido o apagado para contener un incidente no tiene plan de continuidad en el calendario (`containment_without_continuity_plan`) | INC-BCO-103: Portal de clientes se restringió para contener el incidente y no tiene plan de continuidad en el calendario | — | — | — | `70-incidentes/INC-BCO-103_informe.docx, línea de tiempo` |

## El resultado

| Incidente | Días adentro | Robo de datos y su alcance | Plazo de publicación | Decisión del comité | Servicios restringidos |
|---|---|---|---|---|---|
| INC-BCO-101 | 1 | — | — | — | Core bancario |
| INC-BCO-103 | 76 | sí, alcance sin determinar | 2026-10-19 | — | Base de clientes, Portal de clientes (sin plan) |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `70-incidentes/INC-BCO-103_amenaza-publicacion.pdf`
- `70-incidentes/INC-BCO-103_forense.pdf`
- `70-incidentes/INC-BCO-103_informe.docx, línea de tiempo`

La salida quedó guardada en `estado-seguridad/901555123-banco-cordillera-sintetico/corridas/salida-breach-check.md`. La corrida quedó registrada como `2026-10-15-breach-check-1`, con 13 hallazgos.